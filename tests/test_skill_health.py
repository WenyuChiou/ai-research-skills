from __future__ import annotations

import json
import os
import subprocess
import urllib.error
from pathlib import Path

import pytest
import yaml

from scripts import check_skill_drift as drift
from scripts import check_skill_health as health


def _write_fixture(tmp_path: Path, *, marketplace_version: str = "1.0.0") -> tuple[Path, Path]:
    catalog = {
        "version": 3,
        "families": [{
            "skills": [{
                "name": "demo-skill",
                "repo_url": "https://github.com/WenyuChiou/demo-plugin",
                "skill_url": "https://github.com/WenyuChiou/demo-plugin/blob/main/skills/demo-skill/SKILL.md",
                "lifecycle_status": "active",
                "mutation_class": "local-reversible",
                "human_gates": [],
            }],
        }],
    }
    marketplace = {
        "metadata": {"version": "9.9.9"},
        "plugins": [{
            "name": "demo-plugin",
            "version": marketplace_version,
            "source": {
                "source": "url",
                "url": "https://github.com/WenyuChiou/demo-plugin.git",
                "ref": "main",
            },
        }],
    }
    catalog_path = tmp_path / "skills.yml"
    marketplace_path = tmp_path / "marketplace.json"
    catalog_path.write_text(yaml.safe_dump(catalog), encoding="utf-8")
    marketplace_path.write_text(json.dumps(marketplace), encoding="utf-8")
    return catalog_path, marketplace_path


def _install_fixture(monkeypatch, tmp_path: Path, *, source_version: str = "1.0.0") -> None:
    catalog_path, marketplace_path = _write_fixture(tmp_path)
    monkeypatch.setattr(health, "CATALOG", catalog_path)
    monkeypatch.setattr(health, "MARKETPLACE", marketplace_path)
    monkeypatch.setattr(
        health,
        "_request_json",
        lambda _url: {"archived": False, "default_branch": "main"},
    )

    def request_text(url: str) -> str:
        if ".claude-plugin/plugin.json" in url:
            return json.dumps({"name": "demo-plugin", "version": source_version})
        return "---\nname: demo-skill\n---\n# Demo\n"

    monkeypatch.setattr(health, "_request_text", request_text)


def test_frontmatter_name_never_uses_body_name_field():
    text = "---\ndescription: missing identity\n---\nBody fixture:\nname: demo-skill\n"
    assert health._frontmatter_name(text) is None


def test_remote_manifest_version_drift_requires_human_review(monkeypatch, tmp_path):
    _install_fixture(monkeypatch, tmp_path, source_version="1.1.0")
    report = health.run_checks()
    assert report["status"] == "needs_human_review"
    assert any(item["check"] == "plugin_version_drift" for item in report["findings"])


def test_missing_remote_plugin_manifest_is_an_error(monkeypatch, tmp_path):
    _install_fixture(monkeypatch, tmp_path)

    def missing_manifest(url: str) -> str:
        if ".claude-plugin/plugin.json" in url:
            raise urllib.error.HTTPError(url, 404, "missing", {}, None)
        return "---\nname: demo-skill\n---\n"

    monkeypatch.setattr(health, "_request_text", missing_manifest)
    report = health.run_checks()
    finding = next(item for item in report["findings"] if item["check"] == "plugin_manifest_fetch")
    assert finding["severity"] == "error"


def test_healthy_remote_fixture_passes(monkeypatch, tmp_path):
    _install_fixture(monkeypatch, tmp_path)
    assert health.run_checks()["status"] == "pass"


def test_monthly_workflow_preserves_human_loop_on_checker_failure():
    workflow = (health.ROOT / ".github" / "workflows" / "monthly-skill-health.yml").read_text(encoding="utf-8")
    assert workflow.count("if: always()") >= 3
    assert "continue-on-error: true" in workflow
    assert "checker_crash" in workflow
    assert 'issue["title"] == title' in workflow
    assert '"gh", "issue", "close"' in workflow
    assert "skill-health" in workflow
    assert "github.run_id" in workflow


