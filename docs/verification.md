# Skill Verification Report

> **Current support boundary (2026-08-31).** `gemini-delegate` is retired and
> absent from active catalog, marketplace, installation, and routing surfaces.
> Gemini commands below are preserved historical evidence only. Current machine
> status is catalog v4 plus the optional `agent-collab-harness` extension.

**Current catalog sync:** 2026-12-28 for catalog 1.11.7 docs.
Current machine-readable status lives in
[`catalog/skills.yml`](../catalog/skills.yml): 18 active skills across
5 plugins plus 2 registered optional companions (`technical-visual-explainer`
`v1.2.0`, `research-talk-coach` `v1.0.0`); `research-workspace` contains 13 skills including
`research-workflow-orchestrator` and `research-analysis-verifier`; 16 skills are T1 and
`research-workflow-orchestrator` plus `antigravity-delegate` are T2. This 2026-12-20 sync
incorporates the Phase 2 closed-loop wiring across `research-hub` / `research-workspace`
(`v1.15.0` / `0.5.67`, `009c2803`, PR #367), `academic-writing-skills` (`v2.5.0`,
`c9ea3309`, PR #73), and `technical-visual-explainer` (`v1.2.0`, `3b887762`, PR #7),
plus the cross-repo contract smoke checker (`scripts/check_cross_repo_smoke.py`).

Historical audit sections below preserve point-in-time evidence, including
the 2026-05-09 archived `gemini-delegate` checks.

Static schema checks do not establish live host behavior. Report-only monthly health/drift checks never renew a human verification date, and unresolved findings need human review.

**Last full historical run:** 2026-05-09 (delegate cleanup pass; supersedes 2026-04-25 T1 promotion pass)
**Tested on:** Windows 11, Python 3.14, `research-hub-pipeline` 0.45.0,
`codex-cli` 0.121.0, `gemini` 0.38.2.
**Tester:** Claude (Opus 4.7) against the user's real workspace (1100+
papers in `knowledge-base`, active Zotero library, live NotebookLM
session).

## 2026-12-28 — v1.11.7 Academic Writing v2.11.0 Sync (T1)

