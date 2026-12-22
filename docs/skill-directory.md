# Skill Directory

This page is the practical index. For discovery, start with the capabilities
already available in your host; use the tool-combination installs only when
you need their integrations.

**Native Codex / Claude Code discovery:** follow the existing
[Stage 1 evidence handoff](pipeline.md#1-discover-literature) and canonical
`research-hub` skill. No Zotero, Obsidian or NotebookLM account is required for
that pass. Availability, actual source reading and retained execution evidence
are separate from installing a plugin or running Hub automation.

For a checklist organized around Zotero, Obsidian, NotebookLM, manuscript work,
and AI assistants, see
[researcher-workflow-checklist.md](researcher-workflow-checklist.md).
For which skills need `research-hub-pipeline` versus only Markdown
instructions, see [runtime-contract.md](runtime-contract.md).

## Choose By Tool Combination

| You use | Start with | Install |
|---|---|---|
| Zotero + Obsidian | `research-hub` | `pip install research-hub-pipeline` then `research-hub setup --persona researcher` |
| Obsidian + NotebookLM | `research-hub` | `pip install "research-hub-pipeline[playwright]"` then `research-hub setup --persona analyst` |
| Zotero + NotebookLM | `research-hub` | `pip install "research-hub-pipeline[playwright]"` then `research-hub setup --persona researcher` |
| Humanities / qualitative work (Zotero, no code) | `research-hub` | `pip install research-hub-pipeline` then `research-hub setup --persona humanities` |
| Manuscript drafts | `academic-writing-skills` | `claude plugin install academic-writing-skills@ai-research-skills` |
| Large Zotero library cleanup | `zotero-skills` | `claude plugin install zotero-skills@ai-research-skills` |
| Coding-heavy AI handoff | `codex-delegate` | `claude plugin install codex-delegate@ai-research-skills` |
| Bounded mechanical AI handoff | `antigravity-delegate` | `claude plugin install antigravity-delegate@ai-research-skills` |

## Complete Skill Inventory

### research-hub

Repo: [research-hub](https://github.com/WenyuChiou/research-hub)

Install:

```bash
pip install research-hub-pipeline
research-hub setup --persona researcher   # or: analyst | humanities | internal
```

`setup` is interactive — it picks Claude Code automatically, prompts for
Zotero default collection (skipped on `analyst`), and offers NotebookLM
login.

Optional NotebookLM automation (also handled by `setup` if you say yes):

```bash
pip install "research-hub-pipeline[playwright]"
research-hub notebooklm login --auto-detect
```

| Skill | Use when | Direct skill link |
|---|---|---|
| `research-hub` | You want native-capability-aware literature discovery and version-bound source reading, or optional configured ingest, Zotero/Obsidian/NotebookLM, dashboards and vault maintenance. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-hub/SKILL.md) |
| `research-hub-multi-ai` | You want the primary model, Codex, and Antigravity to split bounded mechanical research-hub work cleanly (cross-cutting routing). | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-hub-multi-ai/SKILL.md) |
| `research-design-helper` | You want to sharpen a research question through 5 Socratic segments (RQ → mechanism → identifiability → validation → risks) and produce `.research/design_brief.md`. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-design-helper/SKILL.md) |
| `research-context-compressor` | You want to create `.research/` manifests so future AI sessions do not rescan the whole repo. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-context-compressor/SKILL.md) |
| `research-project-orienter` | The project already has `.research/` manifests and you want a fast orientation memo. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-project-orienter/SKILL.md) |
| `literature-triage-matrix` | You want a compact comparison table across a Zotero collection, Obsidian cluster, or manual paper list. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/literature-triage-matrix/SKILL.md) |
| `paper-memory-builder` | You want `.paper/claims.yml` and `.paper/figures.yml` before manuscript writing or revision. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/paper-memory-builder/SKILL.md) |
| `paper-summarize` | Produce host-native study-type routed full-text paper summaries (7-section empirical contract vs 5-part theoretical/conceptual/formal/historical contract, with deterministic 7-slot Hub SQLite mapping when requested) without requiring Hub or a separate LLM CLI, or fill TODO Key Findings / Methodology / Relevance after ingest from abstracts only (abstract-only CLI mode is not full-text reading or verification; enabled Obsidian/Zotero writes are not a distributed transaction: unconfirmed remote writes remain unknown; local compensation is guarded and best-effort, with no automatic retry of unknown outcomes). | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/paper-summarize/SKILL.md) |
| `notebooklm-brief-verifier` | You downloaded a NotebookLM brief and want to verify source coverage, unsupported claims, or contradictions. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/notebooklm-brief-verifier/SKILL.md) |
| `zotero-library-curator` | You want to audit a Zotero library — find duplicate DOIs, orphan items, propose tag/collection cleanup. Read-only; defers writes to `zotero-skills`. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/zotero-library-curator/SKILL.md) |
| `gap-to-topic` | You're choosing a thesis or proposal topic and need a go/no-go call — produces a decision dossier that runs a candidate through a 3-gate test: is the gap open, is it a contribution, is it feasible. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/gap-to-topic/SKILL.md) |
| `research-workflow-orchestrator` | You need a resumable controller for orient, scope, discover, synthesize, design, execute, write, and release, with automatic read-only/reversible steps and pauses at human gates. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-workflow-orchestrator/SKILL.md) |
| `research-analysis-verifier` | You want deterministic Stage 4–6 empirical checks for split leakage, impossible statistics, run provenance, and figure-to-result consistency before manuscript drafting. | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-analysis-verifier/SKILL.md) |

