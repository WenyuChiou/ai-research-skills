"""Offline cross-platform deploy script contracts (Bash + PowerShell)."""
from pathlib import Path
import os
import shutil
import subprocess

import pytest
import yaml

from tests.test_install_contract import _BASH, _POWERSHELL, _bash_script_arg

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def isolate_codex_home(monkeypatch):
    # A caller's CODEX_HOME takes precedence over our synthetic HOME.
    monkeypatch.delenv("CODEX_HOME", raising=False)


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
            "research-analysis-verifier",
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
    (base / "zotero-skills" / "scripts").mkdir(parents=True, exist_ok=True)
    (base / "zotero-skills" / "scripts" / "zotero_client.py").write_text("# zotero_client\n", encoding="utf-8")
    (base / "zotero-skills" / "scripts" / "add_literature.py").write_text("# add_literature\n", encoding="utf-8")
    (base / "zotero-skills" / "config.example.json").write_text("{}\n", encoding="utf-8")
    return base


def _isolated_xdg_env(tmp_path: Path, fake_home: Path) -> dict[str, str]:
    xdg = tmp_path / "xdg"
    xdg.mkdir(exist_ok=True)
    return dict(
        os.environ,
        HOME=str(fake_home),
        XDG_CACHE_HOME=str(xdg / "cache"),
        XDG_DATA_HOME=str(xdg / "data"),
        XDG_CONFIG_HOME=str(xdg / "config"),
        DOTNET_CLI_HOME=str(xdg / "dotnet"),
    )


@pytest.fixture(params=["bash", "powershell"])
def deploy_check(request, tmp_path):
    """Exercise host selection using only local directories, without a live host."""
    home = tmp_path / "home"
    home.mkdir()
    env = _isolated_xdg_env(tmp_path, home)
    env["PATH"] = str(tmp_path)  # deploy.sh also searches /usr/bin
    if request.param == "powershell":
        if not _POWERSHELL:
            pytest.skip("PowerShell runtime not available")
        cmd = [_POWERSHELL, "-NoLogo", "-NoProfile", "-File", str(ROOT / "scripts/deploy.ps1")]
        platform_flag, check_flag, source_flag = "-Platform", "-Check", "-SourceRoot"
    else:
        if any(shutil.which(name, path="/usr/bin") for name in ("claude", "codex", "gemini", "agy", "cursor")):
            pytest.skip("System AI CLI prevents isolated host detection")
        cmd = [_BASH, _bash_script_arg(ROOT / "scripts/deploy.sh")]
        platform_flag, check_flag, source_flag = "--platform", "--check", "--source-root"

    def run(platform="auto", source=None, check=True):
        args = [*cmd, platform_flag, platform]
        if check:
            args.append(check_flag)
        if source:
            args.extend([source_flag, _bash_script_arg(source) if request.param == "bash" else str(source)])
        return subprocess.run(args, cwd=tmp_path, env=env, capture_output=True, text=True)

    return run


def test_auto_without_hosts_stops_before_writes_and_offers_explicit_target(deploy_check, tmp_path):
    src_root = _build_synthetic_sources(tmp_path / "sources")
    (tmp_path / "home" / ".cursor").touch()  # a regular file is not a host directory
    for check in (True, False):
        result = deploy_check(source=src_root, check=check)
        assert result.returncode != 0
        assert "platform codex" in result.stderr.lower()
        assert "[Fetch]" not in result.stdout
        assert not list((tmp_path / "home").glob("*/skills"))
    explicit = deploy_check("codex")
    assert explicit.returncode == 0 and "missing=18" in explicit.stdout
    all_hosts = deploy_check("all")
    assert all_hosts.returncode == 0 and "missing=90" in all_hosts.stdout


