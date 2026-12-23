<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[![AI Research Skills — 8-Stage Research Workflow](docs/img/readme-hero.en.png)](docs/pipeline.md)

</div>

# AI Research Skills

**18 open `SKILL.md` modules for graduate students, postdocs, and research support staff.** Local UI: [Research Hub preview](https://github.com/WenyuChiou/research-hub/blob/df47cbf03df758ed07a28458164d17dfafbc418b/README.md#workspace-preview).

**Coding & CLI agents**

<img src="docs/img/chips/chip-claude-code.svg" alt="Claude Code" height="28"> <img src="docs/img/chips/chip-codex.svg" alt="Codex" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28"> <img src="docs/img/chips/chip-antigravity.svg" alt="Antigravity" height="28"> <img src="docs/img/chips/chip-cursor.svg" alt="Cursor" height="28"> <img src="docs/img/chips/chip-openclaw.svg" alt="OpenClaw" height="28">

**Personal agents**

<img src="docs/img/chips/chip-claude-duet.svg" alt="Claude Duet" height="28"> <img src="docs/img/chips/chip-muse.svg" alt="Muse" height="28"> <img src="docs/img/chips/chip-grok-bot.svg" alt="Grok Bot" height="28"> <img src="docs/img/chips/chip-dots.svg" alt="dots" height="28">

**Chat & web apps**

<img src="docs/img/chips/chip-claude.svg" alt="Claude" height="28"> <img src="docs/img/chips/chip-chatgpt.svg" alt="ChatGPT" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28">

**Library & notes**

<img src="docs/img/chips/chip-zotero.svg" alt="Zotero" height="28"> <img src="docs/img/chips/chip-obsidian.svg" alt="Obsidian" height="28"> <img src="docs/img/chips/chip-notebooklm.svg" alt="NotebookLM" height="28">

**Workstation, writing & review**

<img src="docs/img/chips/chip-research-hub.svg" alt="Research Hub" height="28"> <img src="docs/img/chips/chip-academic-writing.svg" alt="Academic Writing" height="28"> <img src="docs/img/chips/chip-paper-review.svg" alt="Paper Review" height="28"> · <sub>[Optional Connectors](docs/optional-connectors.md)</sub>

## Quick Start

Paste two public abstracts (A and B) into your AI (zero install):

> Compare only these two abstracts. Give me up to 3 bullets covering what they support, where the findings conflict or remain uncertain, and which section to read next. Cite A or B for each finding. Flag anything that needs the full text.

[Six-paper screening template](docs/example-literature-review-deliverable.md)

<details>
<summary>Try Research Hub offline</summary>

In a [Python 3.10+ venv](docs/setup-guide.md#hub-venv), run `python -m pip install -U research-hub-pipeline` (verify `--demo` and `--root` in `research-hub open --help`):

```bash
research-hub open --demo --root ./research-hub-demo
```

Open the **reading and review outline** project → **Evidence** (`Ctrl+C` to stop).

</details>

<details>
<summary>Optional setup (skills & integrations)</summary>

| Option | Command | Guide |
|---|---|---|
| **Claude Code** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [Install](docs/install.md) |
| **Integrations** | [Python 3.10+ venv](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup` (**Zotero** · **Obsidian** · **NotebookLM**) | [Setup](docs/setup-guide.md) |

Or deploy all 18 skills to every detected host (replace `auto` with `codex` via `--platform codex` or `-Platform codex` if needed):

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

</details>

## Research Workflow

Keep `.research/` and `.paper/` with your project. Review each claim against the original passages yourself.

Try the [three-file example](docs/examples.md#hub-file-check) (**Evidence → Import research files** in the Hub preview build, or the example's CLI checks).

<details>
<summary>View 8-stage roadmap diagram (skills, MCP & connected tools)</summary>

[![AI Research Skills — 8-Stage Roadmap, 18 Core Skills, MCP & Connected Tools](docs/img/pipeline-overview.png)](docs/pipeline.md)

</details>

## Skills by Task

| Stage & Task | Skills | Role & Key Output |
|---|---|---|
| **Find & screen literature** | `research-hub` · `paper-summarize` · `literature-triage-matrix` · `notebooklm-brief-verifier` | Multi-track search ([Stage 1 native route](docs/pipeline.md#1-discover-literature)), 7/5-part reading notes, [matrix](docs/example-literature-review-deliverable.md) & NotebookLM brief audit |
| **Manage Zotero** | `zotero-library-curator` · `zotero-skills` | Read-only duplicate/tag audit plan, then confirmed CRUD & PDF attachment (back up `zotero.sqlite` + `storage/` first) |
| **Vet thesis / paper gaps & Design your study** | `gap-to-topic` · `research-design-helper` | 3-gate gap check ([Topic Dossier (.docx)](docs/example-topic-dossier.docx)) & Socratic study plan ([Design Brief (.md)](docs/example-design-brief.md)) |
| **Verify & lock evidence** | `research-analysis-verifier` · `paper-memory-builder` | Stage 4–6 leakage/stats/figure checks & [`claims.yml`](docs/example-paper-memory-claims.yml) / [`figures.yml`](docs/example-paper-memory-figures.yml) ledger |
| **Draft, polish & rebut** | `academic-writing-skills` · `paper-review` · [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | Outlines, de-AI revision, review-only memos, plus companion slide scripts & publication diagrams/plots |
| **Persist & orchestrate** | `research-context-compressor` · `research-project-orienter` · `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | `.research/` state manifests, 8-stage human gates & bounded Codex / Antigravity CLI delegation |

## Documentation

| Area | Links |
|---|---|
| **Workflow & Examples** | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **Catalog & Setup** | [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **Architecture & Safety** | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **Verification Scope** | 18 catalogued skills across 5 plugins — [Verification Report](docs/verification.md) |
