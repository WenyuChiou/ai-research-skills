"""Offline cross-platform deploy script contracts (Bash + PowerShell)."""
from pathlib import Path
import os
import shutil
import subprocess

import pytest
import yaml

from tests.test_install_contract import _BASH, _POWERSHELL, _bash_script_arg

ROOT = Path(__file__).resolve().parents[1]


def _catalog_skills() -> list[str]:
    catalog = yaml.safe_load((ROOT / "catalog/skills.yml").read_text(encoding="utf-8"))
    return [skill["name"] for family in catalog["families"] for skill in family["skills"]]


def _build_synthetic_sources(base: Path) -> Path:
    repo_skills = {
        "research-hub": [
            "research-hub",
            "paper-summarize",
            "literature-triage-matrix",
            "notebooklm-brief-verifier",
            "zotero-library-curator",
            "gap-to-topic",
            "research-design-helper",
            "paper-memory-builder",
            "research-context-compressor",
            "research-project-orienter",
            "research-workflow-orchestrator",
            "research-hub-multi-ai",
        ],
        "academic-writing-skills": ["academic-writing-skills", "paper-review"],
        "zotero-skills": ["zotero-skills"],
        "codex-delegate": ["codex-delegate"],
        "antigravity-delegate": ["antigravity-delegate"],
    }
    for repo_slug, skills in repo_skills.items():
        for skill in skills:
            skill_dir = base / repo_slug / "skills" / skill
            skill_dir.mkdir(parents=True, exist_ok=True)
            (skill_dir / "SKILL.md").write_text(f"# {skill}\n", encoding="utf-8")
    return base


def test_bash_deploy_dry_run_is_repeatable_and_side_effect_free(tmp_path):
    env = dict(os.environ, HOME=str(tmp_path))
    cmd = [
        _BASH,
        _bash_script_arg(ROOT / "scripts/deploy.sh"),
        "--platform",
        "codex",
        "--with-workstation",
        "--dry-run",
    ]
    first = subprocess.run(cmd, env=env, cwd=tmp_path, capture_output=True, text=True)
    second = subprocess.run(cmd, env=env, cwd=tmp_path, capture_output=True, text=True)
    assert first.returncode == second.returncode == 0, first.stderr
    assert first.stdout == second.stdout
    assert "[Environment Check]" in first.stdout
    assert "research-hub doctor" in first.stdout
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize(
    "args",
    [["--platform"], ["--platform", "bogus"], ["--scope", "bogus"], ["--unknown"]],
)
def test_bash_deploy_rejects_invalid_arguments(args, tmp_path):
    result = subprocess.run(
        [_BASH, _bash_script_arg(ROOT / "scripts/deploy.sh"), *args],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "error:" in result.stderr


def test_bash_deploy_copies_all_17_leaf_skills_from_source_root(tmp_path):
    src_root = _build_synthetic_sources(tmp_path / "sources")
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    env = dict(os.environ, HOME=str(fake_home))
    cmd = [
        _BASH,
        _bash_script_arg(ROOT / "scripts/deploy.sh"),
        "--platform",
        "codex",
        "--source-root",
        _bash_script_arg(src_root),
    ]
    result = subprocess.run(cmd, env=env, cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    expected = set(_catalog_skills())
    assert len(expected) == 17
    installed = {
        p.name
        for p in (fake_home / ".codex" / "skills").iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    }
    assert installed == expected


@pytest.mark.skipif(_POWERSHELL is None, reason="PowerShell runtime not available")
def test_powershell_deploy_dry_run_and_offline_source_copy(tmp_path):
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    env = dict(os.environ, HOME=str(fake_home))
    dry_cmd = [
        _POWERSHELL,
        "-NoLogo",
        "-NoProfile",
        "-File",
        str(ROOT / "scripts/deploy.ps1"),
        "-Platform",
        "antigravity",
        "-WithWorkstation",
        "-DryRun",
    ]
    first = subprocess.run(dry_cmd, env=env, cwd=tmp_path, capture_output=True, text=True)
    second = subprocess.run(dry_cmd, env=env, cwd=tmp_path, capture_output=True, text=True)
    assert first.returncode == second.returncode == 0, first.stderr
    assert first.stdout == second.stdout
    assert "[Environment Check]" in first.stdout
    assert "research-hub doctor" in first.stdout
    assert not list(fake_home.iterdir())

    bad = subprocess.run(
        [
            _POWERSHELL,
            "-NoLogo",
            "-NoProfile",
            "-File",
            str(ROOT / "scripts/deploy.ps1"),
            "-Platform",
            "bogus",
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
    )
    assert bad.returncode != 0

    src_root = _build_synthetic_sources(tmp_path / "sources")
    real_cmd = [
        _POWERSHELL,
        "-NoLogo",
        "-NoProfile",
        "-File",
        str(ROOT / "scripts/deploy.ps1"),
        "-Platform",
        "antigravity",
        "-SourceRoot",
        str(src_root),
    ]
    real = subprocess.run(real_cmd, env=env, cwd=tmp_path, capture_output=True, text=True)
    assert real.returncode == 0, real.stderr
    expected = set(_catalog_skills())
    installed = {
        p.name
        for p in (fake_home / ".agents" / "skills").iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    }
    assert installed == expected
