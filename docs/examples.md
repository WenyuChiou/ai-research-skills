# What the skills actually produce

Real deliverable shapes so you can decide whether each skill fits your
workflow *before* installing it. All examples below use **synthetic
data** — no real maintainer artifacts.

Languages: [English](examples.md) | [繁中](examples.zh-TW.md)

> The samples are illustrative. Your inputs and prompts will produce
> output of the same *shape* but different content; row counts, tone,
> and verdict mix vary with the source material.

---

## `literature-triage-matrix` — 5 papers, 9 columns

**Input**: A folder of 5 papers (PDFs, Obsidian notes, or Zotero
collection items) + the prompt *"compare these 5 papers by method,
data, claims, limitations."*

**Output** — written to `.research/literature_matrix.md`:

| Citation | Year | Type | Method | Data | Central claim | Domain | Limitation | Relevance |
|---|---|---|---|---|---|---|---|---|
| Chen 2022 | 2022 | empirical | finite-difference flood model, 30 m grid | Hurricane Harvey, 5-day window | Coastal subsidence amplifies surge inundation by 12-18% | Coastal hydrology | Single event; no recurrence-interval sweep | High — direct method match |
| Patel 2023 | 2023 | tooling | open-source ABM platform (`pyabm`) | Synthetic 1000-agent runs | Decentralised insurance pricing converges in <20 ticks under heterogeneous risk | Insurance ABM | No empirical calibration | Medium — pipeline reference |
| Ortiz-Lim 2024 | 2024 | conceptual | Argument-mining + risk taxonomy | 47 IPCC AR6 chapters | "Compound risk" is operationalised inconsistently across WG2 vs WG3 | Climate risk taxonomy | No code; no replication artifact | Low — adjacent framing |
| Kumar 2026 | 2026 | empirical | LLM-as-agent, 6-round multi-issue bargaining | 1200 simulated dyads | Theory-of-mind prompting raises Pareto-efficiency by 9 pp | Multi-agent LLM | Single LLM provider; no human baseline | High — recent + reproducible |
| Wang 2026 | 2026 | empirical | Streaming-platform telemetry + agent-based replay | 4.3M user-streamer interactions | Triadic feedback loop between viewer-streamer-platform reproduces engagement skew | Social ABM | Platform-specific; not pre-registered | Medium — methodological transfer |

**Sanity grid** that the skill auto-emits below the matrix:

```
Method × Domain   coastal  insurance  taxonomy  multi-agent  social-abm
  empirical          1         0          0          1           1
  tooling            0         1          0          0           0
  conceptual         0         0          1          0           0
```

When the grid shows a row/column with only one paper, you can ask the
skill to find more in that cell before writing the lit-review section.

---

## `academic-writing-skills` — banned-word audit + reviewer response

### Banned-word audit (input = a single paragraph)

**Input**: *"The proposed framework leverages a novel deep-learning
pipeline to comprehensively delve into the multifaceted challenges of
flood resilience, robustly demonstrating that our approach is
significantly better than baselines."*

**Output** — line-by-line audit table:

| Span | Banned term | Why flagged | Suggested replacement |
|---|---|---|---|
| "leverages a novel" | `leverages`, `novel` (GenAI filler × 2) | Empty intensifiers; "novel" rarely survives peer review unedited | "uses" / drop "novel" |
| "comprehensively delve" | `delve` | `delve` is on the high-confidence GenAI-fingerprint list (banned_words.md §A) | "examine" / "study" |
| "multifaceted challenges" | `multifaceted` | Empty modifier; specify what makes the challenge multidimensional or drop | "challenges across X, Y, Z dimensions of …" |
| "robustly demonstrating" | `robustly` (without a robustness check cited) | Overclaim absent supporting analysis | drop adverb; state the test that earns the word |
| "significantly better" (no *p*-value / effect size) | `significantly` (vernacular vs statistical) | Reviewer pattern: 1 in 4 reviewers will flag | "outperforms baselines by *X%* (CI [a, b])" |

**Summary verdict**: 5 issues / 1 paragraph. Recommend revision before
submission.

### Reviewer-response table (input = `.paper/reviewer_comments.md`)

**Input** — a `.paper/reviewer_comments.md` with 6 comments numbered R2.1-R2.6.

**Output** — `.paper/reviewer_responses.md` skeleton:

