<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8-Stage Research Workflow](docs/img/readme-hero.en.png)](docs/pipeline.md)

# AI Research Skills

**Turn your AI assistant into an evidence-bound research partner — 17 open `SKILL.md` modules from literature discovery to peer-review prep.**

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

[4-Phase Roadmap](docs/pipeline.md) · [All 17 Skills](docs/skill-directory.md) · [Install Guide](docs/install.md) · [Examples](docs/examples.md)

</div>

---

## 1. One-Click Install

**Track A** deploys all 17 open [`SKILL.md`](docs/install.md#using-these-skills-outside-claude-code) skills in 30 seconds; **Track B** adds the local visual desk and Zotero/Obsidian/NotebookLM connectors.

### Track A — 1-Click All 17 Skills (Any Supported AI Platform)

```bash
# macOS / Linux / Git Bash: checks Git, Python, & AI hosts, then deploys all 17 skills
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
bash ai-research-skills/scripts/deploy.sh --platform auto
```

```powershell
# Windows PowerShell: checks environment readiness & deploys all 17 skills cleanly
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
powershell -ExecutionPolicy Bypass -File .\ai-research-skills\scripts\deploy.ps1 -Platform auto
```

Or install via **Claude Code** plugin marketplace:

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
```

### Track B — Visual Workstation & Sync

```bash
pip install -U research-hub-pipeline
research-hub setup        # host + Zotero / Obsidian / NotebookLM
research-hub doctor       # check Python & connectors
research-hub open --demo  # local Reading Desk & Matrix
```

<details>
<summary>Environment & MCP Checklist</summary>

| Component | Status | Role | Setup / Check |
|---|---|---|---|
| **AI Platform** (`Claude Code`, `Codex`, `Gemini`, `Antigravity`, `Cursor`) | Required | Runs the 17 open `SKILL.md` skills | Auto-detected by `deploy.sh` / `deploy.ps1` |
| **Git · Python 3.10+** | Git / Optional | Clones skills / runs `research-hub` CLI | `git --version` · `research-hub doctor` |
| **Zotero 7 · Obsidian · NotebookLM** | Optional | Library, vault & brief sync (**export RDF backup first**) | [setup-guide.md](docs/setup-guide.md) |
| **MCP (`research-hub-mcp` · `WebMCP`)** | Optional | Workspace MCP binding via `install --mcp --platform <host>` | [install.md](docs/install.md) |

</details>

**First prompt:** *"Compare these 5 agent-based flood papers by method, data, claims, and limits — keep contradictions and list open gaps."*

---

## 2. Research Roadmap

Each phase leaves plain-text YAML/Markdown handoffs across any session or model:

[![AI Research Skills — 8-Stage Roadmap, 17 Core Skills, MCP & Connected Tools](docs/img/pipeline-overview.png)](docs/pipeline.md)

| Starting point | Phase & Skills | Sample artifact |
|---|---|---|
| **Find & screen papers** | **Phase 1 (1–2):** `research-hub` · `paper-summarize` · `literature-triage-matrix` · `gap-to-topic` | [Review (.docx)](docs/example-literature-review-deliverable.docx) · [Matrix (.md)](docs/example-literature-review-deliverable.md) · [Dossier (.docx)](docs/example-topic-dossier.docx) |
| **Frame RQ & context** | **Phase 2 (3a–3b):** `research-design-helper` · `research-context-compressor` · `research-project-orienter` | [Design Brief (.md)](docs/example-design-brief.md) · `.research/project_manifest.yml` |
| **Build, run & visualize** | **Phase 3 (4–6):** `research-design-helper` · `codex-delegate` · `antigravity-delegate` | Experiment matrix & diagnostics |
| **Draft, verify & review** | **Phase 4 (7–8):** `paper-memory-builder` · `academic-writing-skills` · `paper-review` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |

---

## 3. All 17 Skills & Tools

### Core Research & Writing (11 Skills)

| Task | Skill | One-line focus | Sample |
|---|---|---|---|
| **Find & screen literature** | `research-hub` | Multi-track search ([Stage 1 native route](docs/pipeline.md#1-discover-literature)), bedrock vs frontier | [Review (.docx)](docs/example-literature-review-deliverable.docx) |
| **Summarize papers** | `paper-summarize` | Structured reading (empirical 7-part / theory 5-part) | Structured notes |
| **Compare 5–30 papers** | `literature-triage-matrix` | Compact `Method × Data × Claim × Limit` matrix | [Matrix (.md)](docs/example-literature-review-deliverable.md) |
| **Fact-check AI briefs** | `notebooklm-brief-verifier` | Check NotebookLM briefs against source PDFs | Audit report |
| **Audit Zotero (read-only)** | `zotero-library-curator` | Flag duplicate DOIs, missing tags & bloated folders | Dry-run plan |
| **Manage Zotero (CRUD)** | `zotero-skills` | Search, batch tag, merge duplicates & attach PDFs | Updated library |
| **Vet thesis / paper gaps** | `gap-to-topic` | 3-gate check: open gap, contribution & feasibility | [Dossier (.docx)](docs/example-topic-dossier.docx) · [`.gaps.yml`](docs/example-topic-dossier.gaps.yml) |
| **Design your study** | `research-design-helper` | Socratic walkthrough: RQ → mechanism → validation | [Design Brief (.md)](docs/example-design-brief.md) |
| **Lock claims & figures** | `paper-memory-builder` | Ground claims & numbers; unverified stays `status: gap` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |
| **Draft, polish & rebut** | `academic-writing-skills` | Outlines, flow/term audit, de-AI editing & rebuttal | Manuscript & rebuttal |
| **Simulate peer review** | `paper-review` | Domain critique (SEM, AI/LLM, water/CNHS, flood) | Review memo |

### Memory, Workflow & Delegation (6 Skills)

| Need | Skill | Role |
|---|---|---|
| **Persist project state** | `research-context-compressor` | Write `.research/` manifests to avoid rescanning repos |
| **Orient a new session** | `research-project-orienter` | Summarize `.research/` manifests in one fast brief |
| **Checkpoint 8 stages** | `research-workflow-orchestrator` | Automate read steps; pause at human approval gates |
| **Split tasks across AI** | `research-hub-multi-ai` | Route complex reasoning to primary, scoped work to CLI |
| **Heavy code & tests** | `codex-delegate` | Delegate boilerplate, batch refactors & tests to Codex CLI |
| **Scoped mechanical edits** | `antigravity-delegate` | Delegate tightly bounded edits to Antigravity CLI |

### Companion Visual, Talk & Workstation Tools

| Need | Tool | One-line focus & setup |
|---|---|---|
| **Slides & speaking notes** | [**`research-talk-coach`**](https://github.com/WenyuChiou/research-talk-coach) | Slide structure, full speaker script & Q&A prep (standalone repo) |
| **Technical diagrams** | [**`technical-visual-explainer`**](https://github.com/WenyuChiou/technical-visual-explainer) | Causal & system diagrams from overview to detail (standalone repo) |
| **Local literature UI** | [**`research-hub` Workstation**](https://github.com/WenyuChiou/research-hub) | Local reading desk & matrix (`pip install -U research-hub-pipeline`) |

---

## 4. Safety & Documentation

- **Human gates stay yours:** Zotero writes, gap acceptance, claim verification, and submission release wait for your approval (**export a Zotero RDF backup** before `zotero-skills` writes).

<details>
<summary>Verification scope & automated check boundaries</summary>

17 catalogued skills across 5 installable plugins (`research-hub` 12 + `academic-writing-skills` 2 + `zotero-skills` + `codex-delegate` + `antigravity-delegate`), tested primarily on water-resources and ABM workflows in English and Chinese. Static schema and contract checks verify layout and manifests and do not establish live host behavior; Report-only monthly health/drift checks inspect upstream manifests and never renew a human verification date — unresolved findings need human review ([Verification Report](docs/verification.md)).

</details>

| Guide | Links |
|---|---|
| Stages, samples & checklist | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| All 17 skills & setup | [Skill Directory](docs/skill-directory.md) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| Architecture & verification | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Verification Report](docs/verification.md) |

MIT License · Built for **graduate students**, PhDs, postdocs, and **research support staff**.
