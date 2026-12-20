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
DEPLOYED_SKILL_DIRS = (
    Path.home() / ".agents" / "skills",
    Path.home() / ".codex" / "skills",
)
_UNSET = object()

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


def _normalize_repo_url(url: str) -> str:
    return re.sub(r"\.git/?$", "", url.rstrip("/"))


def _skill_plugin_owners(
    cache_root: Path | None = None,
    catalog_path: Path = CATALOG,
    marketplace_path: Path = MARKETPLACE,
) -> dict[str, str]:
    """Map each marketplace plugin and catalog skill name to its owning plugin name."""
    marketplace = _load_json(marketplace_path)
    owners: dict[str, str] = {}
    repo_to_plugin: dict[str, str] = {}
    for plugin in marketplace["plugins"]:
        pname = plugin["name"]
        owners[pname] = pname
        for url in (plugin.get("homepage"), plugin.get("source", {}).get("url")):
            if url:
                repo_to_plugin[_normalize_repo_url(url)] = pname

    catalog = _load_yaml(catalog_path)
    for family, skill in _iter_skills(catalog):
        sname = skill.get("name")
        if not sname:
            continue
        repo_url = skill.get("repo_url") or family.get("canonical_repo") or ""
        owner = repo_to_plugin.get(_normalize_repo_url(repo_url), family.get("id", sname))
        owners.setdefault(sname, owner)

    if cache_root is not None and cache_root.exists():
        try:
            for entry in cache_root.iterdir():
                if entry.is_dir():
                    owners.setdefault(entry.name, entry.name)
        except OSError:
            pass
    return owners


def _installed_marketplace_plugins(
    cache_root: Path | None,
    installed_json: Path | None,
) -> set[str]:
    """Return plugin names installed in marketplace cache or installed_plugins.json."""
    installed: set[str] = set()
    if cache_root is not None and cache_root.exists():
        try:
            for entry in cache_root.iterdir():
                if entry.is_dir():
                    installed.add(entry.name)
        except OSError:
            pass
    if installed_json is not None and installed_json.exists():
        try:
            data = _load_json(installed_json)
        except (OSError, ValueError, TypeError):
            data = None
        if isinstance(data, dict) and isinstance(data.get("plugins"), dict):
            for key in data["plugins"]:
                if isinstance(key, str) and key.endswith("@ai-research-skills"):
                    installed.add(key.removesuffix("@ai-research-skills"))
    return installed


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
    if _is_link_or_reparse(CACHE_ROOT) and not CACHE_ROOT.exists():
        report.append("[cache] error — broken symlink at ~/.claude/plugins/cache/ai-research-skills.")
        return 1
    if not CACHE_ROOT.exists():
        report.append("[cache] skipped — no local plugin cache at ~/.claude/plugins/cache.")
        return 0
    pins = {p["name"]: p["version"] for p in _load_json(MARKETPLACE)["plugins"]}
    drift = 0
    for name, pin in pins.items():
        plugin_dir = CACHE_ROOT / name
        if _is_link_or_reparse(plugin_dir) and not plugin_dir.exists():
            report.append(f"[cache] {name}: error — broken symlink in cache.")
            drift += 1
            continue
        if not plugin_dir.exists():
            report.append(f"[cache] {name}: pin {pin} but not installed in cache.")
            continue
        try:
            entries = list(plugin_dir.iterdir())
        except OSError as exc:
            report.append(f"[cache] {name}: error — unreadable cache directory ({type(exc).__name__}).")
            drift += 1
            continue
        versions = sorted(
            (d.name for d in entries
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
    installed_json: Path | None = None,
    pins: dict[str, str] | None = None,
):
    """Inspect ~/.claude/plugins/installed_plugins.json against marketplace pins."""
    target = Path(installed_json) if installed_json is not None else INSTALLED_PLUGINS_JSON
    if _is_link_or_reparse(target) and not target.exists():
        report.append(f"[installed_plugins] error — broken symlink at {target}.")
        return 1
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
    skills_dir: Path | None = None,
    cache_root: Path | None = None,
    installed_json: Path | None | object = _UNSET,
):
    """Flag shadowing or whole-repo clones in ~/.claude/skills/, preserving standalone installs."""
    target = Path(skills_dir) if skills_dir is not None else SKILLS_DIR
    cache = Path(cache_root) if cache_root is not None else CACHE_ROOT
    if installed_json is _UNSET:
        registry: Path | None = INSTALLED_PLUGINS_JSON
    else:
        registry = Path(installed_json) if installed_json is not None else None
    if _is_link_or_reparse(target) and not target.exists():
        report.append(f"[skills_dir] error — broken symlink at {target}.")
        return 1
    if not target.exists():
        report.append("[skills_dir] skipped — no local skills directory at ~/.claude/skills.")
        return 0
    if not target.is_dir():
        report.append(f"[skills_dir] error — {target} is not a directory.")
        return 1

    try:
        entries = sorted(target.iterdir(), key=lambda p: p.name)
    except OSError as exc:
        report.append(
            f"[skills_dir] error — unreadable skills directory ({type(exc).__name__})."
        )
        return 1

    owners = _skill_plugin_owners(cache_root=cache)
    installed_plugins = _installed_marketplace_plugins(cache, registry)
    collisions = []
    links = []
    standalone = []

    for entry in entries:
        if _is_link_or_reparse(entry):
            try:
                link_target = os.readlink(entry)
            except OSError:
                link_target = "<unreadable>"
            links.append(f"{entry.name} -> {link_target}")
            continue
        if not entry.is_dir() or entry.name not in owners:
            continue
        try:
            is_whole_repo = (entry / ".claude-plugin" / "plugin.json").exists()
        except OSError:
            is_whole_repo = False
        if is_whole_repo:
            collisions.append(
                f"{entry.name}: whole-repository plugin clone inside ~/.claude/skills/ "
                "— extract inner skills/<name>/ instead"
            )
            continue
        owner = owners[entry.name]
        if owner in installed_plugins or (cache.exists() and (cache / owner).is_dir()):
            collisions.append(f"{entry.name}: shadows installed marketplace plugin {owner}")
        else:
            standalone.append(entry.name)

    if links:
        report.append(f"[skills_dir] info — {len(links)} symlink/reparse link(s):")
        report.extend(f"          {item}" for item in links)
    if standalone:
        report.append(
            f"[skills_dir] info — {len(standalone)} standalone skill dir(s): {', '.join(standalone)}"
        )
    if collisions:
        report.append(
            f"[skills_dir] {len(collisions)} unexpected non-symlink directory collision(s):"
        )
        report.extend(f"          {item}" for item in collisions)
        return len(collisions)
    report.append("[skills_dir] OK — no shadowing or misplaced plugin directory collisions.")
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