def test_auto_detects_only_present_hosts_and_counts_uncompared_installs(deploy_check, tmp_path):
    home = tmp_path / "home"
    (home / ".claude").mkdir()
    target = home / ".codex" / "skills" / "research-hub"
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text("# research-hub\n", encoding="utf-8")
    (target / ".flat_shim_origin.json").write_text("{}", encoding="utf-8")
    offline = deploy_check()
    assert offline.returncode == 0, offline.stderr
    rows = offline.stdout.splitlines()[1:-1]
    assert {line.split()[0] for line in rows} == {"codex", "claude-code"}
    summary = offline.stdout.splitlines()[-1]
    assert "installed=1" in summary and "up-to-date=0" in summary and "missing=35" in summary
    compared = deploy_check(source=_build_synthetic_sources(tmp_path / "sources"))
    assert compared.returncode == 0, compared.stderr
    summary = compared.stdout.splitlines()[-1]
    assert "up-to-date=1" in summary and "installed=0" in summary and "missing=35" in summary


def test_check_compares_bundled_files_even_when_skill_text_matches(deploy_check, tmp_path):
    sources = _build_synthetic_sources(tmp_path / "sources [offline]")
    installed = tmp_path / "home" / ".codex" / "skills"
    for slug in ("zotero-skills", "codex-delegate", "antigravity-delegate"):
        shutil.copytree(sources / slug / "skills" / slug, installed / slug)
    wrapper = sources / "codex-delegate/skills/codex-delegate/scripts/run_codex.sh"
    wrapper.parent.mkdir()
    wrapper.write_text("current", encoding="utf-8")
    (installed / "codex-delegate/scripts").mkdir()
    old = installed / "codex-delegate/scripts/run_codex.sh"
    old.write_text("previous", encoding="utf-8")
    guide = sources / "antigravity-delegate/skills/antigravity-delegate/references/guide v2.md"
    guide.parent.mkdir()
    guide.write_text("new guidance", encoding="utf-8")

    def statuses():
        result = deploy_check("codex", source=sources)
        assert result.returncode == 0, result.stderr
        return {line.split()[1]: line.split()[2] for line in result.stdout.splitlines()[1:-1]}

    # A manual leaf-only install lacks the repo-level Zotero client. A wrapper
    # or a reference can also change upstream without touching SKILL.md.
    expected = {"zotero-skills", "codex-delegate", "antigravity-delegate"}
    assert {k for k, v in statuses().items() if v == "update-available"} == expected
    assert old.read_text(encoding="utf-8") == "previous"
    assert not (installed / "zotero-skills/scripts").exists()
    shutil.copytree(sources / "zotero-skills/scripts", installed / "zotero-skills/scripts")
    shutil.copy2(sources / "zotero-skills/config.example.json", installed / "zotero-skills")
    shutil.copy2(wrapper, old)
    shutil.copytree(guide.parent, installed / "antigravity-delegate/references")
    assert {k for k, v in statuses().items() if v == "up-to-date"} == expected

    # An incomplete source cannot establish a working Zotero install.
    (sources / "zotero-skills/scripts/zotero_client.py").unlink()
    assert statuses()["zotero-skills"] == "update-available"


def test_bash_deploy_dry_run_is_repeatable_and_side_effect_free(tmp_path):
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    env = _isolated_xdg_env(tmp_path, fake_home)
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
    assert "Dry Run] research-hub setup" not in first.stdout
    assert "zotero-skills (master) scripts/" in first.stdout
    for host_dir in (".claude", ".codex", ".gemini", ".agents", ".cursor"):
        assert not (fake_home / host_dir).exists()
        assert not (tmp_path / host_dir).exists()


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


def test_bash_deploy_copies_all_18_leaf_skills_from_source_root(tmp_path):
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
    assert len(expected) == 18
    installed = {
        p.name
        for p in (fake_home / ".codex" / "skills").iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    }
    assert installed == expected
    assert (fake_home / ".codex" / "skills" / "zotero-skills" / "scripts" / "zotero_client.py").is_file()
    assert (fake_home / ".codex" / "skills" / "zotero-skills" / "config.example.json").is_file()


@pytest.mark.skipif(_POWERSHELL is None, reason="PowerShell runtime not available")
def test_powershell_deploy_dry_run_and_offline_source_copy(tmp_path):
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    env = _isolated_xdg_env(tmp_path, fake_home)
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
    assert "Dry Run] research-hub setup" not in first.stdout
    assert "zotero-skills (master) scripts/" in first.stdout
    for host_dir in (".claude", ".codex", ".gemini", ".agents", ".cursor"):
        assert not (fake_home / host_dir).exists()
        assert not (tmp_path / host_dir).exists()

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
    assert (fake_home / ".agents" / "skills" / "zotero-skills" / "scripts" / "zotero_client.py").is_file()
    assert (fake_home / ".agents" / "skills" / "zotero-skills" / "config.example.json").is_file()