def _make_dir_link(link_path: Path, target_path: Path) -> None:
    try:
        link_path.symlink_to(target_path, target_is_directory=True)
    except OSError:
        if os.name != "nt":
            raise
        subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link_path), str(target_path)],
            check=True,
            capture_output=True,
            text=True,
        )


def test_installed_plugins_json_skips_absent_and_handles_malformed(tmp_path):
    report: list[str] = []
    assert drift.check_installed_plugins_json(
        report, installed_json=tmp_path / "missing.json", pins={"academic-writing-skills": "1.7.1"}
    ) == 0
    assert any("skipped" in line for line in report)

    bad_json = tmp_path / "bad.json"
    bad_json.write_text("{not-json", encoding="utf-8")
    bad_report: list[str] = []
    assert drift.check_installed_plugins_json(
        bad_report, installed_json=bad_json, pins={"academic-writing-skills": "1.7.1"}
    ) == 1
    assert any("malformed JSON" in line for line in bad_report)

    bad_shape = tmp_path / "shape.json"
    bad_shape.write_text(json.dumps({"version": 2, "plugins": []}), encoding="utf-8")
    shape_report: list[str] = []
    assert drift.check_installed_plugins_json(
        shape_report, installed_json=bad_shape, pins={"academic-writing-skills": "1.7.1"}
    ) == 1
    assert any("malformed installed_plugins.json" in line for line in shape_report)


def test_installed_plugins_json_detects_version_and_path_drift(tmp_path):
    pins = {
        "academic-writing-skills": "1.7.1",
        "codex-delegate": "0.1.6",
        "antigravity-delegate": "0.1.4",
    }
    installed = tmp_path / "installed_plugins.json"

    # Healthy subset: antigravity-delegate not installed (info only), external plugin ignored.
    installed.write_text(
        json.dumps(
            {
                "version": 2,
                "plugins": {
                    "academic-writing-skills@ai-research-skills": [
                        {
                            "scope": "user",
                            "version": "1.7.1",
                            "installPath": r"C:\Users\demo\.claude\plugins\cache\ai-research-skills\academic-writing-skills\1.7.1",
                        }
                    ],
                    "codex-delegate@ai-research-skills": [
                        {
                            "scope": "user",
                            "version": "0.1.6",
                            "installPath": "/home/demo/.claude/plugins/cache/ai-research-skills/codex-delegate/0.1.6",
                        }
                    ],
                    "other-plugin@other-marketplace": [
                        {"scope": "user", "version": "0.0.1", "installPath": "/tmp/other/0.0.1"}
                    ],
                },
            }
        ),
        encoding="utf-8",
    )
    ok_report: list[str] = []
    assert drift.check_installed_plugins_json(ok_report, installed_json=installed, pins=pins) == 0
    assert any("OK" in line for line in ok_report)
    assert any("not installed in registry: antigravity-delegate" in line for line in ok_report)

    # Drift: stale version on academic-writing-skills + stale installPath on codex-delegate.
    installed.write_text(
        json.dumps(
            {
                "version": 2,
                "plugins": {
                    "academic-writing-skills@ai-research-skills": [
                        {
                            "scope": "user",
                            "version": "1.4.3",
                            "installPath": r"C:\Users\demo\.claude\plugins\cache\ai-research-skills\academic-writing-skills\1.4.3",
                        }
                    ],
                    "codex-delegate@ai-research-skills": [
                        {
                            "scope": "user",
                            "version": "0.1.6",
                            "installPath": r"C:\Users\demo\.claude\plugins\cache\ai-research-skills\codex-delegate\0.1.5",
                        }
                    ],
                },
            }
        ),
        encoding="utf-8",
    )
    drift_report: list[str] = []
    assert drift.check_installed_plugins_json(drift_report, installed_json=installed, pins=pins) == 2
    joined = "\n".join(drift_report)
    assert "version '1.4.3' != pin '1.7.1'" in joined
    assert "does not match .../codex-delegate/0.1.6" in joined


