#!/usr/bin/env python3
"""Monthly drift sweep for the ai-research-skills catalog — REPORT-ONLY.

This is the slow-moving counterpart to the per-PR CI checks
(`pytest tests/` + `check_marketplace_consistency.py` +
`check_catalog_schema.py`). Those are deterministic and gate every PR.
This script covers the things a per-PR gate *shouldn't* own — network
reachability (flaky), install-cache staleness (machine-local), and
date-based staleness — and reports them rather than failing a build.

Run it monthly (cron / Task Scheduler) or on demand:

    python scripts/check_skill_drift.py            # report, always exit 0
    python scripts/check_skill_drift.py --strict   # exit 1 if any drift found

It checks, in report mode:
  1. skill_url / repo_url reachability (HEAD request, best-effort).
  2. Installed plugin-cache top version vs the marketplace pin (local
     ~/.claude/plugins/cache; skipped if absent). Surfaces the
     0.2.0-vs-0.3.16 install-cache staleness class.
  3. Installed plugin registry vs marketplace pins (local
     ~/.claude/plugins/installed_plugins.json; skipped if absent).
  4. Flat-skills directory layout collisions vs marketplace plugin/catalog
     names (local ~/.claude/skills; skipped if absent, reporting symlink/reparse
     shims as info).
  5. verified_on staleness in skills.yml (older than --max-age-days).
  6. CHANGELOG heading <-> footer parity, in diff form (the hard gate is
     test_release_hygiene.py; this prints WHICH versions drifted).

Pure standard library + PyYAML.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import stat
import sys
import urllib.error
import urllib.request
from pathlib import Path, PurePosixPath

import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "skills.yml"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
CHANGELOG = ROOT / "CHANGELOG.md"
CACHE_ROOT = Path.home() / ".claude" / "plugins" / "cache" / "ai-research-skills"
INSTALLED_PLUGINS_JSON = Path.home() / ".claude" / "plugins" / "installed_plugins.json"
SKILLS_DIR = Path.home() / ".claude" / "skills"

_HEADING = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.MULTILINE)
_FOOTER = re.compile(r"^\[(\d+\.\d+\.\d+)\]:", re.MULTILINE)


def _load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _iter_skills(catalog):
    for family in catalog["families"]:
        for skill in family["skills"]:
            yield family, skill


def _marketplace_pins(marketplace_path: Path = MARKETPLACE) -> dict[str, str]:
    return {p["name"]: p["version"] for p in _load_json(marketplace_path)["plugins"]}


def _is_link_or_reparse(path: Path) -> bool:
    """Detect POSIX symlinks and Windows symlinks / NTFS junctions."""
    try:
        if path.is_symlink():
            return True
        if hasattr(os.path, "isjunction") and os.path.isjunction(path):
            return True
        st = path.lstat()
        reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
        return bool(reparse_flag and (getattr(st, "st_file_attributes", 0) & reparse_flag))
    except OSError:
        return False


def _protected_skill_names(
    cache_root: Path | None = None,
    catalog_path: Path = CATALOG,
    marketplace_path: Path = MARKETPLACE,
) -> set[str]:
    names = set(_marketplace_pins(marketplace_path).keys())
    catalog = _load_yaml(catalog_path)
    for _, skill in _iter_skills(catalog):
        if skill.get("name"):
            names.add(skill["name"])
    if cache_root is not None and cache_root.exists():
        for entry in cache_root.iterdir():
            if entry.is_dir():
                names.add(entry.name)
    return names


def check_links(report):
    catalog = _load_yaml(CATALOG)
    urls = set()
    for _, skill in _iter_skills(catalog):
        for key in ("skill_url", "repo_url"):
            if skill.get(key):
                urls.add(skill[key])
    bad = []
    for url in sorted(urls):
        try:
            req = urllib.request.Request(url, method="HEAD")
            with urllib.request.urlopen(req, timeout=15) as resp:
                # urlopen raises HTTPError for 4xx/5xx (handled below); this
                # branch only fires if a server returns a >=400 status without
                # raising — defensive, rarely reached.
                if resp.status >= 400:
                    bad.append(f"{resp.status} {url}")
        except urllib.error.HTTPError as e:
            # 429 / 405 are GitHub throttling/method quirks, not dead links —
            # flag for manual review rather than asserting dead.
            bad.append(f"HTTP {e.code} {url}")
        except Exception as e:  # noqa: BLE001 - report-only, never crash the sweep
            bad.append(f"ERR {type(e).__name__} {url}")
    if bad:
        report.append(f"[links] {len(bad)}/{len(urls)} URLs need manual review:")
        report.extend(f"          {b}" for b in bad)
        return len(bad)
    report.append(f"[links] OK — all {len(urls)} skill_url/repo_url reachable.")
    return 0


def check_cache_versions(report):
    if not CACHE_ROOT.exists():
        report.append("[cache] skipped — no local plugin cache at ~/.claude/plugins/cache.")
        return 0
    pins = {p["name"]: p["version"] for p in _load_json(MARKETPLACE)["plugins"]}
    drift = 0
    for name, pin in pins.items():
        plugin_dir = CACHE_ROOT / name
        if not plugin_dir.exists():
            report.append(f"[cache] {name}: pin {pin} but not installed in cache.")
            continue
        versions = sorted(
            (d.name for d in plugin_dir.iterdir()
             if d.is_dir() and re.fullmatch(r"\d+\.\d+\.\d+", d.name)),
            key=lambda v: tuple(int(x) for x in v.split(".")),
        )
        top = versions[-1] if versions else "(none)"
        if top != pin:
            report.append(f"[cache] {name}: marketplace pins {pin}, cache top is {top} (stale install).")
            drift += 1
    if not drift:
        report.append("[cache] OK — installed cache top versions match marketplace pins.")
    return drift


def check_installed_plugins_json(
    report,
    installed_json: Path | None = INSTALLED_PLUGINS_JSON,
    pins: dict[str, str] | None = None,
):
    """Inspect ~/.claude/plugins/installed_plugins.json against marketplace pins."""
    target = Path(installed_json) if installed_json is not None else INSTALLED_PLUGINS_JSON
    if not target.exists():
        report.append("[installed_plugins] skipped — no local installed_plugins.json.")
        return 0
    try:
        data = _load_json(target)
    except (OSError, ValueError, TypeError) as exc:
        report.append(
            f"[installed_plugins] error — unreadable or malformed JSON ({type(exc).__name__})."
        )
        return 1
    if not isinstance(data, dict) or not isinstance(data.get("plugins"), dict):
        report.append(
            "[installed_plugins] error — malformed installed_plugins.json "
            "(expected object with 'plugins' mapping)."
        )
        return 1

    expected_pins = _marketplace_pins() if pins is None else pins
    plugins = data["plugins"]
    issues = []
    matched = []

    for key in sorted(k for k in plugins if isinstance(k, str) and k.endswith("@ai-research-skills")):
        plugin_name = key.removesuffix("@ai-research-skills")
        if plugin_name not in expected_pins:
            issues.append(f"{key}: plugin not found in marketplace pins")
            continue
        pin = expected_pins[plugin_name]
        raw_records = plugins[key]
        if isinstance(raw_records, list):
            records = raw_records
        elif isinstance(raw_records, dict):
            records = [raw_records]
        else:
            issues.append(f"{key}: expected install record list, got {type(raw_records).__name__}")
            continue
        if not records:
            issues.append(f"{key}: empty install record list")
            continue
        for rec in records:
            if not isinstance(rec, dict):
                issues.append(f"{key}: malformed install record ({type(rec).__name__})")
                continue
            scope = rec.get("scope", "user")
            rec_issues = []
            if rec.get("version") != pin:
                rec_issues.append(f"version {rec.get('version')!r} != pin {pin!r}")
            install_path = rec.get("installPath")
            if not isinstance(install_path, str) or not install_path.strip():
                rec_issues.append("missing installPath")
            else:
                parts = PurePosixPath(install_path.replace("\\", "/")).parts
                if len(parts) < 2 or parts[-2] != plugin_name or parts[-1] != pin:
                    rec_issues.append(
                        f"installPath {install_path!r} does not match .../{plugin_name}/{pin}"
                    )
            if rec_issues:
                issues.append(f"{key} ({scope}): " + "; ".join(rec_issues))
            else:
                matched.append(f"{plugin_name}@{pin}")

    missing_pins = sorted(
        name for name in expected_pins if f"{name}@ai-research-skills" not in plugins
    )
    if issues:
        report.append(f"[installed_plugins] {len(issues)} entry drift(s) vs marketplace pins:")
        report.extend(f"          {item}" for item in issues)
    else:
        report.append(
            f"[installed_plugins] OK — {len(matched)} installed entry(s) match marketplace pins."
        )
    if missing_pins:
        report.append(
            f"[installed_plugins] info — not installed in registry: {', '.join(missing_pins)}"
        )
    return len(issues)


def check_skills_dir_layout(
    report,
    skills_dir: Path | None = SKILLS_DIR,
    cache_root: Path | None = CACHE_ROOT,
):
    """Flag non-symlink directories in ~/.claude/skills/ colliding with marketplace names."""
    target = Path(skills_dir) if skills_dir is not None else SKILLS_DIR
    cache = Path(cache_root) if cache_root is not None else CACHE_ROOT
    if not target.exists():
        report.append("[skills_dir] skipped — no local skills directory at ~/.claude/skills.")
        return 0
    if not target.is_dir():
        report.append(f"[skills_dir] error — {target} is not a directory.")
        return 1

    protected = _protected_skill_names(cache_root=cache)
    collisions = []
    links = []

    for entry in sorted(target.iterdir(), key=lambda p: p.name):
        if _is_link_or_reparse(entry):
            try:
                link_target = os.readlink(entry)
            except OSError:
                link_target = "<unreadable>"
            links.append(f"{entry.name} -> {link_target}")
            continue
        if entry.is_dir() and entry.name in protected:
            in_cache = cache.exists() and (cache / entry.name).exists()
            note = "collides with marketplace plugin/skill (also in cache)" if in_cache else (
                "non-symlink directory collides with marketplace plugin/skill"
            )
            collisions.append(f"{entry.name}: {note}")

    if links:
        report.append(f"[skills_dir] info — {len(links)} symlink/reparse link(s):")
        report.extend(f"          {item}" for item in links)
    if collisions:
        report.append(
            f"[skills_dir] {len(collisions)} unexpected non-symlink directory collision(s):"
        )
        report.extend(f"          {item}" for item in collisions)
        return len(collisions)
    report.append("[skills_dir] OK — no non-symlink plugin/skill directory collisions.")
    return 0


def check_verified_on(report, max_age_days):
    catalog = _load_yaml(CATALOG)
    today = _dt.date.today()
    stale = []
    for _, skill in _iter_skills(catalog):
        vo = skill.get("verified_on")
        if not vo:
            continue
        try:
            d = _dt.date.fromisoformat(str(vo).strip().strip('"'))
        except ValueError:
            stale.append(f"{skill.get('name')}: unparseable verified_on {vo!r}")
            continue
        age = (today - d).days
        if age > max_age_days:
            stale.append(f"{skill.get('name')}: verified_on {vo} ({age}d ago)")
    if stale:
        report.append(f"[verified_on] {len(stale)} skill(s) older than {max_age_days}d:")
        report.extend(f"          {s}" for s in stale)
        return len(stale)
    report.append(f"[verified_on] OK — all within {max_age_days} days.")
    return 0


def check_changelog(report):
    text = CHANGELOG.read_text(encoding="utf-8")
    headings = set(_HEADING.findall(text))
    footers = set(_FOOTER.findall(text))
    missing = sorted(headings - footers)
    orphan = sorted(footers - headings)
    if missing or orphan:
        if missing:
            report.append(f"[changelog] {len(missing)} headings missing footer links: {missing}")
        if orphan:
            report.append(f"[changelog] {len(orphan)} orphan footer links: {orphan}")
        return len(missing) + len(orphan)
    report.append(f"[changelog] OK — {len(headings)} versions, all with footer links.")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Monthly drift sweep for ai-research-skills (report-only).")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any drift is found")
    ap.add_argument("--max-age-days", type=int, default=120, help="verified_on staleness threshold")
    args = ap.parse_args()

    report = []
    drift = 0
    drift += check_links(report)
    drift += check_cache_versions(report)
    drift += check_installed_plugins_json(report)
    drift += check_skills_dir_layout(report)
    drift += check_verified_on(report, args.max_age_days)
    drift += check_changelog(report)

    print("=== ai-research-skills drift sweep ===")
    for line in report:
        print(line)
    print("=" * 38)
    print("RESULT: PASS — no drift." if drift == 0 else f"RESULT: {drift} drift item(s) found.")

    sys.exit(1 if (args.strict and drift) else 0)


if __name__ == "__main__":
    main()