def test_deploy_scope_project_installs_into_cwd_not_home(tmp_path):
    src_root = _build_synthetic_sources(tmp_path / "sources")
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    project_dir = tmp_path / "proj"
    project_dir.mkdir()
    custom_codex = tmp_path / "custom_codex_home"
    env = {**_isolated_xdg_env(tmp_path, fake_home), "CODEX_HOME": str(custom_codex)}

    bash_res = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--scope",
            "project",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=project_dir,
        capture_output=True,
        text=True,
    )
    assert bash_res.returncode == 0, bash_res.stderr
    expected = set(_catalog_skills())
    assert {
        p.name
        for p in (project_dir / ".codex" / "skills").iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    } == expected
    assert (project_dir / ".codex" / "skills" / "zotero-skills" / "scripts" / "zotero_client.py").is_file()
    assert not (fake_home / ".codex").exists()
    assert not custom_codex.exists()

    if _POWERSHELL is not None:
        ps_proj = tmp_path / "ps_proj"
        ps_proj.mkdir()
        ps_res = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-Scope",
                "project",
                "-SourceRoot",
                str(src_root),
            ],
            env=env,
            cwd=ps_proj,
            capture_output=True,
            text=True,
        )
        assert ps_res.returncode == 0, ps_res.stderr
        assert {
            p.name
            for p in (ps_proj / ".codex" / "skills").iterdir()
            if p.is_dir() and (p / "SKILL.md").is_file()
        } == expected
        assert (ps_proj / ".codex" / "skills" / "zotero-skills" / "scripts" / "zotero_client.py").is_file()
        assert not (fake_home / ".codex").exists()
        assert not custom_codex.exists()


def test_deploy_stages_atomically_and_backs_up_existing_skill_customizations(tmp_path):
    src_root = _build_synthetic_sources(tmp_path / "sources")
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    env = _isolated_xdg_env(tmp_path, fake_home)

    first = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert first.returncode == 0, first.stderr

    custom_cfg = fake_home / ".codex" / "skills" / "zotero-skills" / "config.json"
    custom_cfg.write_text('{"custom": true}', encoding="utf-8")

    second = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert second.returncode == 0, second.stderr
    assert "[Backup]" in second.stdout
    backups = list((fake_home / ".codex" / "skills" / ".backups").iterdir())
    assert len(backups) == 1
    assert (backups[0] / "zotero-skills" / "config.json").read_text(encoding="utf-8") == '{"custom": true}'

    # Break source and ensure existing installed skills remain intact with no leftover staging dir.
    (src_root / "zotero-skills" / "scripts" / "zotero_client.py").unlink()
    failed = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert failed.returncode != 0
    assert "zotero_client.py" in failed.stderr
    assert {
        p.name
        for p in (fake_home / ".codex" / "skills").iterdir()
        if p.is_dir() and not p.name.startswith(".") and (p / "SKILL.md").is_file()
    } == set(_catalog_skills())
    assert not list((fake_home / ".codex" / "skills").glob(".staging-*"))

    if _POWERSHELL is not None:
        ps_src = _build_synthetic_sources(tmp_path / "ps_sources")
        ps_home = tmp_path / "ps_home"
        ps_home.mkdir()
        ps_env = _isolated_xdg_env(tmp_path, ps_home)
        r1 = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-SourceRoot",
                str(ps_src),
            ],
            env=ps_env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert r1.returncode == 0, r1.stderr
        (ps_home / ".codex" / "skills" / "zotero-skills" / "config.json").write_text('{"ps": true}', encoding="utf-8")
        r2 = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-SourceRoot",
                str(ps_src),
            ],
            env=ps_env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert r2.returncode == 0, r2.stderr
        assert "[Backup]" in r2.stdout
        ps_backups = list((ps_home / ".codex" / "skills" / ".backups").iterdir())
        assert len(ps_backups) == 1
        assert (ps_backups[0] / "zotero-skills" / "config.json").read_text(encoding="utf-8") == '{"ps": true}'

        (ps_src / "zotero-skills" / "scripts" / "zotero_client.py").unlink()
        r3 = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-SourceRoot",
                str(ps_src),
            ],
            env=ps_env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert r3.returncode != 0
        assert not list((ps_home / ".codex" / "skills").glob(".staging-*"))
        assert {
            p.name
            for p in (ps_home / ".codex" / "skills").iterdir()
            if p.is_dir() and not p.name.startswith(".") and (p / "SKILL.md").is_file()
        } == set(_catalog_skills())


