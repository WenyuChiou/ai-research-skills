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