| Comment | Anchor (manuscript span) | Author response (student tone) | Manuscript change | Evidence cited |
|---|---|---|---|---|
| R2.1 — *"Figure 3 axis ordering is unconventional."* | §4.2 Fig. 3 caption | Fixed. Reordered axes to median-asc, retained outlier band. | Fig. 3 panels (b, c) regenerated. | `figures/fig3_v2.pdf` |
| R2.2 — *"Where does the 12% number come from?"* | §3.1 last paragraph | The 12% is the mean of bootstrap distributions (n=10000), now reported with 95% CI. | Added "Mean 12% (95% CI 9-15%)" to §3.1. | `.paper/figures.yml` row C3 |
| R2.3 — *"Why not cite Smith 2019?"* | §1.3 background | Added. Smith 2019 frames the FFE/EH distinction we use; relevant. | Citation added at §1.3; reference list updated. | Smith 2019 *J. Hydrol.* 575:122-138 |
| R2.4 — *"Discussion overclaims the policy lesson."* | §6 last paragraph | Agreed. Softened "proves" → "is consistent with" and added domain caveat. | §6 rewritten; 1 sentence on transferability scope. | — |
| R2.5 — *"Section 5 is repetitive."* | §5.1, §5.4 | Removed §5.4 (duplicated §5.1's mechanism); merged surviving content into §5.1. | §5 cut from 4 subsections to 3. | — |
| R2.6 — *"Where is the code?"* | (missing) | Public Zenodo DOI added to acknowledgements + footnote. | Added Zenodo DOI + repo URL to acknowledgements. | DOI 10.5281/zenodo.xxxxxxx |

Tone, banned-word audit, and concession-threshold rules from
`reviewer_response_workflow.md` are applied during generation.

---

## `zotero-library-curator` — preview-only audit report

**Input**: An 800-item Zotero library + prompt *"audit my library for
duplicates, orphan tags, and bloat."*

**Output** — written in conversation (no library writes):

```
Library audit — 2024-03-15  (synthetic — not a real maintainer run)

Items inspected:       814
Read-only?             yes (no changes applied)

Findings:
  ▸ Duplicate DOIs:          11   (3 high-confidence pairs shown below)
  ▸ Orphan-tag items:        42   (items with no tags in any collection)
  ▸ Near-duplicate tags:     27   (case-only or trailing-whitespace variants)
  ▸ Sparse tags (≤2 items):  398  (81% of total tag vocabulary)
  ▸ Cluster bloat (>200):    1    ("methodology" — 247 items, consider sub-splits)

High-confidence duplicate pairs:
  1. doi:10.1029/2018wr023456
     - keep: Chen, Y. (2018) — "Flood model intercomparison" — has full text
     - merge: Chen, Y. (2018) — same DOI, no attachment, manual entry
  2. doi:10.1038/s41586-020-2649-2
     - keep: Wei, K. (2020) — has annotations + tags
     - merge: K. Wei (2020) — duplicate author-format entry
  3. doi:10.1175/jhm-d-19-0157.1
     - keep: full citation w/ collection assignments
     - merge: bare title-only entry

Suggested next action:
  Hand the high-confidence pairs to `zotero-skills` (the CRUD plugin):
    "merge the 3 duplicate DOIs identified by the curator audit"
  Curator does NOT write; zotero-skills DOES. Back up the library first.
```

The curator only emits this report; the actual merge / delete happens
in `zotero-skills` after you confirm.

---

## `paper-summarize` — Per-paper summary output (abstract-only CLI mode)

*Note: For single-paper body reading, `paper-summarize` defaults to a host-native study-type routed full-text summary — the seven-section empirical contract (Why, Objective, Methods, Results, Conclusions, Key Points, Limitations) or the five-part theoretical/conceptual/formal/historical contract (Core Thesis & Propositions; Definitions, Concepts & Premises; Derivation, Argumentation & Mechanism; Scope Conditions, Assumptions & Conclusions; Counterexamples, Tensions & Legacy, with deterministic 7-slot Hub SQLite mapping when requested) — with no Hub CLI required. The example below illustrates the separate abstract-only CLI batch mode (`research-hub summarize`) on stored abstracts.*

**Input**: An Obsidian cluster of 5 ingested papers whose per-paper
notes still have TODO skeletons (created by `research-hub auto` or abstract-only `ingest`).

**Output** — for each paper, one markdown block written into enabled
Obsidian notes and owned Zotero summary child notes (separate destinations,
not a distributed transaction: unconfirmed remote writes remain unknown, with
guarded best-effort local compensation):

```markdown
## Key Findings

- Decentralised insurance pricing under heterogeneous risk converges
  in <20 ticks across all 36 parameter combinations the authors
  swept. The convergence is robust to asymmetric information but
  brittle when more than 30% of agents underreport risk class
  (convergence time grows super-linearly).
- The pricing mechanism's stability depends on the *number* of
  insurers, not their market share — a 5-insurer 80/20 market and a
  5-insurer 20/20/20/20/20 market both converge in the same horizon.

## Methodology

- Agent-based simulation in `pyabm` (Patel's open-source platform).
- 1000 agents per run; 36 parameter combinations (3 risk-class
  distributions × 4 information regimes × 3 market structures).
- Outcome metric: time-to-equilibrium plus a Lyapunov-style stability
  index defined in §3.2.

## Relevance

- Method match: directly relevant to a reader's own coupled ABM
  project — substitute your active project name and section reference.
- Use-case: pricing-mechanism robustness check (or analogous
  mechanism-stability check) under whichever risk-misperception
  scenario you're modelling.
- Skip if: not working on insurance / pricing mechanisms; this paper
  is upstream tooling, not a substantive ABM claim about social
  outcomes.
```

The block lands at the existing `## Key Findings` / `## Methodology` /
`## Relevance` headings (it replaces TODO skeletons, doesn't append).

---

## `gap-to-topic` — 3-gate decision dossier for a candidate topic

**Input**: A candidate thesis or proposal topic (Socratically articulated
in §0) — e.g. *"LLM agents for human behaviour in socio-hydrology"* — plus
the broader area to search (*"LLM applications in water resources"*).

**Output bundle** — 4 files written to `.research/`, plus a matching
`topic_dossier.docx` emitted via `scripts/dossier_to_docx.js`:

| File | What it is |
|---|---|
| `topic_dossier.md` / `.docx` | 7-section + 2-appendix research-grade decision memo: Executive Summary with per-candidate verdict cards → Definitions → Decision Scorecards (3 gates × Likert) → Evidence Base → Gate-by-Gate Assessment → Risks & Kill Tests → Recommended Next Steps → reproducibility-log Appendix A → file-list Appendix B |
| `topic_dossier.bib` | BibTeX reference list — every cited paper with a resolvable DOI / arXiv ID |
| `topic_dossier.gaps.yml` | Machine-readable structured export — per-gap `verdict` / `verdict_reason` / `feasibility` / `dead_end_status` plus `open_questions[]`. Read by `research-design-helper` v0.3.12+ for Stage 3a handoff |
| `literature_matrix.md` | Paper-by-paper comparison table (method / claim / evidence type / limitation / relevance) — built by `literature-triage-matrix` as §1 step 2 |

**Historical candidate-level verdicts** — the 2026-05-22 example was
written against the three-label scheme below. Its verdicts describe that
screening run, not a current
researcher selection. Neutral scores do not by themselves clear a gate.

| Verdict | Meaning | Color in `.docx` |
|---|---|---|
| **Do not pursue — as stated** | At least one gate fails (occupied / not a contribution / not feasible). Salvage path optional. | Light red |
| **Worth pursuing — only if its open conditions hold** | Historical conditional recommendation; unresolved search, contribution, and feasibility checks remain. A neutral score is not acceptance. | Light yellow |
| **Worth pursuing** | Historical label for a positive recommendation; current use still requires evidence review and explicit researcher selection. | Light green |

**Gate-cell status** — inside the per-candidate scorecard, individual gate cells can also carry a "skipped" status when an earlier gate in the same candidate fails (the remaining gates are short-circuited):

| Status | Meaning | Color in `.docx` |
|---|---|---|
| `Not assessed` | Gate skipped because an earlier gate in the same scorecard already failed. Applies to **cells inside the scorecard table**, NOT to candidate-level verdicts. | Light grey |

A bilingual historical example from the 2026-05-22 dogfood run (LLM
applications in water resources, two candidates, one `no-go` + one
`conditional-go`) ships below. The original search date, counts, scores,
and machine-readable verdicts are retained; annotations distinguish them
from current unknowns. No new search or human selection is claimed.

- [`example-topic-dossier.md`](example-topic-dossier.md) / [`.docx`](example-topic-dossier.docx)
- [`example-topic-dossier.bib`](example-topic-dossier.bib)
- [`example-topic-dossier.gaps.yml`](example-topic-dossier.gaps.yml)
- [`example-topic-dossier.zh-TW.md`](example-topic-dossier.zh-TW.md) / [`.zh-TW.docx`](example-topic-dossier.zh-TW.docx)

The `.docx` files render with bilingual verdict colour coding
(`gen_docx.js` regex matches both English `"do not pursue"` and zh-TW
`"不予推進"`) and en / zh-TW font auto-selection (Microsoft JhengHei
when the filename matches `.zh|zh-|zh_|-tw|-cn`, Arial otherwise).

---

## `research-design-helper` — Stage 3a design brief

**Input**: A research idea, typically a `conditional-go` candidate from
a prior `gap-to-topic` dossier run (companion example below). The skill
walks the researcher through five Socratic segments and writes the
result to `.research/design_brief.md`.

**Output bundle** — one Markdown file with YAML frontmatter:

| Section | What it captures |
|---|---|
| Frontmatter (`source`, `gap_verdict`, `placeholder_segments`) | Provenance back to the upstream `gap-to-topic` candidate (v0.3.12+ wire); machine-flag list for any segment filled by non-Socratic placeholder content (v0.3.15+) |
| §1 Research question | Sharpened RQ in one falsifiable sentence + the falsification condition + smallest-1-week-prototype scope |
| §2 Expected mechanism | Causal chain with explicit "most uncertain step" + "first step you'd bet breaks" annotations |
| §3 Identifiability check | Discriminating condition, confounders to rule out, missing-data plan |
| §4 Validation plan | Success metric, baseline being beaten, negative control |
| §5 Risk register | 3–5 named risks each with early-warning signal + mitigation |

A complete example, pre-filled from a Stage 2 dossier and showing the
provenance wire + the placeholder-segments convention, ships in this
repo as:

- [`example-design-brief.md`](example-design-brief.md)

The brief's frontmatter `source: topic_dossier.gaps.yml#G2` points back
to Candidate 2 of the [`example-topic-dossier.gaps.yml`](example-topic-dossier.gaps.yml)
that opens the Stage 2 → 3a wire.

---

## `research-context-compressor` — Stage 3b project manifest

**Input**: A research repository, optionally containing a
`.research/design_brief.md` from a Stage 3a `research-design-helper`
session. The skill scans the repo and writes
`.research/project_manifest.yml` as a machine-readable orientation
file that future AI sessions read instead of re-scanning the repo.

**Output**: one YAML file with these schema features visible in the
example:

| Field | Notes |
|---|---|
| `project_name`, `research_area`, `research_question`, `current_stage`, `last_updated` | Required core fields |
| `provenance.from_gap` | Copied verbatim from the upstream design_brief frontmatter `source` field (v0.3.12+ wire); lets project-orienter trace the manifest back to the dossier candidate |
| Optional descriptive fields (`tools`, `datasets`, `entrypoints`, etc.) | Populated from repo-scan inputs (README, `pyproject.toml`, `scripts/`, `data/`); empty list when honestly unknown rather than invented |

A complete example showing the provenance wire (manifest copied the
`source` from the brief into `provenance.from_gap`) ships as:

- [`example-project-manifest.yml`](example-project-manifest.yml)

The manifest's `research_question` mirrors the sharpened RQ from
[`example-design-brief.md`](example-design-brief.md) §1 verbatim — the
brief is the authority; the manifest mirrors it.

---

## `paper-memory-builder` — Stage 7 paper memory

**Input**: A manuscript file (`.docx`, `.tex`, `.md`) plus optional
figures directory and `.research/` manifests for context. The skill
extracts paper-level claims and figure inventory into
`.paper/{claims.yml, figures.yml, revision_history.yml}` so the
downstream `academic-writing-skills` skill can run claim-evidence
audits, banned-word passes, and reviewer-response work without
re-reading the manuscript each time.

**Output bundle** — two YAML files plus an append-only history log:

| File | What it carries |
|---|---|
| `claims.yml` | Every paper-level claim with `evidence_artifacts`, `figure_or_table`, `status`, `risk`, `sentence_in_manuscript`. Enforces the anti-leakage rule: claims with empty `evidence_artifacts` carry `status: gap` + a non-empty `gap_reason`. |
| `figures.yml` | Figure inventory with `file`, `panels`, `key_numbers`, `supports_claims` cross-references. `file:` accepts sentinel values like `embedded-in-manuscript` (v0.3.16+) for Word-based workflows with no separable figure source files. |
| `revision_history.yml` | Append-only audit trail of which claims were added / changed / dropped each revision round. |

<a id="hub-file-check"></a>

### Check the three example files in Research Hub

For *Toward HydroLLM*, start with the [catalog record](example-topic-dossier.bib)
(`kizilkaya2025hydrollm`). In [claims](example-paper-memory-claims.yml), C1 is
a draft about the title. C2–C5 are questions to check against the full paper.
The [figure inventory](example-paper-memory-figures.yml) stays empty until
you inspect the manuscript. If a figure supports a claim, record the link in
both `supports_claims` and `figure_or_table`.

If your Hub build offers **Evidence → Import research files**, start in a project with no existing paper folder. In `docs/`, select `example-paper-memory-claims.yml`, `example-paper-memory-figures.yml` and `example-topic-dossier.bib` together. Expect 5 claims, 4 gaps and 1 draft. Check the project and filenames before **Confirm import**. The original files stay in place. Hub keeps copies in the selected project, rewrites file references in the working copies and checks their versions. Submission readiness should flag C2–C5. This does not evaluate the paper or create workspace claims.

To inspect files without importing them, cancel at the preview or use the CLI.
First check that `research-hub-check-claims --help` lists `--strict` and `--figures-file`,
and `research-hub-check-figures --help` lists `--strict` and `--claims-file`.
If a command or flag is missing, [activate a virtual environment](setup-guide.md#hub-venv),
run `python -m pip install -U research-hub-pipeline` and check again.

Run both checks from the catalog root.
The evidence root defaults to the YAML directory (`docs/`). These commands
check files and links. Read the source before marking a claim supported.
If the bibliography’s SHA-256 differs from C1’s, review the changes and recheck the title
before updating `artifact_digests`.

```sh
research-hub-check-claims --strict --figures-file docs/example-paper-memory-figures.yml docs/example-paper-memory-claims.yml
research-hub-check-figures --strict --claims-file docs/example-paper-memory-claims.yml docs/example-paper-memory-figures.yml
```

---

## Stage 4 — design brief to scaffolded code (cookbook, two paths)

**Input**: [`example-design-brief.md`](example-design-brief.md) from
Stage 3a. **Output**: a scaffold of prompt files, scripts, analysis
modules, and a test harness in *your* project repo — not a YAML
manifest with a fixed schema. Because the output is code, Stage 4 is
intentionally **not a dedicated skill**; the handoff is operator-glue,
and a cookbook documents it.

The cookbook ships [two paths](example-design-to-build.md) — choose by
scaffold size and how mechanical the work is:

| Path | When | Tooling |
|---|---|---|
| **A — Claude-direct** | ≤ 4 files OR judgment-heavy (architecture, library picks, prompt-shape iteration) | Claude's `Write` / `Edit` |
| **B — `codex-delegate`** | ≥ 5 files AND stable pattern (test skeletons, baseline variants, scripted layout) | `codex-delegate` skill; Codex executes, Claude reviews the diff |

Both paths start from the same brief and produce structurally similar
scaffolds. The decision is about where the token cost lands — see the
`codex-delegate` *"~1× (don't bother)"* anti-pattern for the single-file
case. The cookbook documents the **exact acceptance commands** for each
path (e.g. `python -m py_compile $(git ls-files '*.py')`,
`grep -c "design_brief" ...`) so the scaffold's traceability to the
brief is mechanically verifiable.

A mixed scaffold (mechanical files + judgment files) is split between
the two paths; both get gated by the same `code-reviewer` pass before
commit.

See [`example-design-to-build.md`](example-design-to-build.md) for the
full cookbook including the codex brief template, wrapper invocation,
review checklist, and the anti-patterns table.

---

## Putting it together — a full literature-review deliverable

The per-skill samples above are fragments. Run the research-hub literature
pipeline end to end — `search` → `literature-triage-matrix` →
`research-design-helper` — and those fragments add up to one consolidated
document: a **literature-review deliverable** — all nine sections, from a
TL;DR and literature inventory through per-paper summaries, a cross-paper
synthesis, a tagged research-gap analysis, open questions, a recommended
next step, references, and a provenance section.

A complete synthetic example — the full 9-section shape, ready to reuse as a
template — is at
[`example-literature-review-deliverable.md`](example-literature-review-deliverable.md)
([繁中](example-literature-review-deliverable.zh-TW.md)).

---

## What these examples do NOT show

- **Real time-to-complete numbers** — see `README.md` § "Time + cost
  expectations" for realistic ranges. Output length scales with input;
  a 5-paper triage matrix typically completes in 1-3 minutes of
  conversation; a 6-comment reviewer response in 3-8 minutes.
- **Errors and edge cases** — every skill has a `## Limitations`
  section in its own SKILL.md. When a skill cannot find the input it
  expects (no `.paper/`, no Zotero connection, no source bundle), it
  prints a clear "missing prereq" message rather than hallucinating
  output.
- **Real research data** — the matrix, banned-word audit, library
  report, and Key Findings above are synthetic. Real results from the
  maintainer's workflow are not published in this catalog (per the
  `## Limitations` policy of "no real maintainer artifacts").

Open an [issue](https://github.com/WenyuChiou/ai-research-skills/issues)
if a skill produces output meaningfully different from the shape shown
here — that's a real bug worth reporting.