def _parse_frontmatter(path: Path) -> tuple[dict | None, str | None]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, "missing opening YAML frontmatter delimiter"
    parts = re.split(r"^---\s*$", text, maxsplit=2, flags=re.MULTILINE)
    if len(parts) < 3:
        return None, "missing closing YAML frontmatter delimiter"
    try:
        data = yaml.safe_load(parts[1])
    except yaml.YAMLError as exc:
        first_line = str(exc).splitlines()[0] if str(exc) else type(exc).__name__
        return None, f"invalid YAML frontmatter ({first_line})"
    if not isinstance(data, dict):
        return None, "frontmatter must be a YAML mapping"
    for field in ("name", "description"):
        val = data.get(field)
        if not isinstance(val, str) or not val.strip():
            return None, f"frontmatter missing non-empty '{field}'"
    return data, None


def check_installed_frontmatter(report, skill_dirs=None, catalog_path: Path = CATALOG):
    """Validate YAML frontmatter for deployed core + companion SKILL.md files."""
    if skill_dirs is None:
        skill_dirs = DEPLOYED_SKILL_DIRS
    catalog = _load_yaml(catalog_path)
    expected_names = {skill["name"] for _, skill in _iter_skills(catalog)}
    for companion in catalog.get("companions") or []:
        if isinstance(companion, dict) and companion.get("name"):
            expected_names.add(companion["name"])

    existing_dirs = [Path(d) for d in skill_dirs if Path(d).is_dir()]
    if not existing_dirs:
        report.append("[frontmatter] skipped — no deployed skill directories found.")
        return 0

    checked = 0
    errors = []
    for base in existing_dirs:
        for name in sorted(expected_names):
            skill_md = base / name / "SKILL.md"
            if not skill_md.is_file():
                continue
            checked += 1
            try:
                _, err = _parse_frontmatter(skill_md)
            except OSError as exc:
                err = f"unreadable ({type(exc).__name__})"
            if err:
                errors.append(f"{skill_md}: {err}")

    if errors:
        report.append(f"[frontmatter] {len(errors)} invalid SKILL.md frontmatter file(s):")
        report.extend(f"          {e}" for e in errors)
        return len(errors)
    report.append(f"[frontmatter] OK — {checked} deployed SKILL.md file(s) passed yaml.safe_load.")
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
    drift += check_installed_frontmatter(report)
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
