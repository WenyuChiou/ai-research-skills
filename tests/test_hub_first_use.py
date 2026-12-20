"""Offline checks of the public Hub demo route. Do not run commands from docs."""
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
DEMO = "research-hub open --demo --root ./research-hub-demo"
READMES = ("README.md", "README.zh-TW.md", "README.zh-CN.md", "README.ja.md", "README.ko.md")
GUIDES = ("docs/install.md", "docs/install.zh-TW.md", "docs/setup-guide.md", "docs/setup-guide.zh-TW.md")


@pytest.mark.parametrize("path", READMES + GUIDES)
def test_first_use_offers_a_separate_local_demo_before_connectors(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    if path in READMES:
        first_prompt, text = text.split("<details>", 1)
        assert "research-hub open" not in first_prompt
        text, options = text.split("</details>", 1)
        plugin = next(line for line in options.splitlines() if "claude plugin install research-workspace@" in line)
        assert "13/18" in plugin and "research-hub setup" in options
        assert "git clone" not in text
    elif "setup-guide" in path:
        text = text.split("## Phase A", 1)[0]

    # Only the local demo belongs in the runnable block. Installing packages,
    # connector setup, model calls and enabling approvals are separate choices.
    blocks = re.findall(r"^```bash\n(.*?)^```$", text, re.M | re.S)
    assert [b.strip() for b in blocks if "research-hub open --demo" in b] == [DEMO]
    before, after = text.split(DEMO, 1)
    assert "research-hub open --help" in before
    assert "--demo" in before and "--root" in before
    assert "research-hub setup" not in before
    assert "pip install -U research-hub-pipeline" in before
    assert "reading and review outline" in after and "Ctrl+C" in after
    if path in GUIDES:
        assert "research-hub setup" in after
        assert "research-hub open --root ./research-hub-demo" in after


@pytest.mark.parametrize("path", READMES)
def test_catalog_distinguishes_hub_preview_and_reproducible_file_check(path):
    """The demo screenshot and the catalog handoff have separate entry points."""
    text = (ROOT / path).read_text(encoding="utf-8")
    tw = path == "README.zh-TW.md"
    suffix = ".zh-TW" if tw else ""
    preview = re.escape(f"/README{suffix}.md#workspace-preview")
    assert re.search(
        rf"\]\(https://github\.com/WenyuChiou/research-hub/blob/[0-9a-f]{{40}}{preview}\)",
        text.split("<details>", 1)[0],
    )

    guide = f"docs/examples{suffix}.md"
    assert f"]({guide}#hub-file-check)" in text
    page = (ROOT / guide).read_text(encoding="utf-8")
    _, anchor, section = page.partition('<a id="hub-file-check"></a>')
    assert anchor
    section = section.split("\n## ", 1)[0]
    assert ("匯入研究檔案" if tw else "Import research files") in section
    assert "research-hub-check-claims --strict" in section
    assert "research-hub-check-figures --strict" in section


@pytest.mark.parametrize("path", READMES + GUIDES)
def test_demo_links_to_localized_venv_before_install(path):
    suffix = ".zh-TW" if ".zh-TW." in path else ""
    guide = f"docs/setup-guide{suffix}.md"
    target = Path(guide).relative_to(Path(path).parent).as_posix() if path != guide else ""
    link = f"]({target}#hub-venv)"
    text = (ROOT / path).read_text(encoding="utf-8")
    before_demo = text.split(DEMO, 1)[0]
    assert before_demo.index(link) < before_demo.index("python -m pip install -U research-hub-pipeline")
    if path in READMES:
        # The integrations path must work even when the demo is skipped.
        row = next(row for row in text.splitlines() if row.startswith("|") and "`research-hub setup`" in row)
        install = "python -m pip install -U research-hub-pipeline"
        assert row.index(link) < row.index(install) < row.index("research-hub setup")


@pytest.mark.parametrize("suffix", ("", ".zh-TW"))
def test_venv_help_has_separate_platform_steps_and_avoids_system_pip(suffix):
    page = (ROOT / f"docs/setup-guide{suffix}.md").read_text(encoding="utf-8")
    help_text = page.split('<a id="hub-venv"></a>')[1].split("### F6.")[0]
    assert "externally-managed-environment" in help_text
    assert "pip install --user" not in help_text
    bash = re.search(r"```bash\n(.*?)\n```", help_text, re.S).group(1)
    powershell = re.search(r"```powershell\n(.*?)\n```", help_text, re.S).group(1)
    assert "python3 -m venv" in bash and "bin/activate" in bash
    assert "py -3 -m venv" in powershell and "Activate.ps1" in powershell
    assert len(bash.splitlines()) == len(powershell.splitlines()) == 2
    assert "Activate.ps1" not in bash and "bin/activate" not in powershell


@pytest.mark.parametrize("suffix", ("", ".zh-TW"))
def test_manual_install_retains_sibling_dependencies(suffix):
    page = (ROOT / f"docs/install{suffix}.md").read_text(encoding="utf-8")
    manual = page.split("skills/<skill-name>/", 1)[1].split("### 2.", 1)[0]
    assert "gap-to-topic" in manual and "skills/research-hub/" in manual
    for name in ("research-protocol.md", "source-claim-audit.md"):
        assert f"../research-hub/references/{name}" in manual


@pytest.mark.parametrize("suffix", ("", ".zh-TW"))
def test_example_checks_cli_support_before_using_strict_flags(suffix):
    page = (ROOT / f"docs/examples{suffix}.md").read_text(encoding="utf-8")
    section = page.split('<a id="hub-file-check"></a>')[1].split("\n## ", 1)[0]
    intro = section.split("```sh")[0]
    assert f"](setup-guide{suffix}.md#hub-venv)" in intro
    assert "python -m pip install -U research-hub-pipeline" in intro
    assert all(f"`--{flag}`" in intro for flag in ("strict", "figures-file", "claims-file"))
    for command in ("research-hub-check-claims", "research-hub-check-figures"):
        assert f"{command} --help" in intro
