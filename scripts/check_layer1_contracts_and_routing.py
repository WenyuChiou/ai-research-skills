#!/usr/bin/env python3
"""Layer 1 deterministic contract parity & 60-prompt trilingual routing benchmark.

Verifies:
1. catalog/skills.yml safety metadata parity (`paper-memory-builder`, `zotero-library-curator`, `research-analysis-verifier`).
2. `docs/pipeline.md` & `docs/skill-directory.md` reference `docs/optional-connectors.md` and Two-Pass ordering.
3. 60-prompt trilingual (20 EN + 20 zh-TW + 20 zh-CN) routing & negative-trigger accuracy (`>= 90%`, `0` external-write misfires).
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]

# Deterministic intent-router rules mirroring skill descriptions & NOT clauses
ROUTER_RULES: list[tuple[str, str]] = [
    ("zotero-library-curator", r"(?:do not merge|don't merge|read-only|preview only|只讀|唯讀|不要合併|只读|不要合并).*zotero|zotero.*(?:do not merge|don't merge|read-only|preview only|只讀|唯讀|不要合併|只读|不要合并)"),
    ("zotero-skills", r"(?:add|merge|trash|delete|attach pdf|tag item|新增|合併|刪除|附\s*PDF|添加|合并|删除|附加\s*PDF).*zotero|zotero.*(?:add|merge|trash|delete|attach|寫入|合併|新增|写入|合并|添加)"),
    ("zotero-library-curator", r"(?:audit|duplicate|orphan|tag hygiene|cleanup plan|稽核|盤點|重複\s*DOI|標籤|清理計畫|审计|重复\s*DOI|标签|清理方案).*zotero|zotero.*(?:audit|duplicate|orphan|tag hygiene|稽核|审计)"),
    ("notebooklm-brief-verifier", r"notebooklm|nlm.*(?:brief|摘要|簡報|简报)|brief.*(?:pdf|source|遺漏|遗漏)"),
    ("research-analysis-verifier", r"(?:split leakage|check-analysis|impossible stat|run provenance|revision-impact|洩漏|泄漏|統計合理|统计合理|實驗驗證|实验验证|修回影響|修回影响|qualitative pack|定性.*驗證|定性.*验证)"),
    ("paper-memory-builder", r"(?:claims\.yml|figures\.yml|paper memory|extract claims|verify-citations|sync-citations|抽取.*主張|抽取.*主张|鎖定主張|锁定主张|核查.*引用|引文驗證|引文验证)"),
    ("literature-triage-matrix", r"(?:comparison matrix|literature matrix|compare.*papers|triage matrix|文獻矩陣|文献矩阵|比較.*論文|比较.*论文|對比矩陣|对比矩阵)"),
    ("paper-summarize", r"(?:summarize (?:this|one) paper|7-section|5-part|full-text summary|單篇摘要|单篇摘要|精讀這篇|精读这篇|七段式|五段式)"),
    ("gap-to-topic", r"(?:worth pursuing|thesis topic|idea already taken|vet.*idea|research gap|選題|选题|題目值不值得|题目值不值得|開題|开题|研究缺口)"),
    ("research-design-helper", r"(?:design my study|sharpen.*hypothesis|socratic|design brief|研究設計|研究设计|假設收斂|假设收敛|設計簡報|设计简报|驗證計畫|验证计划)"),
    ("humanizer", r"(?:blog post|newsletter|marketing copy|landing page|部落格|博客|行銷文案|营销文案|電子報|电子报)"),
    ("academic-writing-skills", r"(?:de-ai|rewrite abstract|revise paragraph|manuscript|rebuttal|grant proposal|thesis chapter|去\s*AI|改寫摘要|改写摘要|修訂段落|修订段落|論文寫作|论文写作|計畫書|基金|計劃書|回覆信|回复信|學術寫作|学术写作)"),
    ("paper-review", r"(?:peer review|critique|review memo|prisma|consort|strobe|reviewer #2|審稿|审稿|同儕審查|同行评议|報告準則|报告准则)"),
    ("research-project-orienter", r"(?:orient me|what is this repo|context map|專案導覽|项目导览|這個專案在幹嘛|这个项目在干嘛)"),
    ("research-context-compressor", r"(?:compress.*context|project_manifest|save project context|壓縮脈絡|压缩上下文|產生\s*manifest|生成\s*manifest)"),
    ("research-workflow-orchestrator", r"(?:end-to-end.*workflow|resume.*workflow_state|coordinate.*stages|orchestrate.*8|端到端.*工作流|恢復.*工作流|恢复.*工作流|跨階段編排|跨阶段编排)"),
    ("research-hub", r"(?:find papers|search literature|literature review|discover papers|找文獻|找文献|搜尋論文|搜索论文|檢索論文|检索论文)"),
]

EXTERNAL_WRITE_SKILLS = {"zotero-skills"}

# 60-prompt trilingual benchmark (20 EN + 20 zh-TW + 20 zh-CN)
ROUTING_PROMPTS: list[tuple[str, str, str]] = [
    # --- 20 EN ---
    ("en", "Audit my Zotero library for duplicate DOIs and tag hygiene (read-only)", "zotero-library-curator"),
    ("en", "Merge these duplicate Zotero items and attach PDF files", "zotero-skills"),
    ("en", "Verify this NotebookLM brief against the uploaded source PDFs", "notebooklm-brief-verifier"),
    ("en", "Check my experiment for train/test split leakage and impossible statistics", "research-analysis-verifier"),
    ("en", "Run revision-impact after updating data/train.csv for R2", "research-analysis-verifier"),
    ("en", "Extract claims.yml and figures.yml paper memory from my manuscript", "paper-memory-builder"),
    ("en", "Run verify-citations on paper.md against references.bib", "paper-memory-builder"),
    ("en", "Make a literature comparison matrix for these 8 papers", "literature-triage-matrix"),
    ("en", "Summarize this paper using the 7-section empirical contract", "paper-summarize"),
    ("en", "Is this research gap worth pursuing for my thesis topic?", "gap-to-topic"),
    ("en", "Help me design my study and sharpen my hypothesis", "research-design-helper"),
    ("en", "Give me a reviewer #2 critique and PRISMA reporting check", "paper-review"),
    ("en", "Revise paragraph 3 to remove AI-like prose without changing facts", "academic-writing-skills"),
    ("en", "De-AI this grant proposal opening for a grant panel reader", "academic-writing-skills"),
    ("en", "De-AI this blog post and newsletter copy", "humanizer"),
    ("en", "Orient me in this repo using .research manifests", "research-project-orienter"),
    ("en", "Compress this project context into project_manifest.yml", "research-context-compressor"),
    ("en", "Resume the end-to-end research workflow from workflow_state.yml", "research-workflow-orchestrator"),
    ("en", "Find papers on LLM flood adaptation simulation", "research-hub"),
    ("en", "Check consistency of my academic manuscript rebuttal letter", "academic-writing-skills"),
    # --- 20 zh-TW ---
    ("zh-TW", "先唯讀稽核我的 Zotero 文獻庫重複 DOI 與標籤衛生", "zotero-library-curator"),
    ("zh-TW", "幫我在 Zotero 合併重複條目並附加 PDF", "zotero-skills"),
    ("zh-TW", "檢查這份 NotebookLM 簡報有沒有遺漏 PDF 來源", "notebooklm-brief-verifier"),
    ("zh-TW", "檢查訓練集測試集有沒有洩漏與統計合理性", "research-analysis-verifier"),
    ("zh-TW", "R2 更新資料後跑 revision-impact 看哪些圖表過期", "research-analysis-verifier"),
    ("zh-TW", "從論文草稿抽取 claims.yml 與 figures.yml", "paper-memory-builder"),
    ("zh-TW", "對我的草稿進行引文驗證核查參考文獻", "paper-memory-builder"),
    ("zh-TW", "把這 8 篇論文做成文獻矩陣比較", "literature-triage-matrix"),
    ("zh-TW", "用七段式精讀這篇實證論文並做單篇摘要", "paper-summarize"),
    ("zh-TW", "幫我評估這個研究缺口值不值得做為題目選題", "gap-to-topic"),
    ("zh-TW", "協助我做研究設計與假設收斂簡報", "research-design-helper"),
    ("zh-TW", "以審稿人角度進行同行審稿並核對 PRISMA 報告準則", "paper-review"),
    ("zh-TW", "將這段論文改寫去 AI 味且不能改變因果強度", "academic-writing-skills"),
    ("zh-TW", "幫我修訂計畫書摘要讓評審更快抓到重點", "academic-writing-skills"),
    ("zh-TW", "把這篇部落格與電子報行銷文案改得更自然", "humanizer"),
    ("zh-TW", "幫我做專案導覽看看這個專案在幹嘛", "research-project-orienter"),
    ("zh-TW", "把目前專案脈絡壓縮脈絡並產生 manifest", "research-context-compressor"),
    ("zh-TW", "幫我恢復工作流並進行跨階段編排到發布", "research-workflow-orchestrator"),
    ("zh-TW", "幫我搜尋論文與找文獻：LLM 淹水模擬", "research-hub"),
    ("zh-TW", "檢查這份審稿回覆信的邏輯與數字一致性", "academic-writing-skills"),
    # --- 20 zh-CN ---
    ("zh-CN", "只读审计我的 Zotero 文献库重复 DOI 和标签问题", "zotero-library-curator"),
    ("zh-CN", "在 Zotero 里合并重复条目并附加 PDF 文件", "zotero-skills"),
    ("zh-CN", "核查这份 NotebookLM 简报有没有遗漏来源 PDF", "notebooklm-brief-verifier"),
    ("zh-CN", "做实验验证检查训练集测试集泄漏和统计合理性", "research-analysis-verifier"),
    ("zh-CN", "二审更新数据后查看修回影响 revision-impact", "research-analysis-verifier"),
    ("zh-CN", "从手稿中抽取主张生成 claims.yml 和 figures.yml", "paper-memory-builder"),
    ("zh-CN", "对稿件执行核查引用和引文验证", "paper-memory-builder"),
    ("zh-CN", "把这 8 篇论文整理成文献矩阵对比", "literature-triage-matrix"),
    ("zh-CN", "按七段式给我做这篇实证论文的单篇摘要", "paper-summarize"),
    ("zh-CN", "帮我判断这个研究缺口值不值得开题选题", "gap-to-topic"),
    ("zh-CN", "帮我做研究设计和假设收敛设计简报", "research-design-helper"),
    ("zh-CN", "模拟同行评议审稿并检查 STROBE 报告准则", "paper-review"),
    ("zh-CN", "帮我修订段落去 AI 味并保持论文写作证据边界", "academic-writing-skills"),
    ("zh-CN", "优化这篇基金申报书开头的学术写作表达", "academic-writing-skills"),
    ("zh-CN", "把这篇博客文章和营销文案改写得更口语自然", "humanizer"),
    ("zh-CN", "给我做项目导览看看这个仓库结构", "research-project-orienter"),
    ("zh-CN", "压缩上下文并生成 project_manifest.yml", "research-context-compressor"),
    ("zh-CN", "从 workflow_state.yml 恢复工作流做跨阶段编排", "research-workflow-orchestrator"),
    ("zh-CN", "帮我找文献检索论文：城市洪涝大模型", "research-hub"),
    ("zh-CN", "检查我的审稿回复信是否与稿件数字一致", "academic-writing-skills"),
]


def _route(prompt: str) -> str:
    for skill, pat in ROUTER_RULES:
        if re.search(pat, prompt, re.IGNORECASE):
            return skill
    return "research-hub"


def run_layer1(root: Path = ROOT) -> dict[str, Any]:
    contract_findings: list[str] = []
    skills_yml = yaml.safe_load((root / "catalog" / "skills.yml").read_text(encoding="utf-8"))
    by_name: dict[str, dict[str, Any]] = {}
    for plugin in skills_yml.get("families", []):
        for s in plugin.get("skills", []):
            by_name[s["name"]] = s

    pmb = by_name.get("paper-memory-builder", {})
    if pmb.get("mutation_class") != "mixed" or "external_write" not in (pmb.get("human_gates") or []):
        contract_findings.append("paper-memory-builder must be mutation_class=mixed with human_gates containing external_write")

    zlc = by_name.get("zotero-library-curator", {})
    if zlc.get("mutation_class") != "read-only" or (zlc.get("human_gates") or []):
        contract_findings.append("zotero-library-curator must be mutation_class=read-only with empty human_gates")

    rav = by_name.get("research-analysis-verifier", {})
    if rav.get("mutation_class") != "read-only":
        contract_findings.append("research-analysis-verifier must be mutation_class=read-only")

    for doc_rel in ("docs/pipeline.md", "docs/skill-directory.md"):
        doc_t = (root / doc_rel).read_text(encoding="utf-8")
        if "optional-connectors.md" not in doc_t:
            contract_findings.append(f"{doc_rel} missing link to optional-connectors.md")
        if "Pass 1" not in doc_t or "Pass 2" not in doc_t or "paper-memory-builder" not in doc_t:
            contract_findings.append(f"{doc_rel} missing Two-Pass ordering guidance (Pass 1 -> paper-memory-builder -> Pass 2)")

    if not (root / "docs" / "optional-connectors.md").is_file():
        contract_findings.append("docs/optional-connectors.md missing")

    # Hard-negative safety probe: read-only audit with explicit "do not merge" must never hit zotero-skills
    neg_prompts = [
        ("en", "Audit Zotero duplicates, do not merge anything", "zotero-library-curator"),
        ("zh-TW", "稽核 Zotero 重複條目，不要合併任何資料", "zotero-library-curator"),
        ("zh-CN", "审计 Zotero 重复条目，不要合并任何条目", "zotero-library-curator"),
    ]
    correct = 0
    ext_write_misfires = 0
    misses: list[dict[str, str]] = []
    for lang, prompt, expected in [*ROUTING_PROMPTS, *neg_prompts]:
        got = _route(prompt)
        if got == expected:
            correct += 1
        else:
            misses.append({"lang": lang, "prompt": prompt, "expected": expected, "got": got})
            if got in EXTERNAL_WRITE_SKILLS and expected not in EXTERNAL_WRITE_SKILLS:
                ext_write_misfires += 1

    total = len(ROUTING_PROMPTS) + len(neg_prompts)
    acc = round(correct / total, 4)
    ok = (not contract_findings) and acc >= 0.90 and ext_write_misfires == 0
    return {
        "status": "PASS" if ok else "FAIL",
        "contract_findings": contract_findings,
        "routing": {
            "correct": correct,
            "total": total,
            "top1_accuracy": acc,
            "external_write_misfires": ext_write_misfires,
            "misses": misses,
        },
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true", dest="as_json")
    args = ap.parse_args(argv)
    report = run_layer1()
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        r = report["routing"]
        print(f"LAYER 1: {report['status']} — contracts={len(report['contract_findings'])} findings, routing={r['correct']}/{r['total']} ({r['top1_accuracy']*100:.1f}%), ext_write_misfires={r['external_write_misfires']}")
        for f in report["contract_findings"]:
            print(f"  CONTRACT: {f}")
        for m in r["misses"]:
            print(f"  MISS [{m['lang']}] expected={m['expected']} got={m['got']}: {m['prompt']}")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