### academic-writing-skills

Repo: [academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills)

Install:

```bash
claude plugin install academic-writing-skills@ai-research-skills
```

| Skill | Use when | Direct skill link |
|---|---|---|
| `academic-writing-skills` | You need an extended outline, paragraph or section drafting, terminology and flow checks, revision, evidence alignment, cross-artifact checks, or release readiness. | [SKILL.md](https://github.com/WenyuChiou/academic-writing-skills/blob/main/skills/academic-writing-skills/SKILL.md) |
| `paper-review` | You need a review-only scientific critique with progressively selected equation/display provenance, psychometrics/SEM, AI/LLM, water/CNHS, flood/hydrodynamic, round, or explicitly requested reviewer modules. | [SKILL.md](https://github.com/WenyuChiou/academic-writing-skills/blob/main/skills/paper-review/SKILL.md) |

### zotero-skills

Repo: [zotero-skills](https://github.com/WenyuChiou/zotero-skills)

Install:

```bash
claude plugin install zotero-skills@ai-research-skills
```

| Skill | Use when | Direct skill link |
|---|---|---|
| `zotero-skills` | You need full Zotero CRUD: search, add, update, delete, collections, tags, notes, or PDF attachments. | [SKILL.md](https://github.com/WenyuChiou/zotero-skills/blob/master/skills/zotero-skills/SKILL.md) |

### AI delegation skills

Repos: [codex-delegate](https://github.com/WenyuChiou/codex-delegate),
[antigravity-delegate](https://github.com/WenyuChiou/antigravity-delegate)

Install:

```bash
claude plugin install codex-delegate@ai-research-skills
claude plugin install antigravity-delegate@ai-research-skills
```

| Skill | Use when | Direct skill link |
|---|---|---|
| `codex-delegate` | Coding work is repetitive, implementation-heavy, or spans many files, and Claude should supervise while Codex executes. | [SKILL.md](https://github.com/WenyuChiou/codex-delegate/blob/master/skills/codex-delegate/SKILL.md) |
| `antigravity-delegate` | Work is bounded, mechanical, and non-honesty-critical, and Claude should supervise while Antigravity executes. | [SKILL.md](https://github.com/WenyuChiou/antigravity-delegate/blob/master/skills/antigravity-delegate/SKILL.md) |

### Companion skills (optional)

Repos: [research-talk-coach](https://github.com/WenyuChiou/research-talk-coach) (`v1.0.0`),
[technical-visual-explainer](https://github.com/WenyuChiou/technical-visual-explainer) (`v1.2.0`)

Install with `--with-companions` (`-WithCompanions` on Windows) via `scripts/deploy.sh` / `scripts/deploy.ps1` (see [install.md](install.md)):

| Skill | Use when | Direct skill link |
|---|---|---|
| `research-talk-coach` | You need to turn a research paper into audience-ready slides, full speaking scripts, and rehearsal/Q&A coaching. | [SKILL.md](https://github.com/WenyuChiou/research-talk-coach/blob/main/skills/research-talk-coach/SKILL.md) |
| `technical-visual-explainer` | You need 4-step hybrid concept/architecture diagrams (`SVG`/`.drawio`), progressive talk sequences, domain-routed paper plots/tables, or read-only `.paper/figures.yml` batch visual & CVD preflight (`audit_figures_manifest.py`). | [SKILL.md](https://github.com/WenyuChiou/technical-visual-explainer/blob/main/skills/technical-visual-explainer/SKILL.md) |

## Which Tool for Which Task?

Each task has one primary owner so handoffs do not overlap. External optional tools outside the default 18-skill `deploy.ps1` bundle are marked *(external optional)*.

### 1. Find literature & verify citations

| Tool | Use when | Don't use it to |
|---|---|---|
| `research-hub` skill | Combine host-native search with optional Hub / Zotero / Obsidian saving | Clean up an existing large Zotero library |
| `research-hub context verify-citations` / `sync-citations` *(owned with `paper-memory-builder`)* | Check manuscript citations against your library (start with MCP `view="summary"`); **external writes require explicit `--apply` (MCP `apply=True`) and `--approve-candidates`** | Broadly discover a new topic |
| `notebooklm-brief-verifier` | Check a downloaded NotebookLM brief for missed sources or unsupported claims | Audit manuscript in-text citations |
| `zotero-library-curator` → `zotero-skills` | Run a read-only audit first (duplicate DOIs / tag hygiene), back up `zotero.sqlite` + `storage/`, then perform bulk edits | Discover new literature |

### 2. Read papers & build matrices

| Tool | Use when | Don't use it to |
|---|---|---|
| `paper-summarize` | Deep-read one paper → 7-section empirical or 5-part theoretical source-bound summary | Compare multiple papers side by side |
| `literature-triage-matrix` | Compare a known set of papers → `.research/literature_matrix.md` | Decide whether a topic is worth pursuing |
| `gap-to-topic` | Vet candidate thesis/proposal topics → 3-gate go/no-go dossier (`.md`/`.docx`) | Write a single-paper summary |

*Note: paragraph-bound Claim Review lives in Hub `Evidence → Claim Review` (`v1.14.0+`); reading/quoting needs no approval flag, while **saving human decisions** requires `--human-approvals`.*

### 3. Verify data & lock evidence

| Tool | Use when | Don't use it to |
|---|---|---|
| `research-analysis-verifier` (`check-analysis` / `revision-impact`) | Two-Pass Stage 4–6 empirical gate (Pass 1 before `paper-memory-builder`; Pass 2 full snapshot) + Qualitative pack & R1→R2 `revision-impact` cascade | Edit manuscript prose |
| `paper-memory-builder` | Lock `.paper/claims.yml` and `.paper/figures.yml`, tag PDF `extraction_quality`, and own manuscript citation verification/sync handoff | Verify raw data or experiment code |

*Optional connectors (zero lock-in):* see [optional-connectors.md](optional-connectors.md) for capability-probed bridges to `undermind`, `paper_processing` + `dataset_curator`, `citations_viewer_mcp` read-only PDF highlight projection, `gdrive`, `Deep Review`, and `gdocs`.

*Cross-OS SHA-256 note: add `* text=auto eol=lf` in `.gitattributes` for shared empirical projects so Windows/macOS/Linux compute identical input hashes across `.research/analysis_audit.json` and `.paper/figures.yml`.*

### 4. Figures & tables (4-way split)

| Tool | Use when | Typical output | Don't use it to |
|---|---|---|---|
| **Hub Smart Visual Studio** | Explore literature flows, Sankey, screening funnels, and stage overviews locally | Interactive workspace view | Final journal export |
| **`academic-writing-skills` Matplotlib `(a)/(b)`** | Draft inline panels alongside text so figures stay synced with captions/prose | Draft PNG/PDF + caption checks | Complex architecture or camera-ready plots |
| **`technical-visual-explainer` (TVE) Mode 1 / 2 / 3** | **Mode 1**: progressive talk/README sequences; **Mode 2**: system/mechanism flowcharts (`flowchart_kit.py` → SVG + `.drawio`); **Mode 3**: publication plots and tables (`paper_figure_kit.py`, Type 42 PDF, `audit_paper_figure.py`, `check_palette.py`) | Publication SVG/PDF + editable source | Quick exploratory browsing |
| **`diagram-design`** *(external optional)* | Non-paper engineering diagrams (sequence, ER, Gantt, org, kanban, Wardley) or branded HTML/SVG; also supplies primitives to TVE Mode 2 | HTML/SVG/PNG | Data-bound experimental plots |

> **One-line rule:** **Data?** Explore in **Hub**, draft in **AWS**, finalize in **TVE Mode 3**. **Flow/architecture?** Paper in **TVE Mode 2**, general engineering in **`diagram-design`**. **Talks?** **TVE Mode 1 + RTC**.

### 5. Write, review & revise

| Tool | Use when |
|---|---|
| `academic-writing-skills` (`v2.6.0`) | Extended outlines, drafting/revising paragraphs, terminology and flow checks, empirical submission gating (`--require-analysis-audit` / `.research/analysis_audit.json`), and reviewer response letters |
| `paper-review` | Review-only scientific critique memo (no direct manuscript edits), with discipline overlays and round checks |
| `manuscript-delegate-pass` *(external optional)* | Delegate a scoped block edit/check to another model with SHA-256 prepare → verify |
| Hub `project submission-readiness` | Read-only 5-pillar pre-submission readiness check (waivers bound to current snapshot) |

### 6. Talks & briefings

| Tool | Role |
|---|---|
| `research-talk-coach` (`RTC`) | Audience framing, storyline, full speaking script, rehearsal diagnostics, and Q&A prep |
| `technical-visual-explainer` Mode 1 | Maintain one master SVG and reveal it progressively across overview → detail slides |

### 7. Multi-agent collaboration (5-way split)

| Tool | Use when | Core output | Don't use it to |
|---|---|---|---|
| `research-workflow-orchestrator` | Run **one research project** across 8 stages (auto read-only, pause at human gates, resumable) | `.research/workflow_state.yml` | Fan out multiple parallel agents in one round |
| `research-hub-multi-ai` | Run **≥2 delegates in the same round** touching `.research/`, `.paper/`, Zotero, Obsidian, or NLM | `.coord/multi_ai_plan.md` | Single-task delegation or non-research work |
| `agent-collab-skills` *(optional extension)* | Coordinate **non-research** parallel lanes (Native lane table / Harness `.coord/plan.yml`) | Split package & acceptance checklist | Research artifact routing |
| `codex-delegate` / `antigravity-delegate` | Delegate **exactly 1** bounded mechanical/coding subtask | `result.json` / `agy_result_*.md` | Reviews, judgment, or commit decisions |
| `agent-board` *(external optional)* | Read-only visibility across agents and pending human decisions | Status view | Plan or execute tasks |

## Quick Recommendations

- New research workspace: install `research-hub`.
- Writing a paper: install `academic-writing-skills`.
- Cleaning Zotero: install `zotero-skills`.
- Using multiple AI CLIs for bounded mechanical work: install `codex-delegate` and/or `antigravity-delegate`.
- Publishing a workflow to collaborators: send this directory first, then point
  them to the exact skill repo they need.
