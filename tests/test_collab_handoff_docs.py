"""Keep both catalog routes aligned on the manual Research Hub handoff."""

from pathlib import Path

import pytest


@pytest.mark.parametrize("document,guide,steps", [
    ("pipeline.md", "workspace-guide.md#prepare-a-portable-task", [
        "leaves the Hub project unchanged", "required methods review",
        "`partial` only in the written summary", "only the finished report `completed`",
        "Import host output", "Import for human review", "pending human review",
    ]),
    ("pipeline.zh-TW.md", "workspace-guide.zh-TW.md#準備可攜式任務", [
        "不會自動更新 Hub 專案", "必要的方法審查",
        "只在文字摘要中使用 `partial`", "只將已完成的差異報告標為 `completed`",
        "匯入主機產出", "匯入並等待人工審閱", "仍在等待人工審閱",
    ]),
])
def test_handoff_distinguishes_a_finished_report_from_acceptance(document, guide, steps):
    text = (Path(__file__).resolve().parents[1] / "docs" / document).read_text(encoding="utf-8")
    section = " ".join(text.split("## Cross-cutting tools", 1)[1].split())
    assert f"(https://github.com/WenyuChiou/research-hub/blob/master/docs/{guide})" in section
    assert "`.coord/multi_ai_plan.md`" in section and "`input_hash`" in section
    for step in steps:
        assert step in section
    assert section.index("`awaiting_agent`") < section.index("`awaiting_human`")
    assert "`research-hub task show TASK_ID --root ./my-study --json`" in section