def test_skills_dir_layout_allows_standalone_and_shims_while_flagging_shadows_and_clones(tmp_path):
    absent_report: list[str] = []
    assert drift.check_skills_dir_layout(
        absent_report,
        skills_dir=tmp_path / "no-skills",
        cache_root=tmp_path / "no-cache",
        installed_json=tmp_path / "no-installed.json",
    ) == 0
    assert any("skipped" in line for line in absent_report)

    skills_dir = tmp_path / "skills"
    skills_dir.mkdir()
    cache_root = tmp_path / "cache"
    absent_registry = tmp_path / "absent_installed.json"

    # (a) Standalone skill dirs (e.g. `research-hub setup`) with empty/absent cache & registry -> 0 drift.
    (skills_dir / "custom-local-skill").mkdir()
    (skills_dir / "research-hub").mkdir()
    (skills_dir / "research-context-compressor").mkdir()
    shim_target = tmp_path / "shim-target"
    shim_target.mkdir()
    _make_dir_link(skills_dir / "manuscript-delegate-pass", shim_target)
    _make_dir_link(skills_dir / "paper-review", shim_target)

    standalone_report: list[str] = []
    assert drift.check_skills_dir_layout(
        standalone_report,
        skills_dir=skills_dir,
        cache_root=cache_root,
        installed_json=absent_registry,
    ) == 0
    standalone_text = "\n".join(standalone_report)
    assert "symlink/reparse link(s)" in standalone_text
    assert "manuscript-delegate-pass" in standalone_text
    assert "standalone skill dir(s): research-context-compressor, research-hub" in standalone_text
    assert "OK" in standalone_text

    # (b) Skill dirs shadowing cached parent plugin (`research-workspace`) or registered plugin -> drift.
    (cache_root / "research-workspace" / "0.5.47").mkdir(parents=True)
    registry = tmp_path / "installed_plugins.json"
    registry.write_text(
        json.dumps(
            {
                "version": 2,
                "plugins": {
                    "codex-delegate@ai-research-skills": [
                        {
                            "scope": "user",
                            "version": "0.1.6",
                            "installPath": str(cache_root / "codex-delegate" / "0.1.6"),
                        }
                    ]
                },
            }
        ),
        encoding="utf-8",
    )
    (skills_dir / "codex-delegate").mkdir()
    (skills_dir / "zotero-skills").mkdir()  # not cached or registered -> still standalone info

    # (c) Misplaced whole-repository clone inside ~/.claude/skills/ -> drift even without cache.
    whole_repo = skills_dir / "antigravity-delegate"
    (whole_repo / ".claude-plugin").mkdir(parents=True)
    (whole_repo / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": "antigravity-delegate", "version": "0.1.4"}), encoding="utf-8"
    )

    shadow_report: list[str] = []
    assert drift.check_skills_dir_layout(
        shadow_report,
        skills_dir=skills_dir,
        cache_root=cache_root,
        installed_json=registry,
    ) == 4
    shadow_text = "\n".join(shadow_report)
    assert "research-hub: shadows installed marketplace plugin research-workspace" in shadow_text
    assert "research-context-compressor: shadows installed marketplace plugin research-workspace" in shadow_text
    assert "codex-delegate: shadows installed marketplace plugin codex-delegate" in shadow_text
    assert "antigravity-delegate: whole-repository plugin clone" in shadow_text
    assert "standalone skill dir(s): zotero-skills" in shadow_text