@pytest.mark.skipif(_POWERSHELL is None, reason="PowerShell runtime not available")
def test_powershell_deploy_handles_square_brackets_in_paths(tmp_path):
    src_root = _build_synthetic_sources(tmp_path / "sources [v1]")
    fake_home = tmp_path / "home [user]"
    fake_home.mkdir()
    proj = tmp_path / "project [draft]"
    proj.mkdir()
    # Sibling decoy directory matching wildcard pattern `[draft]` -> `d` must stay untouched.
    decoy = tmp_path / "project d"
    decoy.mkdir()
    env = _isolated_xdg_env(tmp_path, fake_home)

    cmd = [
        _POWERSHELL,
        "-NoLogo",
        "-NoProfile",
        "-File",
        str(ROOT / "scripts/deploy.ps1"),
        "-Platform",
        "codex",
        "-Scope",
        "project",
        "-SourceRoot",
        str(src_root),
    ]
    r1 = subprocess.run(cmd, env=env, cwd=proj, capture_output=True, text=True)
    assert r1.returncode == 0, r1.stderr

    skills_dir = proj / ".codex" / "skills"
    assert {
        p.name
        for p in skills_dir.iterdir()
        if p.is_dir() and not p.name.startswith(".") and (p / "SKILL.md").is_file()
    } == set(_catalog_skills())
    assert (skills_dir / "zotero-skills" / "scripts" / "zotero_client.py").is_file()

    (skills_dir / "zotero-skills" / "config.json").write_text('{"bracket": true}', encoding="utf-8")
    r2 = subprocess.run(cmd, env=env, cwd=proj, capture_output=True, text=True)
    assert r2.returncode == 0, r2.stderr
    assert "[Backup]" in r2.stdout
    backups = list((skills_dir / ".backups").iterdir())
    assert len(backups) == 1
    assert (backups[0] / "zotero-skills" / "config.json").read_text(encoding="utf-8") == '{"bracket": true}'
    assert not list(skills_dir.glob(".staging-*"))
    assert not list(decoy.iterdir())


def _add_companion_sources(src_root: Path) -> None:
    for slug in ("research-talk-coach", "technical-visual-explainer"):
        sdir = src_root / slug / "skills" / slug
        (sdir / "references").mkdir(parents=True, exist_ok=True)
        (sdir / "SKILL.md").write_text(f"---\nname: {slug}\n---\n# {slug}\n", encoding="utf-8", newline="\n")
        (sdir / "references" / "guide.md").write_text("# guide\n", encoding="utf-8", newline="\n")


