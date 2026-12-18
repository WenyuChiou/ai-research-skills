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
[technical-visual-explainer](https://github.com/WenyuChiou/technical-visual-explainer) (`v1.1.1`)

Install with `--with-companions` (`-WithCompanions` on Windows) via `scripts/deploy.sh` / `scripts/deploy.ps1` (see [install.md](install.md)):

| Skill | Use when | Direct skill link |
|---|---|---|
| `research-talk-coach` | You need to turn a research paper into audience-ready slides, full speaking scripts, and rehearsal/Q&A coaching. | [SKILL.md](https://github.com/WenyuChiou/research-talk-coach/blob/main/skills/research-talk-coach/SKILL.md) |
| `technical-visual-explainer` | You need 4-step hybrid concept/architecture diagrams (`SVG`/`.drawio`), progressive talk sequences, or domain-routed paper plots and tables. | [SKILL.md](https://github.com/WenyuChiou/technical-visual-explainer/blob/main/skills/technical-visual-explainer/SKILL.md) |

## Quick Recommendations

- New research workspace: install `research-hub`.
- Writing a paper: install `academic-writing-skills`.
- Cleaning Zotero: install `zotero-skills`.
- Using multiple AI CLIs for bounded mechanical work: install `codex-delegate` and/or `antigravity-delegate`.
- Publishing a workflow to collaborators: send this directory first, then point
  them to the exact skill repo they need.