def test_drift_checks_handle_permission_error_and_continue_main(monkeypatch, tmp_path, capsys):
    skills_dir = tmp_path / "skills"
    skills_dir.mkdir()
    cache_root = tmp_path / "cache"
    (cache_root / "academic-writing-skills" / "1.7.1").mkdir(parents=True)
    absent_registry = tmp_path / "missing.json"

    orig_iterdir = Path.iterdir

    def guarded_iterdir(self: Path):
        if self == skills_dir or self == cache_root / "academic-writing-skills":
            raise PermissionError("access denied")
        return orig_iterdir(self)

    monkeypatch.setattr(Path, "iterdir", guarded_iterdir)

    skills_report: list[str] = []
    assert drift.check_skills_dir_layout(
        skills_report,
        skills_dir=skills_dir,
        cache_root=cache_root,
        installed_json=absent_registry,
    ) == 1
    assert any("unreadable skills directory (PermissionError)" in line for line in skills_report)

    monkeypatch.setattr(drift, "CACHE_ROOT", cache_root)
    monkeypatch.setattr(drift, "SKILLS_DIR", skills_dir)
    monkeypatch.setattr(drift, "INSTALLED_PLUGINS_JSON", absent_registry)
    monkeypatch.setattr(drift, "check_links", lambda report: report.append("[links] OK") or 0)
    monkeypatch.setattr(drift, "check_installed_frontmatter", lambda report: report.append("[frontmatter] OK") or 0)
    monkeypatch.setattr(drift, "check_verified_on", lambda report, _days: report.append("[verified_on] OK") or 0)
    monkeypatch.setattr(drift, "check_changelog", lambda report: report.append("[changelog] OK") or 0)
    monkeypatch.setattr(drift.sys, "argv", ["check_skill_drift.py"])

    with pytest.raises(SystemExit) as excinfo:
        drift.main()
    assert excinfo.value.code == 0
    out = capsys.readouterr().out
    assert "unreadable cache directory (PermissionError)" in out
    assert "unreadable skills directory (PermissionError)" in out
    assert "[verified_on] OK" in out
    assert "[changelog] OK" in out
    assert "RESULT: 2 drift item(s) found." in out


def test_check_installed_frontmatter_flags_unquoted_colon_and_passes_valid(tmp_path):
    catalog = tmp_path / "skills.yml"
    catalog.write_text(
        "families:\n"
        "  - skills:\n"
        "      - name: demo-valid\n"
        "companions:\n"
        "  - name: demo-broken\n",
        encoding="utf-8",
    )
    deploy_dir = tmp_path / "skills"
    (deploy_dir / "demo-valid").mkdir(parents=True)
    (deploy_dir / "demo-valid" / "SKILL.md").write_text(
        "---\n"
        "name: demo-valid\n"
        "description: >-\n"
        "  Valid description: with colon folded safely.\n"
        "---\n# Valid\n",
        encoding="utf-8",
    )
    (deploy_dir / "demo-broken").mkdir(parents=True)
    (deploy_dir / "demo-broken" / "SKILL.md").write_text(
        "---\n"
        "name: demo-broken\n"
        "description: Invalid description: unquoted colon breaks YAML.\n"
        "---\n# Broken\n",
        encoding="utf-8",
    )

    report = []
    errors = drift.check_installed_frontmatter(report, skill_dirs=[deploy_dir], catalog_path=catalog)
    assert errors == 1
    assert any("demo-broken" in line and "invalid YAML frontmatter" in line for line in report)
    assert not any("demo-valid" in line for line in report)

    # Fix broken file and re-verify clean pass
    (deploy_dir / "demo-broken" / "SKILL.md").write_text(
        "---\n"
        "name: demo-broken\n"
        'description: "Fixed description: quoted safely."\n'
        "---\n# Fixed\n",
        encoding="utf-8",
    )
    clean_report = []
    assert drift.check_installed_frontmatter(clean_report, skill_dirs=[deploy_dir], catalog_path=catalog) == 0
    assert any("2 deployed SKILL.md file(s) passed yaml.safe_load" in line for line in clean_report)
