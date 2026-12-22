<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8-Stage Research Workflow](docs/img/readme-hero.en.png)](docs/pipeline.md)

# AI Research Skills

**A catalog of 18 open `SKILL.md` modules for graduate students, postdocs, and research support staff.**

The diagrams here map the research workflow. [Research Hub screenshots (preview build)](https://github.com/WenyuChiou/research-hub/blob/d07b9a4f97cac0e708be366bcc1711df716443bb/README.md#workspace-preview) show the separate local workspace.

[![Claude Code](docs/img/logos/claude-code.svg)](docs/install.md)
[![OpenAI Codex](docs/img/logos/codex.svg)](docs/install.md)
[![Google Gemini](docs/img/logos/gemini.svg)](docs/install.md)
[![Antigravity](docs/img/logos/antigravity.svg)](docs/install.md)
[![Cursor](docs/img/logos/cursor.svg)](docs/install.md)
<br/>
[![Zotero](docs/img/logos/zotero.svg)](docs/setup-guide.md)
[![Obsidian](docs/img/logos/obsidian.svg)](docs/setup-guide.md)
[![NotebookLM](docs/img/logos/notebooklm.svg)](docs/setup-guide.md)
[![License: MIT](docs/img/logos/mit-license.svg)](LICENSE)

</div>

## Quick Start

Paste two public abstracts labeled A and B into your AI assistant. You can try this without installing anything.

> Compare only these two abstracts. Give me up to 3 bullets covering what they support, where the findings conflict or remain uncertain, and which section to read next. Cite A or B for each finding. Flag anything that needs the full text.

[See a screening template with six fictional papers](docs/example-literature-review-deliverable.md)

<details>
<summary>Try Research Hub with two offline examples</summary>

In an [active Python 3.10+ virtual environment](docs/setup-guide.md#hub-venv), run `python -m pip install -U research-hub-pipeline`. Check that `research-hub open --help` lists `--demo` and `--root`. Choose a new folder for the samples.

```bash
research-hub open --demo --root ./research-hub-demo
```

In the browser, choose the project ending in **reading and review outline**. Under **Evidence**, find the unverified claim linked to two sources. No connectors are needed. Press `Ctrl+C` in the terminal to stop the server.

</details>

<details>
<summary>Optional setup for reusable skills and integrations</summary>

Choose one installation method. The scripts below install 18 skills on **every detected host**. If detection fails or you only want Codex, replace `auto` with `codex` (`--platform codex` or `-Platform codex`).

```bash
# macOS / Linux / Git Bash
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
bash ai-research-skills/scripts/deploy.sh --platform auto
```

```powershell
# Windows PowerShell
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
powershell -ExecutionPolicy Bypass -File .\ai-research-skills\scripts\deploy.ps1 -Platform auto
```

| Option | Command | Reference |
|---|---|---|
| **Claude Code Marketplace** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [Install Guide](docs/install.md) |
| **Optional integrations** | [Python 3.10+ virtual environment](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup` for **Zotero** · **Obsidian** · **NotebookLM** | [Setup Guide](docs/setup-guide.md) |

</details>

## Research Workflow

Keep `.research/` and `.paper/` with your project. Review each claim against the original passages yourself.

Try the [three-file example](docs/examples.md#hub-file-check). The Hub preview build offers **Evidence → Import research files** in a fresh project. If your installed build lacks that option, run the example’s CLI checks. Both routes check files and links.

[![AI Research Skills — 8-Stage Roadmap, 18 Core Skills, MCP & Connected Tools](docs/img/pipeline-overview.png)](docs/pipeline.md)

## Skills by Task

| Task | Skills | Output & Role |
|---|---|---|
| **Find & screen literature** | `research-hub` · `paper-summarize` · `literature-triage-matrix` | Multi-track search ([Stage 1 native route](docs/pipeline.md#1-discover-literature)), 7/5-part reading notes & [comparison matrix](docs/example-literature-review-deliverable.md) |
| **Fact-check AI briefs** | `notebooklm-brief-verifier` | Audit NotebookLM briefs against source PDFs for dropped sources or unsupported claims |
| **Audit & manage Zotero** | `zotero-library-curator` · `zotero-skills` | Read-only duplicate/tag audit plan, then confirmed CRUD & PDF attachment (back up `zotero.sqlite` + `storage/` first) |
| **Vet thesis / paper gaps** | `gap-to-topic` | 3-gate go/no-go check (open gap, contribution, feasibility) → [Topic Dossier (.docx)](docs/example-topic-dossier.docx) |
| **Design your study** | `research-design-helper` | Socratic walkthrough (RQ → mechanism → validation → risks) → [Design Brief (.md)](docs/example-design-brief.md) |
| **Verify data, stats & figures** | `research-analysis-verifier` | Deterministic Stage 4–6 gatekeeper for split leakage, stats bounds, run provenance & figure numbers before writing |
| **Lock claims & figures** | `paper-memory-builder` | Record evidence in [`claims.yml`](docs/example-paper-memory-claims.yml) and [`figures.yml`](docs/example-paper-memory-figures.yml). In the example, C1 is a title-based draft and C2–C5 are evidence gaps. |
| **Draft, polish & rebut** | `academic-writing-skills` · `paper-review` | Extended outlines, terminology/de-AI editing, reviewer rebuttals & domain peer-review memos |
| **Persist & resume context** | `research-context-compressor` · `research-project-orienter` | Write `.research/` state manifests and orient new sessions without rescanning repos |
| **Orchestrate & delegate** | `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | Checkpoint 8 stages at human gates and route bounded code/edits to Codex or Antigravity CLI |
| **Slides, diagrams & paper figures** *(companion)* | [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | Turn manuscripts into slide decks + scripts, 4-step hybrid diagrams (`SVG`/`PDF`/`.drawio`), and domain-routed quantitative plots & tables |

## Documentation

| Area | Summary & Links |
|---|---|
| **Workflow & Examples** | 8-stage handoffs, worked deliverables & checklist — [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **Catalog & Setup** | Per-skill catalog, tool routing, CLI flags & Zotero/Obsidian/NotebookLM setup — [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **Architecture & Safety** | Human gates pause before Zotero writes, claim lock & submission — [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **Verification Scope** | 18 catalogued skills across 5 plugins; static schema checks do not establish live host behavior, Report-only monthly health/drift checks never renew a human verification date, and unresolved findings need human review — [Verification Report](docs/verification.md) |