def test_deploy_check_mode_and_protects_git_clones_and_personal_overrides(tmp_path):
    src_root = _build_synthetic_sources(tmp_path / "sources")
    _add_companion_sources(src_root)
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    env = _isolated_xdg_env(tmp_path, fake_home)
    skills_dir = fake_home / ".codex" / "skills"
    skills_dir.mkdir(parents=True)

    # 1. Pre-existing git clone + .personal-override folder
    aws_git = skills_dir / "academic-writing-skills"
    aws_git.mkdir()
    (aws_git / ".git").mkdir()
    (aws_git / "SKILL.md").write_text("LOCAL GIT CLONE", encoding="utf-8")

    rtc = skills_dir / "research-talk-coach"
    (rtc / "references").mkdir(parents=True)
    (rtc / ".personal-override").write_text("personal profile overlay\n", encoding="utf-8")
    (rtc / "SKILL.md").write_text("PERSONAL RTC", encoding="utf-8")
    (rtc / "references" / "wenyu-profile.md").write_text("private notes", encoding="utf-8")

    # 2. --check is strictly read-only and flags missing / skipped:git-clone / skipped:personal-override
    chk = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--with-companions",
            "--check",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert chk.returncode == 0, chk.stderr
    assert "skipped:git-clone" in chk.stdout
    assert "skipped:personal-override" in chk.stdout
    assert "missing" in chk.stdout
    assert not (skills_dir / "research-analysis-verifier").exists()

    # 3. Deploy with companions: installs 18 new skills (18 core minus 1 protected core + 1 companion) and preserves protected dirs untouched
    dep = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--with-companions",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert dep.returncode == 0, dep.stderr
    assert "[Protected]" in dep.stdout
    assert (aws_git / "SKILL.md").read_text(encoding="utf-8") == "LOCAL GIT CLONE"
    assert (rtc / "SKILL.md").read_text(encoding="utf-8") == "PERSONAL RTC"
    assert (rtc / "references" / "wenyu-profile.md").is_file()
    assert (skills_dir / "research-analysis-verifier" / "SKILL.md").is_file()
    assert (skills_dir / "technical-visual-explainer" / "SKILL.md").is_file()
    assert (skills_dir / "research-analysis-verifier" / ".ai-research-skills-receipt.json").is_file()

    # 4. Second --check reports up-to-date on clean installs; editing a receipt-tracked file switches it to skipped:personal-override
    (skills_dir / "gap-to-topic" / "SKILL.md").write_text("LOCAL HAND EDIT", encoding="utf-8")
    chk2 = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--with-companions",
            "--check",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert chk2.returncode == 0
    assert "up-to-date" in chk2.stdout

    dep2 = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--with-companions",
            "--source-root",
            _bash_script_arg(src_root),
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert dep2.returncode == 0
    assert (skills_dir / "gap-to-topic" / "SKILL.md").read_text(encoding="utf-8") == "LOCAL HAND EDIT"

    if _POWERSHELL is not None:
        ps_chk = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-WithCompanions",
                "-Check",
                "-SourceRoot",
                str(src_root),
            ],
            env=env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert ps_chk.returncode == 0, ps_chk.stderr
        assert "skipped:git-clone" in ps_chk.stdout
        assert "skipped:personal-override" in ps_chk.stdout

        ps_dep = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-WithCompanions",
                "-SourceRoot",
                str(src_root),
            ],
            env=env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert ps_dep.returncode == 0, ps_dep.stderr
        assert (aws_git / "SKILL.md").read_text(encoding="utf-8") == "LOCAL GIT CLONE"
        assert (rtc / "SKILL.md").read_text(encoding="utf-8") == "PERSONAL RTC"
        assert (skills_dir / "gap-to-topic" / "SKILL.md").read_text(encoding="utf-8") == "LOCAL HAND EDIT"

    # 5. Offline --check (no --source-root) reports installed for receipt-tracked or .flat_shim_origin.json skills
    (skills_dir / "paper-review" / ".ai-research-skills-receipt.json").unlink(missing_ok=True)
    (skills_dir / "paper-review" / ".flat_shim_origin.json").write_text(
        '{"source_repo": "/tmp/aws", "source_skill": "skills/paper-review"}\n',
        encoding="utf-8",
    )
    offline_bash = subprocess.run(
        [
            _BASH,
            _bash_script_arg(ROOT / "scripts/deploy.sh"),
            "--platform",
            "codex",
            "--check",
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert offline_bash.returncode == 0, offline_bash.stderr
    paper_row = next(ln for ln in offline_bash.stdout.splitlines() if "paper-review" in ln)
    assert paper_row.endswith("installed"), paper_row
    if _POWERSHELL is not None:
        offline_ps = subprocess.run(
            [
                _POWERSHELL,
                "-NoLogo",
                "-NoProfile",
                "-File",
                str(ROOT / "scripts/deploy.ps1"),
                "-Platform",
                "codex",
                "-Check",
            ],
            env=env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert offline_ps.returncode == 0, offline_ps.stderr
        ps_row = next(ln for ln in offline_ps.stdout.splitlines() if "paper-review" in ln)
        assert ps_row.endswith("installed"), ps_row
