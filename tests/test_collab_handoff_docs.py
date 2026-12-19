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


@pytest.mark.parametrize("document,checkpoint,metadata", [
    ("pipeline.md", "Before sharing", "screening and curation notes"),
    ("pipeline.zh-TW.md", "分享前", "篩選與整理筆記"),
])
def test_selected_source_handoff_checks_packet_scope_before_sharing(document, checkpoint, metadata):
    text = (Path(__file__).resolve().parents[1] / "docs" / document).read_text(encoding="utf-8")
    section = text.split("`.coord/multi_ai_plan.md`", 1)[1]
    commands = [line for line in section.splitlines() if line.startswith("research-hub task create ")]
    assert len(commands) == 1
    assert "--operation synthesize --mode handoff --selected-source-ids ID_A,ID_B" in commands[0]
    assert "--operation outline" not in section
    handoff = "research-hub task handoff TASK_ID --root ./my-study --json"
    assert section.index(commands[0]) < section.index(handoff) < section.index(checkpoint)
    check = section.split(checkpoint, 1)[1].split("\n\n", 1)[0]
    for field in ("packet.json", "`selected_source_ids`", "`artifacts`", "`records`", metadata):
        assert field in check
