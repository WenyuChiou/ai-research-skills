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


def test_skills_dir_layout_skips_absent_and_flags_non_symlink_collisions(tmp_path):
    absent_report: list[str] = []
    assert drift.check_skills_dir_layout(
        absent_report, skills_dir=tmp_path / "no-skills", cache_root=tmp_path / "no-cache"
    ) == 0
    assert any("skipped" in line for line in absent_report)

    skills_dir = tmp_path / "skills"
    skills_dir.mkdir()
    cache_root = tmp_path / "cache"
    (cache_root / "academic-writing-skills" / "1.7.1").mkdir(parents=True)

    # Custom directory and symlink/reparse flat-host shims must not be flagged as errors.
    (skills_dir / "custom-local-skill").mkdir()
    shim_target = tmp_path / "shim-target"
    shim_target.mkdir()
    _make_dir_link(skills_dir / "manuscript-delegate-pass", shim_target)
    _make_dir_link(skills_dir / "paper-review", shim_target)

    clean_report: list[str] = []
    assert drift.check_skills_dir_layout(clean_report, skills_dir=skills_dir, cache_root=cache_root) == 0
    clean_text = "\n".join(clean_report)
    assert "symlink/reparse link(s)" in clean_text
    assert "manuscript-delegate-pass" in clean_text
    assert "OK" in clean_text

    # Real non-symlink directories colliding with marketplace plugin/skill names are flagged.
    for name in (
        "academic-writing-skills",
        "codex-delegate",
        "antigravity-delegate",
        "zotero-skills",
        "research-hub",
    ):
        (skills_dir / name).mkdir()

    dirty_report: list[str] = []
    assert drift.check_skills_dir_layout(dirty_report, skills_dir=skills_dir, cache_root=cache_root) == 5
    dirty_text = "\n".join(dirty_report)
    assert "academic-writing-skills: collides with marketplace plugin/skill (also in cache)" in dirty_text
    assert "research-hub:" in dirty_text
    assert "symlink/reparse link(s)" in dirty_text