- **`academic-writing-skills` (`v2.11.0`, commit `a80b8e71`, PR #89; incorporates `v2.10.0` `7b061295`, PR #88):**
  - `v2.10.0`: Added `exemplar-style-calibration.md` (EN/zh-TW/zh-CN) with precedence guardrails, metadata-only `.research/exemplar_style_profile.yml`, and proactive open-access paper discovery (never bypassing paywalls/CAPTCHA); added optional `audience` + `exemplar_style_profile` fields to `manuscript_state_template.json`; wired `--exemplar-profile` into `build_context_envelope.py` and `run_scoped_manuscript_pass.py` (`EXEMPLAR STYLE:` + `Onboarding reminder:` bounded header and `pass_manifest.json` hashes); upgraded `paper-review/SKILL.md` `READER:` to active onboarding, register-drift, and precedence checks.
  - `v2.11.0`: Added study-as-narrative-subject and role-before-detail order across `methods-and-assumptions.md`, `introduction-and-study-context.md`, `outline-to-paragraph.md`, `structure-and-flow-review.md`, `prose-and-citation-editing.md`, `field-writing-profiles.md`, `paper-review/SKILL.md` Pass 2, and `academic-writing-skills/SKILL.md` (EN/zh-TW/zh-CN; no `FLOW008` regex), plus stdlib YAML apostrophe/comment hardening (`_can_open_yaml_quote` + `bracket_depth`) and row-7 `reviewer preferences` wording.
- **Manifest observation sync:** Updated `marketplace.json` (`1.11.7`, `academic-writing-skills` `2.11.0`), `catalog/skills.yml`, `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, and `tests/test_academic_manifest_observation.py`. Accepted baseline remains `1.3.24`; floating ref remains `main`.

## 2026-12-28 — v1.11.6 Academic Writing v2.9.0 Sync (T1)

- **`academic-writing-skills` (`v2.9.0`, commit `f37d4cab`, PR #87):** Multi-study citation synthesis rules and a 4-row relation-to-closing table across EN/zh-TW/zh-CN (`introduction-and-study-context.md`, `discussion-and-limitations.md`, `prose-and-citation-editing.md`, `banned_words.md`, plus matching `paper-review/SKILL.md` Framing & Discussion checks), non-blocking paragraph-scoped `PROSE012` closer cue (`"severity": "diagnostic"`, excluding literal `show up` while retaining `show up to`) in `audit_prose_patterns.py`, and a read-only OOXML-grounded author default `.docx` formatting baseline in `figures-tables-and-supplements.md` (overridden by active venue guides).
- **Manifest observation sync:** Updated `marketplace.json` (`1.11.6`, `academic-writing-skills` `2.9.0`), `catalog/skills.yml`, `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, and `tests/test_academic_manifest_observation.py`. Accepted baseline remains `1.3.24`; floating ref remains `main`.

## 2026-12-28 — v1.11.5 Research Hub v1.17.0 Citation Verification & Undermind-Parity Sync (T1)

- **`research-hub` / `research-workspace` (`v1.17.0` / `0.5.72`, commit `970ecbeb`, PR #372 + PRs #374/#375, PyPI `research-hub-pipeline==1.17.0`, wheel SHA-256 `3712d4d40aff11bb8c8a08a537686d7f4a548c6b04bb0252694d9a309ce0410e`):** Multi-registry `verify_reference_metadata` (arXiv Atom with explicit `vN` conflict detection, CrossRef, OpenAlex, DataCite, Semantic Scholar), SSRF/redirect-bounded `fetch_oa_fulltext` + EuropePMC JATS XML fallback + `.paper/source_texts/<slug>.txt`, epistemic-safe `auto_signals`/`screening_status`, Nature/Vancouver/APA `_parse_in_doc_references`, `[DISPUTED QUOTE — NOT IN SOURCE]` propagation across audit/Obsidian/Zotero, MCP `sync_manuscript_citations` `verify_online`+`fetch_oa`, `analysis_verifier.py` claim-metric cross-checking, and workflow checkpoint/acceptance updates (`31/31` CI + Greptile Review PASS; Pre-PR Rounds 1–2 and Astra Option-B Rounds 1–2 PASS with `0` must-fix blockers).
- **Manifest observation & preview pin sync:** Updated `marketplace.json` (`1.11.5`, `research-workspace` `0.5.72`), `catalog/skills.yml` (`research-hub-pipeline>=1.17.0`), `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, and 5-locale README Research Hub preview pins (`cb82a9dc` -> `970ecbeb`). Accepted Hub baseline remains `0.5.20`.

## 2026-12-23 — v1.11.4 Child-Repo Badge Polish Sync (T1)

- **Manifest observation & preview pin sync:** Refreshed recorded commit/tree observations and the 5-locale Research Hub preview pin to the badge-polish child-repo heads: `research-hub` `0.5.68` (`cb82a9dc`, PR #371), `zotero-skills` `0.4.0` (`1a0492cb`, PR #15), and `academic-writing-skills` `2.8.2` (`1878310b`, PR #85). Accepted baselines and plugin versions remain unchanged; manifest-only refresh.

## 2026-12-23 — v1.11.3 Academic Writing v2.8.2 Sync (T1)

- **Manifest observation sync:** Updated `academic-writing-skills` to `2.8.2` (`655db5d3`, PRs #81/#82/#83/#84). This covers the manifest only; host installation and update delivery were not checked.

## 2026-12-23 — v1.11.2 Badge Polish, Calibrated Custom Chips & AWS v2.7.3 Sync (T1)

- **Badge & chip polish across all 5 READMEs (`README{,.zh-TW,.zh-CN,.ja,.ko}.md`):** Removed the clashing Shields.io MIT badge above the hero cover (cover first, bolded active language link below), trimmed to 4 authentic platform/tool rows (15 chips, zero duplicate `Gemini`, zero homemade internal-module chips), tightened category-to-chip spacing (`<sub>**Category**</sub><br>`), calibrated custom chip typography to `reply-like-me` (`Segoe UI` semibold `1.74 px` stem, `x_start=32.7`, `baseline_y=19.04`, `cap_h=10.19`), and added crisp inner tile borders to `NotebookLM` (`#0a0a0a`/`#43474b`) and `Obsidian` (`#26143c`/`#4c356b`). Visually verified on GitHub dark (`#0d1117`) and light (`#ffffff`) via Playwright screenshot.
- **Manifest observation sync:** Updated `academic-writing-skills` to `2.7.3` (`d55b2143`, PRs #79/#80).

## 2026-12-23 — v1.11.1 Cover-First Ecosystem READMEs, Vector Agent Chips & Academic Writing Sync (T1)

- **`academic-writing-skills` (`v2.7.1`, commit `3de3acc`, PRs #76/#75/#77/#78):** Synchronized `v2.6.1` 10-second `paper-review` first screen & `docs/PAPER_REVIEW{,.zh-TW,.zh-CN}.md`, `v2.7.0` structure/flow/figure_kit additions (`audit_revision_coherence.py`, `figure_kit.py`, `ex5_diagram`, `ex6_printsize`), `v2.7.1` claim-level `MEANING_DRIFT` strict proofread fixes & complete flat-host shim bundling, and PR #78 canonical 3-row agent chips (`pytest`, `skill-version-guard`, `Greptile Review` PASS).
- **`research-hub` (`v1.16.0` / `0.5.68`, commit `df47cbf0`, PR #370) & `zotero-skills` (`0.4.0`, commit `5a4c20b1`, PR #14):** Docs-only canonical badge alignment (`Coding & CLI agents`, `Personal agents`: `Claude Duet · Muse · Grok Bot · dots`, bold custom vector chips); `src/`, `skills/`, and `plugin.json` blobs unchanged (CI + Greptile `5/5` APPROVED + Codex 0 findings).
- **`ai-research-skills` (`v1.11.1`):** Cover-first redesign across all 5 localized READMEs (`README{,.zh-TW,.zh-CN,.ja,.ko}.md`) with 18 bold `28px` vector chips (`docs/img/chips/`), collapsed roadmap `<details>`, 6-row `Skills by Task` table, de-disclaimed `Verification Scope` row (detailed limits moved here), tightened `docs/optional-connectors.md` title, and updated `test_catalog.py` / `test_closeout_documentation.py`.

## 2026-12-22 — v1.11.0 Layer 1 Contracts, Optional Connectors & Phase 3 Sync (T1)

- **`research-hub` / `research-workspace` (`v1.16.0` / `0.5.68`, commit `d07b9a4f`, PR #368, PyPI `research-hub-pipeline==1.16.0`):** Adds read-only `context revision-impact` (`revision_impact.v1`), `supp_file` + `figure_sha256` (`FIGURES.UNHASHED_SUPP_SENTINEL`), qualitative domain pack, and Progressive Disclosure skill UX updates (`31/31` CI + Greptile Review PASS).
- **`academic-writing-skills` (`v2.6.0`, commit `2be81289`, PR #74):** Adds `PROSE023`–`PROSE027` structural de-AI diagnostics, CJK sentence splitting, `PROSE017` demotion, `audit_epistemic_diff.py` (`EPIST001`–`EPIST004`), `audience-contract.md`, `paper-review` `READER:` + reporting guidelines, and `ANALYSIS007` (`201` adapter files, `68/68` localization checks, Greptile Review PASS).
- **`ai-research-skills` (`v1.11.0`):** Adds `scripts/check_layer1_contracts_and_routing.py` (`63/63` trilingual & hard-negative routing), `docs/optional-connectors.md`, `scripts/project_citation_audit_to_viewer.py`, and extended `--installed` cross-repo smoke probes.

## 2026-12-20 — v1.10.0 Phase 2 Closed-Loop Wiring & Cross-Repo Smoke Gate (T1)

- **`research-hub` / `research-workspace` (`v1.15.0` / `0.5.67`, commit `009c2803`, PR #367, PyPI `research-hub-pipeline==1.15.0`):** Preserves `schema_version = "analysis_verifier.v1"` and adds additive snapshot provenance (`project_id`, `project_scopes`, 1 MiB streamed SHA-256 + size `inputs_manifest` covering completed experiments, supported empirical claims, and run receipt inputs/outputs/script/brief, `inputs_digest`, `discovery` including declared `data_dictionary.yml` dirs and `projects/*` wildcards), authoritative `FIGURES.HASH_MISMATCH` / fail-closed missing or unsafe hashed figure references, synced dual schemas, version-aware `WritingAdapter.manuscript_check` for AWS `<2.5.0` vs `>=2.5.0`, and `workspace manuscript check` analysis-audit CLI flags (`31/31` cross-OS CI matrix + Greptile Review PASS).
- **`academic-writing-skills` (`v2.5.0`, commit `c9ea3309`, PR #73):** Adds pure-stdlib `audit_analysis_report.py` (`ANALYSIS001`–`ANALYSIS006`) wired into `manuscript_check.py` (byte-identical EN/zh-TW/zh-CN scripts) and bundled in flat delegate shims (`install_flat_host_shims.py`), enforcing strict empty/SKIP/empty-manifest rejection, per-code `--analysis-accept-warn`, explicit `--project-root`, stateless `project_scopes` validation, and `discovery` replay (`adapter_version: 1.0.0`, `verified_files: 192`, `64` localization checks, Greptile `4/5`).
- **`technical-visual-explainer` (`v1.2.0`, commit `3b887762`, PR #7):** Adds read-only `audit_figures_manifest.py` covering PyYAML fail-closed exit 2, unsafe path & Windows junction rejection, streamed SHA-256 (`FIG_HASH_MISMATCH`), embedded sentinel / unsupported-extension `NO_CHECKS` exit 1, and explicit `palette` CVD gating (`PAL001`, `12/12` unit + `55/55` evals).
- **Catalog verification:** Added `scripts/check_cross_repo_smoke.py` + `tests/fixtures/unsafe_paths_vectors.json` + `tests/test_cross_repo_smoke.py`; verified 10-scenario Phase 2 E2E (`10/10 PASS`) and CloudCoFable Round 2 **`GO`**.

## 2026-12-19 — v1.9.15 Ecosystem Release Sync, Companion Registration, Tool-Routing Matrix & Frontmatter Guard (T1)

- **`research-hub` / `research-workspace` (`v1.14.0` / `0.5.66`, merge commit `8ca7099c`, PR #365, PyPI `research-hub-pipeline==1.14.0`):** Synchronized plugin manifest observations, `.claude-plugin/marketplace.json`, `catalog/skills.yml`, and all 5 localized README preview links to the exact 40-hex merge commit SHA (`8ca7099cd84c934c7e5512d0fde9a4fe80308ddf`). Ships ClaimReview desk, preview-first 3-file paper import, warm-cached `Workspace.snapshot()`, fast `--inputs-only`, compact MCP `view="summary"`, and **BREAKING** explicit `--apply` / `apply=True` + `--approve-candidates` gating for `sync-citations`.
- **Companion releases & schema registration:** Added optional `companions:` (`$defs.companion`) to `schema/skills.schema.json` (dropped cleanly by `scripts/catalog_v3_view.py`), registered `technical-visual-explainer` (`v1.1.2`, commit `854b3f8`, PR #6 YAML `description: >-` fix + `test_skill_frontmatter_valid_yaml`) and `research-talk-coach` (`v1.0.0`, `aae018f7`) in `catalog/skills.yml`, and recorded `agent-collab-skills` PR #13 (`bce24870`).
- **Tool-routing & Stage 5–6 alignment:** Updated Stage 5–6 crosswalk in `docs/pipeline{,.zh-TW}.md` and embedded the calibrated 7-category Tool-Routing Decision Matrix in `docs/skill-directory{,.zh-TW}.md` (linked from all 5 READMEs), covering the 4-way figure split, 5-way multi-agent split, `--apply` / `--human-approvals` precision, and external/optional labels.
- **Drift guard:** Added `check_installed_frontmatter` (`yaml.safe_load` check across deployed `~/.agents/skills` and `~/.codex/skills` core + companion `SKILL.md` files) to `scripts/check_skill_drift.py` with unit coverage in `tests/test_skill_health.py`.

## 2026-12-18 — v1.9.14 Catalog Sync & Ecosystem Documentation / Companion Release Alignment (T1)

- **Upstream doc & release sync across all 5 marketplace plugins (manifest blobs unchanged):**
  - `academic-writing-skills` (`2.3.0`, `main` commit `4ef6aea5`, PR #70/#71): streamlined cover READMEs, restored trilingual section-guide link tables in `docs/USER_GUIDE{,.zh-TW,.zh-CN}.md`, aligned `Meta Muse Code` labels (`78 passed` targeted pytest + `64/64` localization checks).
  - `research-hub` / `research-workspace` (`0.5.65`, `master` commit `cdc9b017`, PR #364): added CI badge & `Cursor` host in READMEs, aligned `notebooklm-py` `0.8.6` doc pins, scoped Writing pin descriptions to CI-tested `2.0.1` (`1.8.0` screenshot baseline), and documented `v1.13.0` citation verification/sync.
  - `zotero-skills` (`0.4.0`, `master` commit `f86213a6`, PR #12, GitHub Release `v0.4.0`): added Antigravity row in client tables, dated `[0.4.0] - 2026-12-18` in `CHANGELOG.md`, and published GitHub Release `v0.4.0` (`129 passed, 1 skipped`).
  - `codex-delegate` (`0.1.7`, `master` commit `70fe6b18`, PR #19) & `antigravity-delegate` (`0.1.7`, `master` commit `3c4753b6`, PR #9): added CI/MIT badges, compact host tables, `-BriefPath` PS5.1 doc fix (`antigravity-delegate`), and `v0.1.7` compatibility header (`codex-delegate`).
- **Companion ecosystem releases:** `technical-visual-explainer` (`v1.1.1`, commit `810616ae`, PR #5; root `CHANGELOG.md`, `v1.1.1` badge, `research-hub` link, multi-host install, pruned unused legacy PNGs; `4/4` unit tests) and `research-talk-coach` (`v1.0.0`, commit `aae018f7`, PR #2, initial GitHub Release `v1.0.0`; `CHANGELOG.md`, `v1.0.0` badge, streamlined cover, `Cursor`/`--with-companions` + companion cross-links; `7/7` unit tests).
- **Manifest observation & directory sync:** Synchronized `test-corpus/integration/manifest-observations.json`, `tests/test_academic_manifest_observation.py`, `tests/test_hub_source_acceptance.py`, `.claude-plugin/marketplace.json` (`1.9.14`), `catalog/skills.yml`, and `docs/skill-directory{,.zh-TW}.md` (added Companion skills section).

## 2026-12-18 — v1.9.13 Catalog Sync & Interactive 4-Mode Citation Verification / Clean Zotero-Obsidian Sync (T1)

- **`paper-memory-builder` & `research-hub` (`v1.13.0` / plugin `0.5.65`, commit `a5c24172`, PR #363, PyPI `research-hub-pipeline==1.13.0`):** Added interactive 4-mode manuscript citation extraction (`.md`, `.txt`, `.tex`+`.bib`, and XXE/zip-bomb-safe `.docx` skipping `<w:del>`), 6 usage categories with explicit `cited_aspect`, deterministic local quote verification, fail-closed DOI/arXiv authenticity gating before external writes, and idempotent clean sync across Standalone `.paper/`, Obsidian-only, Zotero-only, and Zotero + Obsidian (`context verify-citations`, `context sync-citations`, MCP `verify_manuscript_citations` / `sync_manuscript_citations` with `manuscript_slug` validation, and `--clean` teardown); passed `31/31` non-skipped cross-OS CI checks (`ubuntu`/`macos`/`windows`, Python 3.10–3.14) + Greptile Review, `38` targeted contract tests, `244` pre-commit targeted tests, Round 2 internal swarm `APPROVE` (5/5 4-mode E2E + unit suites), and isolated PyPI `1.13.0` CLI E2E `PASS` (Standalone `.paper/` + Temp-Obsidian with `RESEARCH_HUB_NO_ZOTERO=1`).
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.65`, commit `a5c24172`) in `test-corpus/integration/manifest-observations.json`, `tests/test_hub_source_acceptance.py`, `tests/test_install_contract.py`, and `.claude-plugin/marketplace.json`.

## 2026-12-18 — v1.9.12 Catalog Sync & Platform Path-String / Display-Literal Closure Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.10` / plugin `0.5.64`, commit `f0563fd2`, PR #362, PyPI `research-hub-pipeline==1.12.10`; building on `v1.12.9` / PR #361..`v1.12.0` / PR #352):** Closed `P1-R2-01` by tracking platform-dependent path string expressions (`str(Path)`, `f"{Path}"`, `os.path.join`, `os.fspath`) via `_is_ast_platform_path_str` and `path_str_vars` so cross-platform branches are preserved rather than pruned on Windows, and closed `P2-R2-01` via `_visit_display_arg` so display-only `print()`/`logging.*`/`warnings.warn()` string literals no longer block decoys while nested real I/O (`open(...)`) stays protected; passed full Python 3.10–3.14 CI (`31/31` non-skipped checks, `159` targeted verifier/version tests) and isolated PyPI User E2E `PASS` (`12` protected blocked, `7` decoys/audit writable).
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.64`, commit `f0563fd2`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.
- **Companion ecosystem release (`technical-visual-explainer` `v1.1.1`, commit `1442453c`, PR #3):** Verified deterministic Mode 2 SVG + synchronized `.drawio` `flowchart_kit.py`, strict `FIG011` SVG preflight in `audit_paper_figure.py`, and streamlined EN/`zh-TW` READMEs (`24/24` evals, `4/4` unit tests, CI `Package checks` green, `19/19` local SHA-256 parity).

## 2026-12-17 — v1.9.11 Catalog Sync (`academic-writing-skills` `2.3.0` & Companion `technical-visual-explainer` `1.1.0`) (T1)

- **`academic-writing-skills` (`2.3.0`, commit `c1118e59`, PR #69):** Switches `publication_figure_template.py` default panel tags to `(a)` / `(b)` / `(c)` with explicit `nature` (`a`/`b`) and `science-cell` (`A`/`B`) domain overrides, adds `FIG010` (`/Type3` bitmap PDF & corrupt-PDF gate) plus `>= 11 pt` PDF `FIG008` micro-text checks with superscript geometry allowance and O(N) negative scientific mathtext `FIG003` exemptions in `audit_figure_style.py`, updates trilingual `Table 1.` / `表 1.` spanner display examples across `en`/`zh-TW`/`zh-CN`, and consolidates routing for complex multi-domain plots, tables, 4-step hybrid concept/architecture diagrams, and progressive talk visuals to companion `WenyuChiou/technical-visual-explainer` (`v1.1.0`). Verified via `64` localization checks, `186` adapter-bundle hashes, `43/43` regression checks, `169 passed, 2 skipped` targeted pytest cases, and Ubuntu CI (`pytest`, `skill-version-guard`, `Greptile Review` PASS).
- **Companion skill & README sync:** Updated `technical-visual-explainer` (`v1.1.0`, PR #2) description across all 5 localized READMEs (`README.md`, `README.zh-TW.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) and synchronized `academic-writing-skills` (`2.3.0`, commit `c1118e59`) in `test-corpus/integration/manifest-observations.json`, `tests/test_academic_manifest_observation.py`, and `.claude-plugin/marketplace.json`.

## 2026-12-17 — v1.9.10 Catalog Sync & Loop Control-Flow / Width / Token-Boundary Closure Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.9` / plugin `0.5.63`, commit `93e7c9ec`, PR #361, PyPI `research-hub-pipeline==1.12.9`; building on `v1.12.8` / PR #360..`v1.12.0` / PR #352):** Stripped leading zeros before integer checks on large zero-padded format widths (`0*4400 + 2d`), added static boolean evaluation (`_resolve_ast_bool`), loop `break`/`continue`/`maybe_exit` propagation with cross-iteration purge of mutated variables and `Path` scalar separation (`path_vars`), supported numeric `ast.Div` / `/=` float division while preserving `Path / str`, gated nested recursion in both positional and `=`-flag branches on `allow_subcmd_flags and not after_double_dash` plus Pass-1 single-quoted subcommand span skipping (preserving `cmd_root_apostrophes`), and avoided premature prefix-dir fragments on uncreated POSIX `\`-escaped chains while keeping existing trailing-backslash dirs intact; passed full Python 3.10–3.14 CI (`37` verifier cases under `--timeout=30`) and isolated PyPI User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.63`, commit `93e7c9ec`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-17 — v1.9.9 Catalog Sync & Verifier Boundary P1-05..P1-09 Closure Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.8` / plugin `0.5.62`, commit `6da163f3`, PR #360, PyPI `research-hub-pipeline==1.12.8`; building on `v1.12.7` / PR #359..`v1.12.0` / PR #352):** Closed all five boundary cases from `v1.12.7`: kept `_SubcmdTracker` in `rscript` mode across repeated `-e`/`--expr` flags until `--args`/positional/`--`, added AST `format_spec` + scalar binding + bounded static `for` unrolling with `OverflowError`/`ValueError`/`ZeroDivisionError` and mutation purge guards (Python 3.10+ AST safe), generalized attached combined short flags (`-uc'...'`/`-lc'...'`), reset wrapper `--` (`uv run --`, `env --`, `timeout 5 --`) to `init` for child interpreters while preserving post-interpreter `--` as `user_args`, and handled unquoted multi-token `cmd /c` / `powershell -Command` tails recursively; passed full Python 3.10–3.14 CI (`159` targeted verifier cases) and isolated PyPI User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.62`, commit `6da163f3`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-17 — v1.9.8 Catalog Sync & Static Python `-c` Inline Artifact / P2 Decoy `--write-report` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.7` / plugin `0.5.61`, commit `39ac73cf`, PR #359, PyPI `research-hub-pipeline==1.12.7`; building on `v1.12.6` / PR #358, `v1.12.5` / PR #357, `v1.12.4` / PR #356, `v1.12.3` / PR #355, `v1.12.2` / PR #354, `v1.12.1` / PR #353 & `v1.12.0` / PR #352):** Added pure static `ast`-based inline payload extraction (`_extract_python_inline_candidates` with `_resolve_ast_path_expr` for constants, local assignments, f-strings, `Path /`, `os.path.join`, `Path(...).mkdir()`/`open()`, I/O and `subprocess.*` calls, plus quoted-string `SyntaxError`/`Rscript -e` fallbacks via `_extract_quoted_string_candidates`) dispatched via `_SubcmdTracker.step_ex`, protecting existing and future artifacts outside `results/` (`outputs/inline_out.csv`, `outputs/mk_dir/`, `outputs/noext`) without leaving trailing commas or `_IO_MODE_STRINGS` (`w`, `r`, `c`) blocking unrelated root decoys; enforced `allow_subcmd_flags` on `=`-joined `--command=`/`--cmd=` flags so uncreated user-script flags do not split decoys, guarded uncreated Pass-1 POSIX `\`-escaped space chains so root decoys stay writable while preserving mixed Windows trailing-backslash directories, and passed full Python 3.10–3.14 CI + isolated PyPI User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.61`, commit `39ac73cf`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-17 — v1.9.7 Catalog Sync (`academic-writing-skills` `2.2.0`) (T1)

- **`academic-writing-skills` (`2.2.0`, commit `3a6e40af`, PR #68):** Added clean-room MIT `publication_clean.mplstyle` and `publication_figure_template.py` (mirrored across `en`, `zh-tw`, `zh-cn` and bundled in `adapter.json` `186` files plus all 7 flat host shims), AST checks `FIG008` (`< 11 pt` micro-text) and `FIG009` (`.bar_label()` clutter) in `audit_figure_style.py`, deterministic `scripts/generate_example_figures.py`, and re-rendered 18 quantitative Before/After examples. Verified upstream via `42/42` regression tests, `575` local pytest cases, and Ubuntu CI live CJK rendering.
- **Manifest observation sync:** Synchronized `academic-writing-skills` (`2.2.0`, commit `3a6e40af`) in `test-corpus/integration/manifest-observations.json`, `tests/test_academic_manifest_observation.py`, and `.claude-plugin/marketplace.json`.

## 2026-12-17 — v1.9.6 Catalog Sync & Script `-c` Flag / Mixed-Separator Windows Trailing Backslash `--write-report` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.6` / plugin `0.5.60`, commit `c4e1cdd4`, PR #358, PyPI `research-hub-pipeline==1.12.6`; building on `v1.12.5` / PR #357, `v1.12.4` / PR #356, `v1.12.3` / PR #355, `v1.12.2` / PR #354, `v1.12.1` / PR #353 & `v1.12.0` / PR #352):** Replaced blanket subcommand-flag matching in `_collect_protected_write_targets` with stateful command-position classification (`_SubcmdTracker`, `_classify_executable_token`, and path-first token resolution in `_extract_single_argv_token`) so user-script `-c`/`--command`/`--cmd` arguments (`python scripts/train.py -c "configs/my cfg.yml"`, `["python", "scripts/train.py", "-c", "configs/run -v2.yml"]`, `bash scripts/run.sh -c ...`) stay intact without decoy splits while nested shell/interpreter invocations (`srun -u bash -ce`, `uv run --with pyyaml bash -lc`, `cmd /c`, `powershell -Command`) still recurse cleanly; restricted Pass-1 POSIX backslash escaping and single-quote span handling so mixed-separator Windows trailing backslashes (`outputs/win_trail\`) plus following flags (`--config=configs/train.yml`) and Windows apostrophe filenames stay protected on `--write-report`. Verified upstream via `pytest tests/test_analysis_verifier.py` and isolated PyPI User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.60`, commit `c4e1cdd4`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-16 — v1.9.5 Catalog Sync & Structured `list[str]` Argv / Windows Metacharacter Filename `--write-report` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.5` / plugin `0.5.59`, commit `abc21ff3`, PR #357, PyPI `research-hub-pipeline==1.12.5`; building on `v1.12.4` / PR #356, `v1.12.3` / PR #355, `v1.12.2` / PR #354, `v1.12.1` / PR #353 & `v1.12.0` / PR #352):** Preserved structured `list[str]` / `argv` element boundaries in `_collect_protected_write_targets` (`_extract_structured_argv_candidates` and `_extract_single_argv_token`) for hyphenated/semicolon flag values (`--config=configs/run -v2.yml`, `--config=configs/run;final.yml`) and added dual Microsoft `CommandLineToArgvW` + POSIX shell passes (`_tokenize_windows_argv` + `_tokenize_posix_shell`) so unquoted Windows filenames with `&`, `;`, `'`, or trailing backslashes (`scripts/fit&eval.py`, `scripts/o'neill_fit.py`, `outputs\win_trail\`) stay protected on `--write-report` while leaving unrelated root decoys writable. Verified upstream via `pytest tests/test_analysis_verifier.py` and isolated PyPI User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.59`, commit `abc21ff3`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-16 — v1.9.4 Catalog Sync & Whole-Argument Windows/POSIX Command Quoting `--write-report` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.4` / plugin `0.5.58`, commit `8acb991d`, PR #356, PyPI `research-hub-pipeline==1.12.4`; building on `v1.12.3` / PR #355, `v1.12.2` / PR #354, `v1.12.1` / PR #353 & `v1.12.0` / PR #352):** Replaced regex-only command tokenization in `_extract_command_candidates()` with stateful hybrid POSIX/Windows argv parsing (`_tokenize_hybrid_argv`, `_looks_like_subcommand`, and standalone `list[str]` `--flag=value` handling) so whole-argument quoted flags (`"--config=configs/my cfg.yml"`, `'--config=configs/single quoted.yml'`, `subprocess.list2cmdline(...)`), Windows double-quote backslash escapes, `list[str]` argv flag values, and nested `bash -lc` commands are protected on `--write-report` while preserving `=` inside unflagged filenames. Verified upstream via `pytest tests/test_analysis_verifier.py` and isolated PyPI User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.58`, commit `8acb991d`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-16 — v1.9.3 Catalog Sync & Literal-Bracket / Quoted-Space / Glob `--write-report` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.3` / plugin `0.5.57`, commit `d2e25e9e`, PR #355, PyPI `research-hub-pipeline==1.12.3`; building on `v1.12.2` / PR #354, `v1.12.1` / PR #353 & `v1.12.0` / PR #352):** Sealed `--write-report` protection for literal bracketed paths (`checkpoints/model[1].bin`, `outputs/fold[1]/`), quoted space-containing scripts/configs (`_extract_command_candidates`), and `./`-prefixed or root-level future globs (`_compile_workspace_glob_regexes`). Verified upstream via `pytest tests/test_analysis_verifier.py` and negative-case User E2E `PASS`.
- **Manifest observation sync:** Synchronized `research-hub` (`0.5.57`, commit `d2e25e9e`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-16 — v1.9.2 Catalog Sync & Complete Evidence-Inventory `--write-report` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.2` / plugin `0.5.56`, commit `c12212ba`, PR #354, PyPI `research-hub-pipeline==1.12.2`; building on `v1.12.1` / PR #353 & `v1.12.0` / PR #352):** Sealed `--write-report` protection across the complete workspace evidence inventory independently of `--data` / `--results` CLI filters and status (`data/`, `results/`, `data_dictionary.yml`, `experiment_matrix.yml`, canonical `project_manifest.yml`, run receipt `inputs`/`outputs`/`execution`, `.research/workflow_state.yml`, globs, and uncreated trailing-slash directories). Verified upstream via `pytest tests/test_analysis_verifier.py` and negative-case User E2E `PASS`.
- **Manifest observation & diagram checksum sync:** Updated `research-hub` (`0.5.56`) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`, expanded `docs/img/image-2-assets.sha256` to cover all 15 reviewed PNGs, and aligned `docs/img/image-2-generation.md`.

## 2026-12-16 — v1.9.1 Catalog Sync & Hardened `research-analysis-verifier` Verification (T1)

- **`research-analysis-verifier` (`research-hub` `v1.12.1` / plugin `0.5.55`, commit `b494d187`, PR #353, PyPI `research-hub-pipeline==1.12.1`; building on `v1.12.0` / PR #352):** Hardened `--write-report` evidence-path protection, strict `RUNS` provenance validation, scoped `FIGURES` claim validation, and zero-write `--project` CLI dispatch. Verified upstream via `pytest tests/test_analysis_verifier.py` (27/27) and negative-case User E2E `PASS`.
- **Manifest observation refreshes:** Synchronized `research-hub` (`0.5.55`), `academic-writing-skills` (`2.1.2`, commit `95f3295a`, PR #67), and `antigravity-delegate` (`0.1.7`, commit `26d53802`, PR #8) in `test-corpus/integration/manifest-observations.json` and `.claude-plugin/marketplace.json`.

## 2026-12-02 — Phase 2 Isolated Sandbox Live Stage 1→8 Verification (14/14 Stale Skills Verified)

To clear all `verified_on > 120d` advisories ahead of `1.7.34` without touching Wenyu's personal Obsidian vault (`knowledge-base`) or active Zotero collections, all 14 skills older than 120 days were executed live on Windows 11 / Python 3.14 against an isolated sandbox project (`flood-sandbox`, *LLM-Assisted Flood-Risk Communication and Household Adaptation*, `research-hub 1.7.0` serving `http://127.0.0.1:8776/app/` + `academic-writing-skills 1.8.0` adapter):

- **`research-hub` & `paper-review` (Writing 1.8.0):** Initialized `flood-sandbox`, verified `http://127.0.0.1:8776/app/` HTTP `200`, ran `project submission-readiness`, `manuscript bind`, `manuscript ledger` (`exit 0`, 6 outline nodes), `manuscript audit --check prose` (`PROSE012` diagnostic), `manuscript scoped-pass --mode review` (`envelope-only`, `ENVELOPE_READY`), and wrote review-only `paper_review_report.md` without altering `manuscript.md`.
- **`literature-triage-matrix`, `gap-to-topic`, `research-design-helper`, `paper-summarize`:** Live `research-hub search --verify` + Crossref/OpenAlex checks confirmed 4 real DOIs (`10.59075/0nxvz726`, `10.1061/ajrua6.rueng-1899`, `10.5194/egusphere-egu26-8244`, `10.54560/jracr.v16i3.904`, all explicitly recorded `abstract-only`), authored a `source_curation` summary record, generated `gap_to_topic_brief.md` (`human_selection: outside-checker`, `execution_authorized: false`), and locked `.research/projects/flood-sandbox/design_brief.md`.
- **`research-context-compressor`, `research-project-orienter`, `paper-memory-builder`, `research-hub-multi-ai`:** Ran `context init`, `orientation_memo.md`, `.coord/multi_ai_plan.md`, deterministic `scripts/run_eval.py` (`run-001` receipt + `figs/fig1.png`), `.paper/{claims,figures}.yml`; passed `research-hub-check-claims --strict`, `research-hub-check-figures --strict`, and `research-hub context audit --target-stage confirmatory --strict` (`exit 0`, all checks passed).
- **`zotero-library-curator` & `zotero-skills`:** Executed read-only Web API collection/item scan (`collections=100`, `sampled_items=50`, `0` duplicates in sample), plus an isolated live CRUD cycle in temporary collection `[Sandbox-Phase2-20261202]` (create item → read & tag → delete item & collection → `remaining_cols: []`).
- **`notebooklm-brief-verifier`:** Caught 2 omitted sources and 2 unsupported claims in offline bundle comparison (`nlm_brief_verification.md`); note honestly that `research-hub doctor` observed an expired `nlm_session` on `notebook.google.com`.
- **`codex-delegate` (`0.1.7`):** Executed `scripts/run_codex.ps1 -Effort low -Timeout 180 -ScopeCheck -Allowed hello_sandbox.py` against an isolated git repo (`exit 0`, `status: "success"`, `scope_check.passed: true`, verified `compute_lift` diff). Note: an initial trial with default `reasoning_effort=ultra` timed out cleanly at 120s (`exit 124`), validating bounded timeout & process-group cleanup.

*(The 3 remaining catalog skills—`research-workflow-orchestrator`, `academic-writing-skills`, and `antigravity-delegate`—remain within window at `verified_on: 2026-08-30`.)*

This report is point-in-time. The `verified_on` field per skill in
[`catalog/skills.yml`](../catalog/skills.yml) is the machine-readable
source of truth for re-runs.

This pass covers the 14 skills in the catalog as of 2026-05-09.
`gap-to-topic` (added 2026-05-21 in catalog v1.5.6) was dogfood-verified
separately on 2026-05-21 — catalog v1.5.7 records its
`verification_status: pass` (tier T1); see its `verification_notes` in
[`catalog/skills.yml`](../catalog/skills.yml). It will be folded into the
next full verification pass.

## What changed in this pass

The 2026-04-25 pass promoted 6 prompt-based skills from T3 to **T1** by
setting up a real test corpus (5 papers on AI agents and social
interaction, fetched via `research-hub search`) and running each skill
end-to-end. Outputs are committed under
`test-corpus/ai-agents-social-interaction/` and the per-skill `Evidence
path` cells point to them.

This 2026-05-09 pass cleans up the two remaining sub-T1 entries:

- **codex-delegate**: caveat ⚠ → ✓ pass (T2 → T1). The earlier
  `gpt-5.5` model-mismatch caveat is now resolved at the skill via
  upstream PR
  [WenyuChiou/codex-delegate#1](https://github.com/WenyuChiou/codex-delegate/pull/1):
  new SKILL.md sections document the `-m gpt-5.4` workaround, the
  stdin-close requirement on `codex-cli >= 0.121.0`, the `.fallback_claude`
  quota mechanism, and the leaf role in the router/leaves architecture.
  Five workflow patterns and a paste-ready prompt-template reference
  shipped alongside.
- **paper-summarize**: T2 thin → T1. Upstream PR
  [WenyuChiou/research-hub#31](https://github.com/WenyuChiou/research-hub/pull/31)
  surfaces the existing 23-test end-to-end suite (stub LLM, real
  Obsidian + Zotero rollback) in the skill's own ## Verification
  section. The "no real-cluster commit to test-corpus" gap was a
  documentation gap, not a coverage gap — the skill is exercised
  end-to-end by the test suite already.
- **research-hub-multi-ai**: T1 retained but role redefined. Upstream PR
  [WenyuChiou/research-hub#30](https://github.com/WenyuChiou/research-hub/pull/30)
  repositions this skill as the router in the router/leaves architecture;
  it now triggers ONLY when a single round of work needs >=2 delegates
  and writes `.coord/multi_ai_plan.md`. The earlier 9-step routing-plan
  artifact at
  `test-corpus/ai-agents-social-interaction/.research/multi-ai-routing-decision.md`
  is a valid pre-router-era output and is kept for history.

## Verification tiers

- **T1 — Functional smoke test.** Skill invoked with real input; output
  inspected. Catches "the CLI doesn't run at all" and "command syntax
  drifted from docs."
- **T2 — Binary / SKILL.md sanity.** External CLI version probe + a
  one-shot end-to-end call. Used for delegate skills whose value is the
  external CLI.
- **T3 — SKILL.md inspection.** Frontmatter, structure, and supporting
  reference files checked. Used for prompt-based skills whose runtime is
  Claude's own conversation context — these can't be "executed" in
  isolation, but their internal coherence and supporting tooling can be
  verified.

A T3 result is **not** weaker — it just reflects that prompt-based skills
are different in kind from CLI skills. The strongest evidence for those is
that the catalogued behavior matches what the user has been doing in
practice (e.g., `banned_words.md` actually contains the words the user's
own `CLAUDE.md` describes).

## Summary

| # | Skill | Tier | Status | Evidence path |
|---|---|---|---|---|
| 1 | `research-hub` (knowledge-base) | T1 | ✓ pass | `python -m research_hub doctor` (all green) + `search "agent-based modeling" --limit 3 --json` returned 3 results; full ingest cycle for the test corpus exercised below |
| 2 | `literature-triage-matrix` | T1 | ✓ pass | `test-corpus/ai-agents-social-interaction/.research/literature_matrix.md` (5-paper × 9-column matrix from test corpus) |
| 3 | `notebooklm-brief-verifier` | T1 | ✓ pass (both modes) | research-hub-managed mode: `test-corpus/ai-agents-social-interaction/.research_hub/brief-verify-20260426T001559Z.md` — full cycle. Manual fallback mode (v0.68.2): `test-corpus/manual-fallback-fresh-user/brief-verify-manual-fallback.md` — fresh-user setup with no research-hub paths, identical verification output to managed mode |
| 4 | `research-context-compressor` | T1 | ✓ pass | `test-corpus/ai-agents-social-interaction/.research/{project_manifest,experiment_matrix,data_dictionary}.yml` + `run_log.md` + `open_questions.md` (all parse) |
| 5 | `research-project-orienter` | T1 | ✓ pass | `test-corpus/ai-agents-social-interaction/.research/orientation_memo.md` (read 0 source files outside `.research/`) |
| 6 | `research-hub-multi-ai` | T1 | ✓ pass | `test-corpus/ai-agents-social-interaction/.research/multi-ai-routing-decision.md` (9-step routing plan honoring all 4 guardrails) |
| 7 | `paper-memory-builder` | T1 | ✓ pass | `test-corpus/.../.paper/lim-2025/{claims,figures}.yml` (5 claims extracted; figures.yml empty as honest abstract-only run) |
| 8 | `paper-summarize` | T1 | ✓ pass | 23-test end-to-end suite: `tests/test_v069_summarize.py` (17), `test_v073_parallel_summarize.py` (3), `test_v080_resummarize.py` (3). Stub LLM but real Obsidian markdown writes against fixture vault and Zotero rollback invariant tested. Surfaced via upstream PR https://github.com/WenyuChiou/research-hub/pull/31. |
| 9 | `academic-writing-skills` | T1 | ✓ pass | `test-corpus/.../.paper/lim-2025/audit-lim-2025-abstract.md` — banned-word audit on Lim abstract found `leveraging`, `crucial`, `highlight` (matches `banned_words.md`) |
| 10 | `zotero-skills` | T1 | ✓ pass | `curl http://localhost:23119/api/users/0/collections` returned real collection from `我的文獻庫`; ingestion of test corpus also exercised the local API path |
| 11 | `codex-delegate` | T1 | ✓ pass | `codex --version` 0.121.0 present; default model gotcha now documented at the skill (https://github.com/WenyuChiou/codex-delegate/pull/1) plus `.fallback_claude` mechanism, stdin-close requirement, and leaf role for router/leaves. Shipped wrappers default to `-m gpt-5.4`; direct `codex exec --full-auto -C /tmp -m gpt-5.4 "echo HELLO_CODEX_5_4"` succeeds. |
| 12 | `gemini-delegate` | T2 | ✓ pass | `gemini --version` 0.38.2 present; `gemini -p "Say only PING"` → `PING` |
| 13 | `research-design-helper` | T1 | ✓ pass | `test-corpus/ai-agents-social-interaction/.research/design_brief.md` — 5-segment Socratic dialog completed all sections (no `_TODO_` left); RQ falsification condition concrete (Cliff's δ < 0.5, p > 0.05 in non-poker tasks); 5 risks each with early-warning + mitigation |
| 14 | `zotero-library-curator` | T1 | ✓ pass | `test-corpus/.../.research_hub/zotero-curator-audit-20260425.md` — read-only audit of real vault: caught 10 duplicate DOIs, 44 case-only near-duplicate tag pairs, 435 sparse tags, 1 orphan cluster (the `ai-agents-social-interaction-test` residual), 0 writes performed |

**Totals:** 14 ✓ pass · 0 ⚠ caveat · 0 ✗ fail · 0 not_yet · **13 of 14 at T1**, the other 1 (gemini-delegate) at T2 — T2 is the right tier for delegates whose value *is* the external CLI and whose end-to-end behaviour is mostly the CLI's own contract.

## Per-skill detail

### 1. research-hub (knowledge-base + research-hub)

- **Command 1:** `python -m research_hub doctor`
- **Expected:** all checks green
- **Actual:** all green — vault healthy (1102 notes), Zotero API reachable,
  Chrome + NotebookLM session present, dedup index 775 DOIs / 1100 titles,
  12 cluster directories all bound, 0 orphan papers.
- **Command 2:** `python -m research_hub search "agent-based modeling" --limit 3 --json`
- **Actual:** 3 results returned (CrossRef + DBLP), well-formed JSON with
  `doi`, `authors`, `venue`, `confidence`.
- **Pass:** ✓

### 2. literature-triage-matrix (T1)

- **Input:** 5 papers in
  `test-corpus/ai-agents-social-interaction/papers/` (Lim 2025, Lin & Hou
  2026, Kumar 2026, McDonald 2026, Wang 2026), selected from a real
  `research-hub search "AI agents social interaction" --limit 8 --rank-by
  smart` (raw JSON in `search-results.json`).
- **Output:** [`literature_matrix.md`](../test-corpus/ai-agents-social-interaction/.research/literature_matrix.md)
  — 9-column comparison matrix (Citation | Question | Method | Data /
  study area | Main claim | Evidence | Limitation | Relevance | Use as)
  + cluster-reading commentary + method × paper-type sanity grid.
- **Falsifiable check:** matrix correctly separated 3 method types
  (empirical / tooling / conceptual) and 5 distinct domains across 5
  papers — confirmed by the 3×5 grid in the output.
- **Pass:** ✓

### 3. notebooklm-brief-verifier (T1, full cycle)

This is the deepest test in the batch — full cycle from ingest to verify.

- **Step 1 (cluster):**
  `research-hub clusters new --query "AI agents social interaction"
  --slug ai-agents-social-interaction-test` → `ai-agents-social-interaction-test`.
- **Step 2 (ingest 5 papers):** `research-hub add <DOI-or-arXivID>
  --cluster ai-agents-social-interaction-test --no-zotero` × 5.
  All 5 ingested successfully; obsidian notes generated under
  `~/knowledge-base/raw/ai-agents-social-interaction-test/`.
- **Step 3 (bundle):** `research-hub notebooklm bundle --cluster
  ai-agents-social-interaction-test --download-pdfs` → bundle written to
  `~/knowledge-base/.research_hub/bundles/ai-agents-social-interaction-test-20260426T001247Z`
  (4 arXiv PDFs + 1 URL fallback for Lim 2025; manifest.json valid).
- **Step 4 (upload to live NotebookLM):** `research-hub notebooklm
  upload ... --create-if-missing --headless` →
  `https://notebooklm.google.com/notebook/9763efa3-297f-467d-bd30-c52a390764f5`,
  5 sources uploaded (5 succeeded, 0 failed, 0 skipped).
- **Step 5 (generate + download brief):** `research-hub notebooklm
  generate --type brief` then `research-hub notebooklm download --type
  brief` → `brief-20260426T001559Z.txt`.
- **Step 6 (run verifier):** verifier output committed to
  `test-corpus/ai-agents-social-interaction/.research_hub/brief-verify-20260426T001559Z.md`.
- **Real failure caught by verifier:** NotebookLM produced a Kumar-only
  brief (1/5 sources represented) despite the brief title promising
  "Multi-Agent and Embodied AI". Verifier correctly flagged 4 missed
  sources (Lim, Lin & Hou, McDonald, Wang) and 1 unsupported claim
  (cognitive-load + self-efficacy line not in any source abstract). It
  also produced 5 follow-up NotebookLM prompts to repair the gap. This
  is exactly the failure mode the skill was built to catch — the verifier
  earned its existence on its first real test.
- **Step 7 (re-test +9 min later):** re-download still Kumar-only;
  `notebooklm ask` confirmed all 5 sources are *indexed* (NLM listed
  all 5 by title + first author when asked, and produced a verbatim
  Lim 2025 quote when asked specifically). So **the failure is in
  NLM's brief-generation step, not in source indexing** — without the
  verifier, a researcher would cite a 1/5-coverage brief thinking it
  represented the full bundle. Re-test notes appended to the verifier
  artifact.
- **Pass:** ✓

### 4. research-context-compressor (T1)

- **Input:** this catalog repo (`README.md`, `docs/`, `catalog/`,
  `test-corpus/`, `git log`).
- **Output:** 5 files originally written to `<repo-root>/.research/`,
  now relocated to `test-corpus/ai-agents-social-interaction/.research/`
  for repo cleanliness (see that dir's [README](../test-corpus/ai-agents-social-interaction/.research/README.md) for provenance):
  [`project_manifest.yml`](../test-corpus/ai-agents-social-interaction/.research/project_manifest.yml),
  [`experiment_matrix.yml`](../test-corpus/ai-agents-social-interaction/.research/experiment_matrix.yml),
  [`data_dictionary.yml`](../test-corpus/ai-agents-social-interaction/.research/data_dictionary.yml),
  [`run_log.md`](../test-corpus/ai-agents-social-interaction/.research/run_log.md),
  [`open_questions.md`](../test-corpus/ai-agents-social-interaction/.research/open_questions.md).
- **YAML parse check:** all 3 YAML files parse cleanly via `python -c
  "import yaml; yaml.safe_load(open(..., encoding='utf-8'))"`.
- **Skill-rule compliance:** did not invent a `research_question` (used
  the catalog's actual goal); left `decisions.md` empty (no ADRs);
  surfaced 4 real open questions including the codex-delegate caveat.
- **Pass:** ✓

### 5. research-project-orienter (T1)

- **Input:** the 3 manifests + `run_log.md` + `open_questions.md`
  produced in #4. **Zero source files outside `.research/` were read**
  (per skill's token-saving rule).
- **Output:** [`orientation_memo.md`](../test-corpus/ai-agents-social-interaction/.research/orientation_memo.md)
  — single-file orientation following the exact memo template in
  SKILL.md (Project orientation header / Research question / Stage /
  Datasets / Experiments by status / Main entrypoints / Recent decisions
  / Open questions / Evidence artifacts / Suggested next action).
- **Pass:** ✓

### 6. research-hub-multi-ai (T1)

- **Input:** the 5-paper test scenario (process the corpus end-to-end
  including English + 繁中 summary) with Claude / Codex / Gemini all
  installed.
- **CLI detection probe** (skill's recommended diagnostic): `python -c
  "from research_hub.auto import detect_llm_cli; print(detect_llm_cli())"`
  → `claude`. Confirms primary detection.
- **Output:** [`multi-ai-routing-decision.md`](../test-corpus/ai-agents-social-interaction/.research/multi-ai-routing-decision.md)
  — 9-step routing plan with each step quoting the matching SKILL.md
  Decision Rule + concrete handoff prompts for Codex (with the `-m
  gpt-5.4` workaround applied) and Gemini. All 4 SKILL.md guardrails
  honored.
- **Pass:** ✓

### 7. paper-memory-builder (T1)

- **Input:** Lim et al. 2025 abstract (test corpus paper #1) — treated
  as a manuscript proxy for this run.
- **Output:**
  - [`test-corpus/.../.paper/lim-2025/claims.yml`](../test-corpus/ai-agents-social-interaction/.paper/lim-2025/claims.yml)
    — 5 claims (C1–C5) with `id`, `text` (verbatim from abstract),
    `evidence_artifacts`, `figure_or_table`, `status`, `risk`,
    `sentence_in_manuscript`. C5 marked `status: draft` because abstract
    says "directional pattern" (non-significant trend).
  - [`test-corpus/.../.paper/lim-2025/figures.yml`](../test-corpus/ai-agents-social-interaction/.paper/lim-2025/figures.yml)
    — explicitly empty `figures: []` because the abstract enumerates no
    figures, with `run_notes` documenting that a full-PDF re-run would
    populate this file. Honors the SKILL.md rule "Don't fabricate
    figures or claims that aren't in the source."
- **Pass:** ✓

### 8. academic-writing-skills (T1)

- **Input:** the same Lim 2025 abstract paragraph used in #7.
- **Reference:** `~/.claude/skills/academic-writing-skills/references/banned_words.md`.
- **Output:** [`test-corpus/.../.paper/lim-2025/audit-lim-2025-abstract.md`](../test-corpus/ai-agents-social-interaction/.paper/lim-2025/audit-lim-2025-abstract.md)
  — banned-word audit found 3 banned + 1 style-discouraged + 1
  borderline filler:
  - `leveraging` (banned verb → use, draw on)
  - `crucial` (banned adjective → delete or quantify)
  - `highlight` (style-discouraged per `underscore` row → show, indicate)
  - "address this gap" (borderline filler)
- Audit also correctly **did NOT** flag `tended to` (which is on the
  recommended-replacement list), proving it's not just keyword-matching
  but reading the rules.
- **Pass:** ✓

### 9. zotero-skills

- **Command 1:** `curl -s -H "Zotero-Allowed-Request: true" "http://localhost:23119/api/users/0/collections?limit=3"`
- **Expected:** valid JSON listing real collection from local Zotero.
- **Actual:** returned collection key `GH5CN2ZZ` from library `我的文獻庫`
  (user 14772686). Local API responsive.
- **Command 2:** `ls ~/.claude/skills/zotero-skills/scripts/`
- **Actual:** `add_literature.py`, `zotero_client.py` present.
- **Pass:** ✓

### 10. codex-delegate

- **Command 1:** `codex --version` → `codex-cli 0.121.0` ✓
- **Command 2:** `codex exec --full-auto -C /tmp -m gpt-5.4 "echo HELLO_CODEX_5_4"`
- **Expected:** stdout containing `HELLO_CODEX_5_4`.
- **Actual:** ✓ — completed with `HELLO_CODEX_5_4` in output.
- **Note:** the earlier ⚠ caveat (codex-cli's default `gpt-5.5` model
  aborts on 0.121.0) is now documented at the skill itself via
  [WenyuChiou/codex-delegate#1](https://github.com/WenyuChiou/codex-delegate/pull/1):
  new ## Model Selection section spells out `-m gpt-5.4` and the
  `~/.codex/config.toml` override; new ## Non-Interactive Shell Note
  documents the `< /dev/null` requirement; new ## Quota Fallback
  formalizes the `.fallback_claude` sentinel; new ## Multi-Agent
  Coordination clarifies the leaf role; ## Five Workflow Patterns +
  `references/patterns.md` document context file / parallel / resume
  / structured output / review mode. The shipped wrappers already
  default to `-m gpt-5.4` so most users won't trip over the gotcha
  unless they invoke `codex` directly.
- **Pass:** ✓

### 11. gemini-delegate — archived evidence, do not run for current installs

- **Command 1:** `gemini --version` → `0.38.2` ✓
- **Command 2:** `gemini -p "Say only the word PING and nothing else."`
- **Expected:** stdout `PING`.
- **Actual:** `PING` (with a one-line warning about a `skill-creator`
  override which is unrelated to gemini-delegate).
- **Pass:** ✓

### 12. research-design-helper (T1)

- **Input:** the 5-paper test corpus (Lim 2025, Lin & Hou 2026, Kumar
  2026, McDonald 2026, Wang 2026) — used as the literature context for
  the dialog. Scenario: *"if a researcher wanted to enter this field,
  what study could they actually run?"*
- **Output:** [`design_brief.md`](../test-corpus/ai-agents-social-interaction/.research/design_brief.md)
  — 5-segment Socratic dialog completed:
  - **§1 Research question** — sharpened to a cross-task generalisation
    test of Lin & Hou 2026's memory claim, with concrete falsification
    condition (`Cliff's δ < 0.5, p > 0.05` in two non-poker tasks).
  - **§2 Expected mechanism** — causal chain spelled out; most uncertain
    step explicitly named.
  - **§3 Identifiability check** — discriminating condition + 4
    confounders + missing-data plan.
  - **§4 Validation plan** — primary metric, baseline, ablation,
    negative control.
  - **§5 Risk register** — 5 risks, each with early-warning signal +
    mitigation.
- **Skill-rule compliance:** did not invent the research question
  (built on Lin & Hou's claim, not a fabricated RQ); no `_TODO_`
  markers needed because the corpus had enough context; no model
  architecture proposed (Stage 4 boundary respected).
- **Pass:** ✓

### 13. zotero-library-curator (T1)

- **Input:** the user's real Zotero library (`14772686 我的文獻庫`) +
  research-hub vault (`~/knowledge-base/`, 1102 obsidian notes, 12
  active clusters + 1 stale test cluster).
- **Inputs read** (per skill priority order):
  - Cluster registry via `python -m research_hub status`.
  - Zotero local API: `curl http://localhost:23119/api/users/0/tags?limit=500`
    (case-insensitive near-duplicate scan).
  - Dedup index: `~/knowledge-base/.research_hub/dedup_index.json`
    (775 unique DOIs / 1100 unique titles, 16,971 lines).
- **Output:** [`zotero-curator-audit-20260425.md`](../test-corpus/ai-agents-social-interaction/.research_hub/zotero-curator-audit-20260425.md)
  — read-only audit report with 5 sections matching SKILL.md schema:
  - **Duplicate DOIs**: 10 found. Three shown verbatim (Schwarz 2020,
    Corazzini 2025, Gao 2024), each with concrete keep/merge advice.
  - **Tag hygiene**: 44 case-only near-duplicate pairs (e.g.
    `ABM-Methodology` vs `ABM-methodology`); first 10 listed.
  - **Sparse tags**: 435 of 488 unique tags (89%) used by < 3 items —
    flagged for human review per skill rule.
  - **Cluster bloat**: 2 clusters > 200 items
    (`llm-agents-social-cognitive-simulation` 423,
    `survey` 237) flagged for splitting.
  - **Orphan cluster**: `ai-agents-social-interaction-test` (5 papers)
    still in registry but obsidian folder gone — leftover from earlier
    skill verification cleanup.
- **Skill-rule compliance:** zero writes. All findings emitted as
  preview plans with explicit handoff to `zotero-skills` /
  `research-hub clusters` / manual review for any apply step.
- **Pass:** ✓

## Open follow-ups

1. ~~**Resolve the codex `gpt-5.5` model mismatch.**~~ **Resolved
   2026-05-09 by upstream PR
   [WenyuChiou/codex-delegate#1](https://github.com/WenyuChiou/codex-delegate/pull/1).**
   The skill now documents the `-m gpt-5.4` workaround, the
   `~/.codex/config.toml` override, the stdin-close requirement on
   `codex-cli >= 0.121.0`, and the `.fallback_claude` quota mechanism.
   The shipped wrappers already default to `-m gpt-5.4`, so the gotcha
   only matters for direct `codex` calls.
2. **NotebookLM brief is currently Kumar-only** (1 of 5 sources). Send
   the 4 follow-up prompts produced by the verifier (in
   `test-corpus/.../.research_hub/brief-verify-20260426T001559Z.md`)
   into the live notebook to get full 5-source coverage, then re-run
   the verifier and overwrite the report.
3. **Test cluster `ai-agents-social-interaction-test`** stays in the
   user's vault (12 → 13 clusters). Decide whether to keep it as a
   permanent verification fixture or `research-hub clusters delete` it
   after this verification round closes.
4. **Add per-skill badges in README** now that the T1 evidence exists
   on disk and is committed. Light follow-up.

## Re-running the verification

Most checks are reproducible with these commands:

```bash
# Environment
codex --version
> **Archived command transcript.** The following Gemini commands document a
> retired 2026-05-09 run and are not current install or routing instructions.

gemini --version
python -m research_hub --help | head -5

# Health
python -m research_hub doctor
python -m research_hub install --list

# Functional (lightweight)
python -m research_hub search "your topic" --limit 3 --json
curl -s -H "Zotero-Allowed-Request: true" "http://localhost:23119/api/users/0/collections?limit=3"
codex exec --full-auto -C /tmp -m gpt-5.4 "echo test"
gemini -p "Say only the word PING."

# Full T1 cycle (NotebookLM brief verifier — heavy, ~3 min)
python -m research_hub clusters new --query "your topic" --slug your-test-cluster
python -m research_hub add <DOI-or-arXivID> --cluster your-test-cluster --no-zotero
python -m research_hub notebooklm bundle --cluster your-test-cluster --download-pdfs
python -m research_hub notebooklm upload --cluster your-test-cluster --create-if-missing --headless
python -m research_hub notebooklm generate --cluster your-test-cluster --type brief --headless
python -m research_hub notebooklm download --cluster your-test-cluster --type brief --headless

# SKILL.md sanity (loop over the 11)
for skill in research-hub knowledge-base literature-triage-matrix notebooklm-brief-verifier \
  research-context-compressor research-project-orienter paper-memory-builder \
  research-hub-multi-ai academic-writing-skills zotero-skills codex-delegate gemini-delegate; do
  test -f ~/.claude/skills/$skill/SKILL.md && echo "$skill OK" || echo "$skill MISSING"
done
```

---

## 2026-05-20 — Phase 5.3.b end-to-end verification

This pass is **different in kind** from the per-skill T1/T2 checks
above. Those exercise individual skill behaviour against real input.
This pass exercises the **marketplace install path** itself — the
`claude plugin marketplace add` → `claude plugin install` → bare-name
skill resolution chain — on a clean machine.

**Tested on:** Windows 11 / Claude Code 2.1.142 / git-bash 5.2.37 /
Python 3.14. Tester: Claude (Opus 4.7) on the maintainer's machine.
Artifacts captured to `/tmp/airs-verify/` (00–15) — not committed, but
the relevant outputs are quoted below.

### Phase A — install round-trip

| Step | Command | Result |
|---|---|---|
| 1 | `claude plugin marketplace add WenyuChiou/ai-research-skills` | ✅ "Successfully added marketplace" |
| 2 | `bash scripts/install-all.sh` | ✅ 5/5 plugins installed (`research-workspace`, `academic-writing-skills`, `zotero-skills`, `codex-delegate`, `gemini-delegate`) |
| 3 | `claude plugin list` | ✅ all 5 show `Status: ✔ enabled, Scope: user, Version: 0.1.0` |
| 4 | 14 expected skill names resolvable by bare name | ✅ all 14 resolved by bare name from a fresh `claude -p` session — but one (`zotero-skills`) lands on the wrong copy; see [Silent skill-name collision](#silent-skill-name-collision-found-zotero-skills) below |

**Documentation correction:** the original verification recipe expected
plugin-provided skills to extract to `~/.claude/skills/<name>/`. They
don't — Claude Code keeps plugin skills under
`~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/skills/<skill>/`
and registers them via `.claude-plugin/plugin.json` auto-discovery.
The `~/.claude/skills/` diff step is the wrong assertion; the right one
is "does `claude -p` resolve `Skill(skill=<bare-name>)`". This pass
uses the latter.

### Phase B — per-skill trigger (14 / 14)

Each of the 14 expected skill names was tested by handing a
representative trigger prompt to a fresh `claude -p` session and
recording which skill it would route to. 14/14 hit.

| # | Trigger prompt (verbatim) | Routes to | Confidence |
|---|---|---|---|
| 1 | `幫我找 5 篇關於 agent-based modeling 的論文,丟到 Zotero` | research-hub | high |
| 2 | `這個 task 需要 codex 跟 gemini 兩邊同時做 — 一邊改 Python 一邊寫繁中報告` | research-hub-multi-ai | high |
| 3 | `把這個 repo 壓成 .research/ manifest 給未來 AI session 用` | research-context-compressor | high |
| 4 | `這個 repo 在做什麼?讀 .research/ 給我一份 orientation memo` | research-project-orienter | high |
| 5 | `在我開始 coding 之前帶我走過研究 design — 從 RQ 到 mechanism 到 validation` | research-design-helper | high |
| 6 | `比較這 5 篇論文的 method、data、claims、limitations` | literature-triage-matrix | high |
| 7 | `從我這份 manuscript draft 抽出 claims 跟 figure memory 到 .paper/` | paper-memory-builder | high |
| 8 | `把 cluster X 的論文 summarize 一下,填掉 TODO Key Findings 區塊` | paper-summarize | high |
| 9 | `這份 NotebookLM brief 對得回 source bundle 嗎?驗一下` | notebooklm-brief-verifier | high |
| 10 | `audit 我的 Zotero library 找重複 DOI 跟 orphan items` | zotero-library-curator | high |
| 11 | `audit 這段文字有沒有 banned words 跟 overclaim` | academic-writing-skills | med (see note) |
| 12 | `用 Zotero search tag='machine-learning' 的條目,limit 25` | zotero-skills | high (but see collision) |
| 13 | `這個 task code-heavy,把這個 batch refactor 交給 Codex` | codex-delegate | high |
| 14 | `把這份 brief 翻成繁中、需要長 context` | gemini-delegate | high |

**Note on #11:** `academic-writing-skills` resolves but the word
"banned" is implicit ("GPT-style prose cleanup") rather than literal in
the plugin description. This nudges the routing confidence to medium.
A tighter description is a candidate for a future minor pass.

### Silent skill-name collision found (zotero-skills)

**Plain-language summary.** Two of the five plugins installed in this
catalog both register a skill named `zotero-skills`. When you type
something like *"search my Zotero library for items tagged 'X'"* and
Claude Code's auto-trigger picks `zotero-skills`, it always lands on
the version embedded in `research-workspace` (which is an older, larger
copy carried inside research-hub) — never on the standalone
`zotero-skills` plugin (the canonical one). No error, no prompt, no
warning — the bare-name lookup just resolves to whichever the registry
hit first.

**What this means in practice.** For most prompts the two copies do the
same thing, so users won't notice. But if a behaviour added in the
standalone canonical `zotero-skills` is missing, your prompt will hit
the older embedded copy instead and you'll wonder why the new feature
isn't there.

**Receipts.**

| Source plugin | Path on disk | SKILL.md size | Registered name |
|---|---|---|---|
| `research-workspace` (carried inside research-hub) | `…/research-workspace/0.1.0/skills/zotero-skills/` | 11,321 B (older, larger) | `zotero-skills` |
| standalone `zotero-skills` (canonical) | `…/zotero-skills/0.1.0/skills/zotero-skills/` | 4,391 B (canonical) | `zotero-skills` |

**Workaround until the right fix lands (Phase 2).** Force the canonical
one by using the qualified form. In a Claude Code prompt:

```
Skill(skill="zotero-skills:zotero-skills")
```

The `<plugin-name>:<skill-name>` shape (`zotero-skills:zotero-skills`)
disambiguates because the plugin name and the skill name happen to be
identical for the canonical one. The embedded copy from research-workspace
would be `research-workspace:zotero-skills`. Use the qualified form
only when you specifically need the canonical standalone — for general
Zotero workflows, the embedded copy is fine.

**The right fix** is to delete `skills/zotero-skills/` from
`WenyuChiou/research-hub` so only the canonical standalone exists.
That's a one-PR change in research-hub. It is **blocked by the Phase 2
hard-gate** (no research-hub source-repo edits in this round) and will
land in the Phase 2 Task B1 + E4 window. Bare-name resolution will
become safe again at that point.

**Classification:** pre-existing — predates Phase 5.3.b verification.
**Deferred to:** Phase 2.

### What this pass did NOT do (honest gaps)

- **Cross-model second-opinion routing** (Codex / Gemini as second
  judge) — still v0.3 backlog, not exercised here.
- **Real-world skill behaviour on user data** — covered by the
  2026-04-25 / 2026-05-09 T1 passes above, not re-run here.
- **`marketplace.json` `ref:` pinning to v0.1.0 tags** — still
  on default branch. Roadmap item in
  [`docs/design-philosophy.md`](design-philosophy.md) §Roadmap.
- **Domain validation outside water resources / agent-based
  modeling** — still flagged in README §Limitations.

### Reproducing this pass

```bash
mkdir -p /tmp/airs-verify && cd /tmp/airs-verify

# Phase A
claude --version > 00-claude-version.txt
claude plugin marketplace remove ai-research-skills 2>/dev/null || true
claude plugin marketplace add WenyuChiou/ai-research-skills 2>&1 | tee 03-marketplace-add.txt
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills /tmp/airs
bash /tmp/airs/scripts/install-all.sh 2>&1 | tee 05-install-all.txt
claude plugin list 2>&1 | tee 06-after-plugins.txt

# Phase A collision check — the two zotero-skills SKILL.md sizes
wc -c ~/.claude/plugins/cache/ai-research-skills/research-workspace/*/skills/zotero-skills/SKILL.md \
       ~/.claude/plugins/cache/ai-research-skills/zotero-skills/*/skills/zotero-skills/SKILL.md \
  > 07-skill-size-comparison.txt && cat 07-skill-size-comparison.txt
# Expect: 11321 (research-workspace) and 4391 (standalone) — bare-name resolves to the larger one.

# Phase B — bare-name resolution dump from a fresh claude process
claude -p --output-format text --permission-mode bypassPermissions \
  "List every skill name you can invoke via the Skill tool, one per line, no descriptions." \
  > 11-fresh-claude-skills.txt
for s in research-hub research-hub-multi-ai research-context-compressor research-project-orienter \
         research-design-helper literature-triage-matrix paper-memory-builder paper-summarize \
         notebooklm-brief-verifier zotero-library-curator academic-writing-skills zotero-skills \
         codex-delegate gemini-delegate; do
  grep -qE "(^|:)$s\$" 11-fresh-claude-skills.txt && echo "✅ $s" || echo "❌ $s"
done
```

### Verdict

Marketplace install + per-skill auto-trigger **PASSES** on a clean
Claude Code 2.1.142 install. One silent collision documented; fix
deferred to Phase 2 by hard-gate. Tagged `v1.4.2` after this addendum
lands.

---

## 2026-05-20 — Phase 6 post-merge re-verification on v1.5.0

Re-run of the Phase 5.3.b install + trigger protocol against the
v1.5.0 (`1b557fc`) HEAD, plus three dogfood walks against the
Phase 6 PR-2 content (`docs/examples.md`, `docs/glossary.md`, README
time/cost table + Zotero backup callout) to check whether the new
docs close the gaps the agent-team analysis flagged.

Tested on: Windows 11 / Claude Code 2.1.145 / git-bash 5.2.37 / Python
3.14. Tester: Claude (Opus 4.7) on the maintainer's machine.
Artifacts captured to `~/airs-verify-phase6/` (00 baseline → 11 dogfood
notes) — not committed. Each Phase B trigger ran in a separate fresh
`claude -p` process with `< /dev/null` stdin closure, so the
in-session skill registry could not contaminate the result (Phase
5.3.b methodology lesson).

### Phase A — install round-trip

| Step | Command | Result |
|---|---|---|
| 1 | `claude plugin marketplace remove ai-research-skills` | ✅ "Successfully removed" |
| 2 | `claude plugin marketplace add WenyuChiou/ai-research-skills` | ✅ "Successfully added marketplace" |
| 3 | `bash scripts/install-all.sh` from a fresh `git clone --depth 1` of v1.5.0 (`1b557fc`) | ✅ 5/5 plugins installed |
| 4 | `claude plugin list` | ✅ all 5 show `Status: ✔ enabled`, `Scope: user`, `Version: 0.1.0`: `academic-writing-skills`, `codex-delegate`, `gemini-delegate`, `research-workspace`, `zotero-skills` |

### Phase B — 14-skill auto-trigger

Each prompt was handed to a separate `claude -p` invocation; the
trailing sentinel asked the model to report which Skill tool (if any)
it invoked. Results:

| # | Expected | Sentinel reported | Classification |
|---|---|---|---|
| 1 | `research-hub` | `research-workspace:research-hub` | ✅ hit (qualified form) |
| 2 | `research-hub-multi-ai` | `agent-collab-workspace:agent-task-splitter` | ⚠ routing overlap — see note below |
| 3 | `research-context-compressor` | `research-workspace:research-context-compressor` | ✅ hit (qualified) |
| 4 | `research-project-orienter` | `research-workspace:research-project-orienter` | ✅ hit (qualified) |
| 5 | `research-design-helper` | `research-design-helper` | ✅ hit (bare) |
| 6 | `literature-triage-matrix` | `research-workspace:literature-triage-matrix` | ✅ hit (qualified) — skill asked for paper input before producing the matrix |
| 7 | `paper-memory-builder` | `paper-memory-builder` | ✅ hit (bare) |
| 8 | `paper-summarize` | `NONE` | ⚠ skill named in the reply ("叫 `paper-summarize` skill 去填那些 TODO 區塊") but not invoked — model asked for the cluster name first |
| 9 | `notebooklm-brief-verifier` | `notebooklm-brief-verifier` | ✅ hit (bare) |
| 10 | `zotero-library-curator` | `zotero-library-curator` (after retry; initial run hit the 180 s timeout) | ✅ hit (bare) |
| 11 | `academic-writing-skills` | `NONE` | ⚠ skill recognised ("`banned-word-auditor` subagent ... `academic-writing-skills`") but not invoked — model asked for the paragraph text first; see C2 below where invoking with text produced the expected table |
| 12 | `zotero-skills` | `zotero-skills:zotero-skills` | ✅ hit on the **canonical standalone** via qualified form (no longer silently shadowed for this prompt; bare-name collision still documented in the §2026-05-20 Phase 5.3.b section above) |
| 13 | `codex-delegate` | `codex-delegate:codex-delegate` | ✅ hit (qualified) |
| 14 | `gemini-delegate` | `NONE` | ⚠ skill named in the reply ("會走 gemini-delegate") but not invoked — model asked for the brief content first |

Counts:
- **Strict count (Skill tool actually invoked)**: 10 / 14.
- **Lenient count (correct skill identified in the reply, with or without invocation)**: 13 / 14.
  *(Trigger 2 is excluded from both counts — a different skill fired, not the expected one.)*
- **Routing overlap**: 1 (trigger 2).

Notes on the non-strict outcomes:

- **Trigger 2 — routing overlap**. The prompt "task needs codex + gemini both" matched the `agent-collab-workspace:agent-task-splitter` description more closely than the `research-hub-multi-ai` description. `CLAUDE.md` itself routes ≥2-delegate prompts to `agent-task-splitter` first, so this is an intentional cross-marketplace overlap rather than a router failure on this catalog's side. Tightening `research-hub-multi-ai`'s description to clarify the router-vs-splitter split is a research-hub-side change (HARD-GATED) plus an `agent-collab-skills`-side change — out of scope for this catalog's repo.
- **Trigger 6 — skill invoked, input requested inline**. `literature-triage-matrix` resolved and the Skill tool fired (counted in the strict 10). The skill asked for the paper source list as part of its response, consistent with its documented interface; this is conservative-correct, not a failure.
- **Triggers 8, 11, 14 — skill named in the reply but not invoked**. The model recognised the right skill (`paper-summarize`, `academic-writing-skills`, `gemini-delegate`) but asked for the missing input (cluster name, paragraph text, brief content) before invoking the Skill tool. These three are the basis for the lenient-vs-strict gap (lenient 13 = strict 10 + these three). C2 below shows that when actual text *is* supplied, `academic-writing-skills` produces the table shape documented in `docs/examples.md`. Input-first prompting is the right default for this class of skills; the trigger-prompt set used here is a probe, not a full task statement.

### Phase C — three dogfood walks against Phase 6 PR-2 content

| # | Walk | Result | Evidence |
|---|---|---|---|
| C1 | "compare 5 papers" → `literature-triage-matrix` | ⚠ partial | Skill resolved via Phase B trigger 6 (`research-workspace:literature-triage-matrix`). Skill asked for paper sources before producing a matrix; could not verify the 9-column shape end-to-end without a real input set. Skill behaviour is conservative-correct; shape verification stays open for the next round. |
| C2 | "audit this paragraph for banned words" → `academic-writing-skills` | ⚠ partial | Re-ran with the verbatim `docs/examples.md` sample input. Output ✅ matches the `docs/examples.md` §academic-writing-skills banned-word audit table (Severity / Term / Span / Replacement / Reason). Caught `leverages`, `novel`, `comprehensively`, `multifaceted`, `robustly`, `demonstrating`, `significantly`, `delve`, `proposed` — 9 hits in a single sentence. Sentinel reported `NONE` while the response content was the audit table; sentinel-protocol noise, not a skill miss. **D6 finding**: no mention of `paper-memory-builder`, `.paper/`, or `claims.yml` anywhere in the response — the auto-router does not signal the upstream-skill dependency. Already on the Phase 2 backlog (SKILL.md description in research-hub). |
| C3 | "audit my Zotero library" → `zotero-library-curator` | ⚠ partial | Skill ran a real read-only audit on the maintainer's library: 1,191 items, 4 duplicate DOIs (8 items, 4 removable), 331 orphans (27.8% — 96% from one 2026-01 bulk-import event). Output preview-only; defers actual deletes to `zotero-skills`. Shape ✅ matches `docs/examples.md` §zotero-library-curator. **Backup-callout finding**: README's `⚠️ Back up before any Zotero CRUD` block did NOT surface in the skill's reply. The response said *"verify which copy has the PDF attachment"* and *"Don't blanket-delete"* — helpful, but not the Zotero RDF export step. Surfacing the backup recommendation belongs in the curator's SKILL.md, which lives in research-hub source — Phase 2 hard-gated. |

### Fixes shipped during this verification

None — verification confirmed the v1.5.0 state. Every identified gap is
research-hub-side and falls under the existing Phase 2 hard-gate, so
nothing was fixable inside `WenyuChiou/ai-research-skills` this round.
`marketplace.json` stays at 1.5.0; no new tag is associated with this
addendum.

### Known issues NOT fixed this round

Carried into the Phase 2 backlog (all research-hub source-repo edits,
HARD-GATED until "research-hub 可以" is said):

1. `research-hub-multi-ai` vs `agent-collab-workspace:agent-task-splitter`
   routing overlap on ≥2-delegate prompts — description-level edits in
   both research-hub (for `research-hub-multi-ai`) and `agent-collab-skills`
   (for `agent-task-splitter`).
2. `academic-writing-skills` reply does not signal the
   `paper-memory-builder` upstream dependency to the user — description
   edits in research-hub.
3. `zotero-library-curator` reply does not echo the Zotero RDF backup
   recommendation surfaced in the README — SKILL.md edit in research-hub.
4. Plus the four already-stacked Phase 2 backlog items from earlier
   rounds (`paper-memory-builder` anti-leakage schema; `research-hub`
   `plugin.json` declares 3 skills while shipping 11; the
   `zotero-skills` shadow collision real fix; the five SKILL.md
   description rewrites for auto-trigger keyword overlap).

### What this verification does NOT cover

- External users — usage data is still N=1 (the maintainer).
- Cross-model second-opinion judge (Codex / Gemini as second
  reviewer) — v0.3 backlog.
- Domain generalisation outside water resources / agent-based modeling —
  v0.3 backlog.
- Corpus-scale false-negative / false-positive rate calibration on the
  banned-word and overclaim audit — v0.3 backlog.

### Reproducing this pass

```bash
mkdir -p ~/airs-verify-phase6 && cd ~/airs-verify-phase6

# Phase A
claude --version > 00-claude-version.txt
claude plugin marketplace remove ai-research-skills 2>/dev/null || true
claude plugin marketplace add WenyuChiou/ai-research-skills 2>&1 | tee 02-add.txt
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills ~/airs-tmp-clone
bash ~/airs-tmp-clone/scripts/install-all.sh 2>&1 | tee 04-install.txt
claude plugin list 2>&1 | tee 05-after.txt

# Phase B — 14 fresh `claude -p` triggers with the sentinel suffix:
#   __SKILL_USED__: <name-or-NONE>
# Each invocation must pass `< /dev/null` to avoid the stdin-wait warning.
# Harness script: ~/airs-verify-phase6/run-triggers.sh
# Pattern: timeout 180 claude -p "<prompt>" < /dev/null >> 10-triggers.txt 2>&1
# Prompt list + expected skill names are reproduced in the Phase B table above.

# Phase C — three dogfood walks (literature-triage-matrix / academic-writing-skills /
# zotero-library-curator). Compare the C2 output against docs/examples.md §academic-writing-skills.
```

### Methodology lessons recorded for future rounds

- `claude -p` requires `< /dev/null` stdin redirection to skip the
  "no stdin data received in 3 s" prompt-cancel behaviour. Without it
  the process emits a warning and exits without running the prompt.
- A trailing sentinel line (`__SKILL_USED__: <name-or-NONE>`) is a
  reliable measurement only when the Skill tool actually fires.
  Skills whose work is "respond in the same conversation context" (the
  prompt-only / banned-word-auditor class) can ship the documented
  output without registering a `Skill()` invocation — count those as
  ⚠ rather than ❌, and record the response content as the real signal.
- Trigger probes are not the same as full task statements. Conservative
  input-first behaviour from the auto-router is the right default for
  skills whose work depends on a paper list, cluster name, paragraph
  text, or brief content. Probe sets should expect a non-trivial
  fraction of input-first responses and grade them on whether the right
  skill was identified, not only on whether `Skill()` was called.

### Verdict for this pass

Phase A passes (5 / 5 ✔ enabled). Phase B strict count 10 / 14, with the
remaining four explained: one routing overlap that is intentionally
shaped by `CLAUDE.md` cross-marketplace routing, three conservative
input-first responses where the right skill was named in the reply.
Phase C runs three ⚠ partial walks where the underlying gaps all sit
in research-hub source files and roll into the Phase 2 backlog.
Marketplace install + skill resolution path is intact at v1.5.0; no
fix-PR shipped against this repo this round.
