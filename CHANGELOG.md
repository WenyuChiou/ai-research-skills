# Changelog

All notable changes to the `ai-research-skills` catalog (the registry
+ docs repo at `WenyuChiou/ai-research-skills`). The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning
follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

> **Scope.** This CHANGELOG covers the catalog itself — `marketplace.json`,
> `catalog/skills.yml`, this repo's docs, tests, and scripts. Each
> plugin's source repo keeps its own changelog for SKILL.md content,
> reference files, and per-plugin behaviour. Upstream changes are
> picked up automatically because `marketplace.json` currently uses
> `ref: <default-branch>` for every plugin (pinning is on the roadmap,
> see [`docs/design-philosophy.md`](docs/design-philosophy.md)).

## [Unreleased]

## [1.11.7] - 2026-12-28

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.11.7`, `academic-writing-skills` `2.11.0`), `catalog/skills.yml` (`academic-writing-skills` and `paper-review` sync notes), `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and `tests/test_academic_manifest_observation.py` to `academic-writing-skills` `v2.11.0` (`a80b8e71`, PR #89; also incorporating `v2.10.0` `7b061295`, PR #88):
  - `v2.10.0`: `exemplar-style-calibration.md` (EN/zh-TW/zh-CN, metadata-only `.research/exemplar_style_profile.yml` + proactive open-access paper discovery without paywall/CAPTCHA bypass), optional `audience` + `exemplar_style_profile` fields in `manuscript_state_template.json`, `--exemplar-profile` wiring in `build_context_envelope.py` and `run_scoped_manuscript_pass.py` (`EXEMPLAR STYLE:` + `Onboarding reminder:` bounded header and `pass_manifest.json` hashes), and active `READER:` checks in `paper-review/SKILL.md`.
  - `v2.11.0`: study-as-narrative-subject and role-before-detail order across `methods-and-assumptions.md`, `introduction-and-study-context.md`, `outline-to-paragraph.md`, `structure-and-flow-review.md`, `prose-and-citation-editing.md`, `field-writing-profiles.md`, `paper-review/SKILL.md` Pass 2, and `academic-writing-skills/SKILL.md`, plus stdlib YAML apostrophe/comment hardening (`_can_open_yaml_quote` + `bracket_depth`) and row-7 `reviewer preferences` wording.
  - The accepted baseline stays `1.3.24`; floating ref stays `main`.

## [1.11.6] - 2026-12-28

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.11.6`, `academic-writing-skills` `2.9.0`), `catalog/skills.yml` (`academic-writing-skills` and `paper-review` sync notes), `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and `tests/test_academic_manifest_observation.py` to `academic-writing-skills` `v2.9.0` (`f37d4cab`, PR #87): multi-study citation synthesis rules (EN/zh-TW/zh-CN) and matching `paper-review` checks, non-blocking paragraph-scoped `PROSE012` closer cue (`"severity": "diagnostic"`), and the read-only OOXML-grounded author default `.docx` formatting baseline. The accepted baseline stays `1.3.24`.

## [1.11.5] - 2026-12-28

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.11.5`, `research-workspace` `0.5.72`), `catalog/skills.yml` (`research-hub-pipeline>=1.17.0`, updated `research-hub` and `paper-memory-builder` sync notes), `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and pinned observation/install tests to `research-hub` `v1.17.0` / `0.5.72` (`970ecbeb`, PR #372 plus workflow PRs #374/#375, PyPI `research-hub-pipeline==1.17.0`, wheel SHA-256 `3712d4d40aff11bb8c8a08a537686d7f4a548c6b04bb0252694d9a309ce0410e`).
- Updated the pinned Research Hub workspace preview commit in all 5 localized READMEs (`README.md`, `README.zh-TW.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) from `cb82a9dc` to `970ecbeb`.
- Accepted Hub baseline remains `0.5.20`; floating ref remains `master`.

## [1.11.4] - 2026-12-23

### Changed

- Synchronized manifest observations, verification docs, catalog sync notes, and pinned observation tests to the three docs-only child-repo badge-polish PRs: `research-hub` `0.5.68` (`cb82a9dc`, PR #371), `zotero-skills` `0.4.0` (`1a0492cb`, PR #15), and `academic-writing-skills` `2.8.2` (`1878310b`, PR #85).
- Updated the pinned Research Hub workspace preview commit in all 5 localized READMEs (`README.md`, `README.zh-TW.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) from `df47cbf0` to `cb82a9dc`.
- Bumped `marketplace.json` `metadata.version` to `1.11.4`; plugin versions and accepted baselines remain unchanged.

## [1.11.3] - 2026-12-23

### Changed

- Synchronized the marketplace entry, manifest observation, sync notes, verification docs, and pinned observation test to `academic-writing-skills` `2.8.2` (`655db5d3`, PRs #81/#82/#83/#84). The accepted baseline stays `1.3.24`.

## [1.11.2] - 2026-12-23

### Changed

- Polished all 5 localized README headers and badge walls (`README.md`, `README.zh-TW.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) against the `reply-like-me` benchmark: cover image first with centered language switcher below (active language bolded), removed the clashing green Shields.io MIT badge above the artwork, trimmed from 5 rows / 19 chips to 4 authentic platform/tool rows (15 chips, zero duplicate `Gemini`, zero homemade internal-module chips), and tightened label-to-chip spacing (`<sub>**Category**</sub><br>`).
- Calibrated custom vector `chip-*.svg` typography (`Segoe UI` semibold `1.74 px` stem, `x_start=32.7`, `baseline_y=19.04`, `cap_h=10.19`) to match `reply-like-me` chips, and added crisp inner borders to dark icon tiles (`chip-notebooklm.svg` `#0a0a0a`/`#43474b`, `chip-obsidian.svg` `#26143c`/`#4c356b`).
- Synchronized `.claude-plugin/marketplace.json` (`1.11.2`), `test-corpus/integration/manifest-observations.json`, `catalog/skills.yml`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and `tests/test_academic_manifest_observation.py` to `academic-writing-skills` `2.7.3` (`d55b2143`, PRs #79/#80).

## [1.11.1] - 2026-12-23

### Added

- Added 18 bold `28px` `reply-like-me`-style vector `chip-*.svg` badges and `CREDITS.md` under `docs/img/chips/` (zero `<text>` tags, zero external URLs, LF-normalized), grouped canonically across Coding & CLI agents (`Claude Code · Codex · Gemini · Antigravity · Cursor · OpenClaw`), Personal agents (`Claude Duet · Muse · Grok Bot · dots`), Chat & web apps (`Claude · ChatGPT · Gemini`), Library & notes (`Zotero · Obsidian · NotebookLM`), and Workstation/writing/review (`Research Hub · Academic Writing · Paper Review`).

### Changed

- Redesigned all 5 localized READMEs (`README.md`, `README.zh-TW.md`, `README.zh-CN.md`, `README.ja.md`, `README.ko.md`) cover-first with categorized chips, collapsed roadmap `<details>`, 6-row `Skills by Task` table, and concise de-disclaimed `Verification Scope` row (detailed limits moved to `docs/verification{,.zh-TW}.md`); shortened `docs/optional-connectors.md` heading to `# Optional Connectors`.
- Updated `tests/test_catalog.py` to require all canonical agents and verify local `<img src="...">` chip paths across all 5 READMEs, and updated `tests/test_closeout_documentation.py` to verify machine health/live-boundary clauses in `docs/verification{,.zh-TW}.md`.
- Synchronized `.claude-plugin/marketplace.json` (`1.11.1`), `catalog/skills.yml`, `test-corpus/integration/manifest-observations.json`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and pinned observation tests to:
  - `academic-writing-skills` `v2.7.1` (`3de3acce`, PRs #76/#75/#77/#78)
  - `research-hub` / `research-workspace` `v1.16.0` / `0.5.68` (`df47cbf0`, docs PR #370; manifest blob unchanged)
  - `zotero-skills` `0.4.0` (`5a4c20b1`, docs PR #14; manifest blob unchanged)

## [1.11.0] - 2026-12-22

### Added

- Added Layer 1 catalog contract and trilingual routing gate (`scripts/check_layer1_contracts_and_routing.py`, `tests/test_layer1_contracts_and_routing.py`, `63/63` prompts including `do not merge` hard negatives).
- Added zero-lock-in optional connectors guide (`docs/optional-connectors.md`) and citation viewer projection script (`scripts/project_citation_audit_to_viewer.py`).
- Extended `scripts/check_cross_repo_smoke.py --installed` to also probe `audit_epistemic_diff.py` (`EPIST001`) and `research-hub context revision-impact --json` (`revision_impact.v1`).

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.11.0`), `catalog/skills.yml` (`research-hub-pipeline>=1.16.0`, updated `paper-memory-builder` and `zotero-library-curator` mutation/gate contracts), `test-corpus/integration/manifest-observations.json`, pinned manifest/install tests, docs, and README preview links to:
  - `research-hub` / `research-workspace` `v1.16.0` / `0.5.68` (`d07b9a4f`, PR #368, PyPI `research-hub-pipeline==1.16.0`)
  - `academic-writing-skills` `v2.6.0` (`2be81289`, PR #74)

## [1.10.0] - 2026-12-20

### Added

- Added cross-repo closed-loop contract smoke checker (`scripts/check_cross_repo_smoke.py`), shared 14-vector unsafe path fixture (`tests/fixtures/unsafe_paths_vectors.json`), and unit suite (`tests/test_cross_repo_smoke.py`) supporting offline CI checks and `--installed` isolated temp-dir probes (`RESEARCH_HUB_NO_ZOTERO=1`).
- Added a cross-OS `.gitattributes` (`* text=auto eol=lf`) SHA-256 reproducibility note in `docs/skill-directory{,.zh-TW}.md`.

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.10.0`), `catalog/skills.yml` (`research-hub-pipeline>=1.15.0`, updated `technical-visual-explainer` companion `1.2.0` @ `3b88776270f09665a0bf17198e3e69086bdc6714`), `test-corpus/integration/manifest-observations.json`, `tests/test_hub_source_acceptance.py`, `tests/test_install_contract.py`, `tests/test_academic_manifest_observation.py`, all 5 localized README preview links, `docs/accepted-source-verification.md`, `docs/skill-directory{,.zh-TW}.md`, `docs/glossary{,.zh-TW}.md`, and `docs/verification{,.zh-TW}.md` for the Phase 2 closed-loop releases:
  - `research-hub` / `research-workspace` `v1.15.0` / `0.5.67` (`009c2803`, PR #367, PyPI `research-hub-pipeline==1.15.0`)
  - `academic-writing-skills` `v2.5.0` (`c9ea3309`, PR #73)
  - `technical-visual-explainer` `v1.2.0` (`3b887762`, PR #7)

## [1.9.15] - 2026-12-19

### Added

- Registered optional `companions:` (`$defs.companion`) in `schema/skills.schema.json` and `catalog/skills.yml` for `technical-visual-explainer` (`v1.1.2`, commit `854b3f8`) and `research-talk-coach` (`v1.0.0`, commit `aae018f7`), omitting `companions` automatically in `scripts/catalog_v3_view.py`.
- Embedded the calibrated 7-category Tool-Routing Decision Matrix in `docs/skill-directory{,.zh-TW}.md` (4-way figure split, 5-way multi-agent split, explicit `--apply` / `--human-approvals` rules, and external/optional labels), linked from all 5 localized READMEs.
- Added `check_installed_frontmatter` (`yaml.safe_load` across deployed core + companion `SKILL.md` files) to `scripts/check_skill_drift.py` with unit coverage in `tests/test_skill_health.py`.

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.15`), `catalog/skills.yml` (`research-hub-pipeline>=1.14.0`), `test-corpus/integration/manifest-observations.json`, `tests/test_hub_source_acceptance.py`, `tests/test_install_contract.py`, `docs/accepted-source-verification.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and all 5 localized README preview links to `research-hub` `v1.14.0` / plugin `0.5.66` (merge commit `8ca7099cd84c934c7e5512d0fde9a4fe80308ddf`, PR #365).
- Updated Stage 5–6 crosswalk in `docs/pipeline{,.zh-TW}.md` to include `research-analysis-verifier`, `technical-visual-explainer`, and `academic-writing-skills`.
- Recorded `technical-visual-explainer` `v1.1.2` (`854b3f8`, YAML frontmatter fix) and `agent-collab-skills` PR #13 (`bce24870`).

## [1.9.14] - 2026-12-18

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.14`), `test-corpus/integration/manifest-observations.json`, `catalog/skills.yml`, `docs/skill-directory{,.zh-TW}.md`, `docs/glossary{,.zh-TW}.md`, `docs/verification{,.zh-TW}.md`, and manifest observation tests (`tests/test_academic_manifest_observation.py`, `tests/test_hub_source_acceptance.py`) across all 7 updated upstream repositories (manifest blobs and accepted-source baselines unchanged):
  - `academic-writing-skills` (`2.3.0`, `main` `4ef6aea5`, PR #70/#71): streamlined READMEs, restored section-guide tables in `docs/USER_GUIDE{,.zh-TW,.zh-CN}.md`, and aligned `Meta Muse Code` labels.
  - `research-hub` / `research-workspace` (`0.5.65`, `master` `cdc9b017`, PR #364): added CI badge & `Cursor` host, aligned `notebooklm-py` `0.8.6` docs, scoped Writing adapter claims to CI-tested `2.0.1` (`1.8.0` screenshot baseline), and noted `v1.13.0` citation verification/sync.
  - `zotero-skills` (`0.4.0`, `master` `f86213a6`, PR #12, GitHub Release `v0.4.0`), `codex-delegate` (`0.1.7`, `master` `70fe6b18`, PR #19), and `antigravity-delegate` (`0.1.7`, `master` `3c4753b6`, PR #9): aligned README badges/host tables, PowerShell `-BriefPath` docs, and `v0.4.0` release notes.
  - Companions: `technical-visual-explainer` (`v1.1.1`, `main` `810616ae`, PR #5) and `research-talk-coach` (`v1.0.0`, `main` `aae018f7`, PR #2, initial GitHub Release `v1.0.0`), now indexed in `docs/skill-directory{,.zh-TW}.md`.

## [1.9.13] - 2026-12-18

### Added

- Synchronized `.claude-plugin/marketplace.json` (`1.9.13`), `catalog/skills.yml` (`research-hub-pipeline>=1.13.0` on PyPI, `paper-memory-builder` citation audit outputs), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.65` (`research-hub` `v1.13.0`, commit `a5c24172`, PR #363): adds interactive 4-mode manuscript citation verification, deep-search enrichment, 6 usage categories + `cited_aspect`, bounded XXE-safe `.docx`/`.tex`/`.md`/`.bib` extraction, local quote anti-hallucination checks, fail-closed DOI/arXiv gating, and clean idempotent Zotero (`Manuscripts/<slug>`) & Obsidian (`manuscripts/<slug>/00_citation_map.md` + `citations.base`) sync with graceful Zotero-free / Obsidian-free fallback and `--clean` teardown.

## [1.9.12] - 2026-12-18

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.12`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.10` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.64` (commit `f0563fd2`, PR #362), closing native-Windows `str(Path)` / `f"{Path}"` / `os.path.join` branch-pruning overwrite risks (`P1-R2-01`) and `print()`/`logging.*`/`warnings.warn()` display-only literal false positives (`P2-R2-01`).
- Recorded companion ecosystem upgrade [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) `v1.1.1` (commit `1442453c`, PR #3; deterministic Mode 2 SVG + synchronized `.drawio` `flowchart_kit.py`, SVG `FIG011` preflight in `audit_paper_figure.py`, streamlined EN/`zh-TW` READMEs, `24/24` evals + `4/4` unit tests + CI green).

## [1.9.11] - 2026-12-17

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.11`), `catalog/skills.yml` (`academic-writing-skills` `2.3.0`, commit `c1118e59`, PR #69), `test-corpus/integration/manifest-observations.json`, docs, and manifest-observation tests for `academic-writing-skills` `2.3.0` (`(a)`/`(b)` panel tag defaults with `nature`/`science-cell` overrides, `FIG010` `/Type3` PDF check, `>= 11 pt` `FIG008` PDF micro-text check, O(N) negative scientific mathtext `FIG003` exemptions, upgraded `Table 1.` spanner examples, and unified visual routing), and updated companion `WenyuChiou/technical-visual-explainer` `v1.1.0` descriptions across all 5 localized `README` files.

## [1.9.10] - 2026-12-17

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.10`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.9` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.63` (commit `93e7c9ec`, PR #361), adding leading-zero width stripping in format specs, loop `break`/`continue`/`maybe_exit` and `Path` comparison handling, numeric `ast.Div` / `/=`, `user_args`/`--` `=`-flag & Pass-1 single-quote span gating, and P2B `\`-chain leaf refinement.

## [1.9.9] - 2026-12-17

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.9`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.8` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.62` (commit `6da163f3`, PR #360), closing all five verifier boundary cases from `v1.12.7` (repeated `Rscript -e`, `format_spec` + bounded scalar/loop AST resolution with overflow/mutation guards, `-uc'...'`/`-lc'...'` attached combined short flags, wrapper `--` child-interpreter reset, and unquoted multi-token `cmd /c` / `powershell -Command` tails).

## [1.9.8] - 2026-12-17

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.8`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.7` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.61` (commit `39ac73cf`, PR #359), which adds static AST Python `-c` / `Rscript -e` inline artifact extraction protecting existing and future outputs outside `results/` without decoy leaks (`w`, `r`, `c`), enforces `allow_subcmd_flags` on attached `--command=`/`--cmd=`, and eliminates uncreated POSIX backslash-escape decoy false positives.

## [1.9.7] - 2026-12-17

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.7`), `catalog/skills.yml` (`academic-writing-skills` `2.2.0`, commit `3a6e40af`, PR #68), `test-corpus/integration/manifest-observations.json`, docs, and manifest-observation tests for `academic-writing-skills` `2.2.0`, which adds the clean-room MIT `publication_clean.mplstyle` and `publication_figure_template.py` Open L-axes plotting assets (`en`/`zh-TW`/`zh-CN`), `FIG008` (`< 11 pt`) and `FIG009` (`.bar_label()`) AST lints, deterministic `generate_example_figures.py`, and re-rendered 18-image Before/After showcase.

## [1.9.6] - 2026-12-17

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.6`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.6` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.60` (commit `c4e1cdd4`, PR #358), which distinguishes user-script `-c`/`--command`/`--cmd` options from shell subcommand invocations (`_SubcmdTracker`) and protects mixed-separator Windows trailing backslashes plus apostrophe filename spans on `--write-report`.

## [1.9.5] - 2026-12-16

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.5`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.5` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.59` (commit `abc21ff3`, PR #357), which preserves structured `list[str]` argv boundaries for hyphenated/semicolon flag values and adds dual Windows `CommandLineToArgvW` + POSIX shell tokenization so unquoted `&`/`;`/`'`/trailing-backslash Windows paths are protected on `--write-report`.

## [1.9.4] - 2026-12-16

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.4`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.4` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.58` (commit `8acb991d`, PR #356), which replaces regex-only command splitting with hybrid POSIX/Windows argv tokenization (`_tokenize_hybrid_argv`) so whole-argument quoted `--flag=value` args, `subprocess.list2cmdline(...)`, Windows double-quote backslash escapes, and `list[str]` argv items are protected on `--write-report`.

## [1.9.3] - 2026-12-16

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.3`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.3` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.57` (commit `d2e25e9e`, PR #355), which seals literal bracketed filenames, quoted space-containing script/config commands, and normalized `./`/root-level future output globs on `--write-report`.

## [1.9.2] - 2026-12-16

### Changed

- Synchronized `.claude-plugin/marketplace.json` (`1.9.2`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.2` on PyPI), `test-corpus/integration/manifest-observations.json`, docs, and contract tests for `research-workspace` `0.5.56` (commit `c12212ba`, PR #354), which protects the complete workspace evidence inventory on `--write-report`.
- Expanded `docs/img/image-2-assets.sha256` and `tests/test_harness_contract.py` to verify SHA-256 digests across all 15 reviewed PNGs (`pipeline-overview*`, `harness-architecture*`, `hitl-state-machine*`, `social-preview.png`, and `readme-hero.*`), and aligned `docs/img/image-2-generation.md` with the 5-locale `@2x` QHD horizontal roadmap layout.

## [1.9.1] - 2026-12-16

### Changed

- Updated all 5 localized QHD (`2560×1440`) workflow roadmaps (`docs/img/pipeline-overview*.png`), `docs/img/pipeline-overview-prompt.md`, `docs/img/image-2-assets.sha256`, and `docs/img/image-2-generation.md` from `17` to `18` Core Skills with `research-analysis-verifier` added in Stage 6.
- Updated `scripts/deploy.sh` & `scripts/deploy.ps1` offline `--check` / `-Check` detection so targets carrying `.flat_shim_origin.json` report `installed` instead of false-positive `update-available`.
- Synchronized `.claude-plugin/marketplace.json` (`1.9.1`), `catalog/skills.yml` (`research-hub-pipeline>=1.12.1` on PyPI), `test-corpus/integration/manifest-observations.json`, and tests for `research-workspace` `0.5.55` (commit `b494d187`, PR #353), `academic-writing-skills` `2.1.2` (commit `95f3295a`, PR #67), and `antigravity-delegate` `0.1.7` (commit `26d53802`, PR #8).

## [1.9.0] - 2026-12-16

### Added

- Catalogued `research-analysis-verifier` (`skills/research-analysis-verifier`)
  as the 13th `research-workspace` skill (18th core catalog skill, T1 pass)
  from `research-hub` `v1.12.0` / plugin `0.5.54` (commit `efece0ff`, PR #352),
  covering Stage 4–6 deterministic checks (`DATA`, `STATS`, `RUNS`, `FIGURES`)
  across `catalog/skills.yml`, all 5 localized `README`s, `docs/pipeline*.md`,
  `docs/skill-directory*.md`, `docs/setup-guide*.md`, `docs/glossary*.md`,
  `docs/design-philosophy*.md`, `docs/verification*.md`, `CONTRIBUTING.md`,
  and `.claude-plugin/README.md`.

### Changed

- Updated `.claude-plugin/marketplace.json` (`metadata.version` `"1.9.0"`)
  and `test-corpus/integration/manifest-observations.json` to synchronize
  `research-workspace` (`0.5.54`, commit `efece0ff`),
  `academic-writing-skills` (`2.1.1`, commit `5b210ba`), and
  `antigravity-delegate` (`0.1.6`, commit `df0b570`).
- Updated all 5 localized `README`s to document `zotero.sqlite` + `storage/`
  backup guidance before Zotero writes, mention `--check` / `-Check` and
  `--with-companions` / `-WithCompanions` in Quick Start, and reflect 18 core
  skills (`16` at T1, `2` at T2).

## [1.8.0] - 2026-12-15

### Added

- Cross-platform 1-click deployment scripts (`scripts/deploy.sh` and
  `scripts/deploy.ps1`) supporting `--platform auto|claude-code|codex|gemini|antigravity|cursor|all`,
  `--scope user|project|local`, `--dry-run`, `--source-root`, `--with-workstation`,
  atomic `.staging-*` validation with `.backups/` preservation, `zotero-skills`
  repo-root helper bundling, and offline Bash/PowerShell contract tests
  (`tests/test_deploy_script.py`, #139).
- Five-language catalog landing pages adding Simplified Chinese
  (`README.zh-CN.md`), Japanese (`README.ja.md`), and Korean (`README.ko.md`)
  alongside English (`README.md`) and Traditional Chinese (`README.zh-TW.md`),
  plus 9 local full-color HD vector SVG badges under `docs/img/logos/` (#139).

### Changed

- Streamlined all five flagship `README`s around an uncluttered `Quick Start`,
  `Research Workflow`, unified 10-row `Skills by Task` catalog (covering all 17
  catalogued skills and standalone `research-talk-coach` /
  `technical-visual-explainer` companions), and structured `Documentation`
  governance table, moving detailed CLI deployment options into
  `docs/install.md` and `docs/install.zh-TW.md`.
- Upgraded multilingual workflow overview diagrams
  (`docs/img/pipeline-overview{,.zh-TW,.zh-CN,.ja,.ko}.png`) to `@2x` QHD
  (`2560×1440`) alongside localized Version-A hero banners
  (`docs/img/readme-hero.{en,zh-TW,zh-CN,ja,ko}.png`), refreshed
  `docs/img/social-preview.png` (`1280×640`), and deterministic `diagram-design`
  (`v2.6.259`) builder diagrams (`harness-architecture*`, `hitl-state-machine*`,
  #138, #139).

### Fixed

- Use `-LiteralPath` across concrete filesystem checks, copies, moves, and
  cleanup in `scripts/deploy.ps1` so project or user paths containing square
  brackets (`[` / `]`) deploy and back up reliably.
- Isolate `XDG_*` and `DOTNET_CLI_HOME` directories in
  `tests/test_deploy_script.py` for deterministic Ubuntu `pwsh` CI runs,
  update `docs/pipeline*.md` README table anchors, and repair `CHANGELOG.md`
  comparison links for untagged intermediate catalog versions `1.7.19`–`1.7.41`.

### Historical notes carried forward from pre-v1.7.18 Unreleased

#### Fixed

- Qualify the historical May 22 topic dossier and its bilingual Word/YAML
  companions: bounded search evidence and neutral scores are not a current
  novelty finding or researcher selection. Preserve original observations.
- Align bilingual catalog compatibility counts and explain report-only
  machine health checks without renewing human verification dates.

- Synchronize the already accepted research-workspace plugin 0.5.1, and correct
  15 repository-relative skill directories to match their canonical SKILL URLs.
- Replace invalid whole-repository/single-skill install paths; distinguish
  marketplace cache from CLI extraction and current Zotero source from its
  historical shadowing/cache issue.
- Add deterministic directory/ref resolver checks, a read-only actual-upstream
  contract checker, public commit-bound snapshots and install regressions.
- Add repeatable no-write installer plans, strict scope/argument parsing and
  immediate native-failure propagation; PowerShell Core Linux checks are
  executable, while native Windows behavior remains separately unverified.

#### Added

- Preserve optional harness 0.4.0/v1 and its normal registry install, adding an
  official checksum-bound release-wheel fallback for environment-specific
  index resolution failures. Isolated 0.4.0 and current 0.5.1 wheels each pass
  22 legacy workflow-runtime checks; this does not migrate policy or adopt v2.
- Bilingual source/version assessment and full scientific lifecycle input,
  output, evidence and researcher-decision gates. Existing eight-stage diagram
  topology/style are unchanged; the prose table now includes the orchestrator
  already shown in the canonical graphic.
- Staged upstream/dependent integration guidance with explicit structural,
  production-boundary, host-loading and research-quality verification limits.

## [1.7.41] - 2026-12-14

### Changed

- Align the `research-workspace` observation and catalog documentation with
  published `research-hub` `v1.11.0` (`0.5.52` manifest at tagged commit
  `385672c2a021055e638db6c8651bab7e8a1251a7`, tree
  `cf185158307a4226fb93d5b505def7679f2eaac4`, manifest blob
  `07a12030e2dd3e70186cf4f8ace95ae02c13f43c`, PyPI
  `research-hub-pipeline==1.11.0` wheel SHA-256
  `8429d4e320cd0d101a2e352cf5e34f175cec2949d8330f3229641e2cc6696993`),
  covering 18.5x `Workspace.snapshot()` speedup, dry-run-first
  `research-hub workspace cleanup` storage hygiene (CLI/REST/MCP/UI), strict
  task JSON `input_hash` verification, unified DOI/BibTeX quick-add, Windows
  per-paper full-text file linking, `install --mcp --workspace-root`,
  sequential OpenAlex-to-Crossref fallback bootstrap, Option A original-abstract
  disclosure, and refreshed `v1.11.0` showcase visuals.

## [1.7.40] - 2026-12-13

### Changed

- Align the `research-workspace` cache observation and catalog snapshot with
  `research-hub` `v1.10.0+` (`0.5.52` manifest at merged `master` commit
  `f8f414d374230c994fdd4444524dc37534a4e19a`, tree
  `5ae6e7002e48a34aaea1aa9b4908f358b9f9333a`, manifest blob
  `07a12030e2dd3e70186cf4f8ace95ae02c13f43c`, `research-hub-pipeline`
  `1.10.0` source covering `zh-CN` UI localization, Moderate Calm & Distill UI +
  Reader/Inspector unification, 5 P0 security/contract seals, UX speedups &
  daily-loop ergonomics, Stage Crosswalk, `--platform antigravity`
  `~/.agents/skills`, `install --mcp`, `research-hub-mcp --root <path>`, and
  fast-path `project bootstrap` / `source curate-batch` / `screen-batch` CLI
  parity).
- Synchronize `marketplace.json` (`1.7.40`, `research-workspace` `0.5.52`),
  `catalog/skills.yml` (`research-hub-pipeline>=1.10.0`, `antigravity` /
  `install --mcp` / `research-hub-mcp --root` / batch CLI notes),
  `docs/install.md` & `docs/install.zh-TW.md` (`--platform antigravity`,
  `install --mcp`, `research-hub-mcp --root <path>`),
  `docs/pipeline.md` & `docs/pipeline.zh-TW.md` (Stages 0–8 <->
  `research-workflow-orchestrator` <-> `ResearchStageStepper` Stage Crosswalk
  and Stage 4 cookbook vs `research-design-helper` boundary),
  `docs/system-assessment.md` & `docs/system-assessment.zh-TW.md` (updated
  live snapshot to `academic-writing-skills` `2.1.0` and `research-hub`
  `v1.10.0+`), `docs/accepted-source-verification.md`, `docs/glossary*.md`,
  `README*.md`, `test-corpus/integration/manifest-observations.json`,
  `tests/test_hub_source_acceptance.py`, and `tests/test_install_contract.py`
  while leaving historical accepted snapshots unchanged (`research-hub`
  `0.5.20`, `academic-writing-skills` `1.3.24`).

## [1.7.39] - 2026-12-06

### Changed

- Align the `academic-writing-skills` cache observation and catalog snapshot
  with released `v2.1.0` at merged `main` commit
  `dda89236d43e40dbc47fb255a94cccee0b033e72` (PR #65: bidirectional `.docx`/`.md`
  citation-to-References reconciliation via `audit_citations.py` across
  author-year, numeric, DOIs/URLs, personal communications, and Markdown/OOXML
  edge cases; `FIG007` Figure Note / standalone-Model / Panel A/B lint in
  `audit_figure_style.py`; concise data-metadata-only table note `COMP010`
  diagnostic in `audit_companion_limits.py`), record its exact tree
  (`1585189832b12123473f9b8d867e5e5b25d99455`), manifest blob
  (`66ca09f4bd7f46d763f517bd31bbc5e2d28dbe69`), adapter provenance (`adapter_version`
  `1.0.0`, `verified_files` `180`, `manifest_sha256`
  `2315e0abb55014d081984a8498f2bd74b8a7e27cfebddef959269c1d563d4918`), and update
  `tests/test_academic_manifest_observation.py` while leaving
  `accepted-snapshots/academic-writing-skills` unchanged at `1.3.24`.

## [1.7.38] - 2026-12-06

### Changed

- Align the `research-workspace` cache observation and catalog snapshot with
  released `research-hub` `v1.9.0` (`0.5.51` manifest at merged `master`
  commit `3a6c407dd84675e2fc48e5ab5738b2e9b9f97b12`, tree
  `7fe3b0faa1936d20ddc2bb5d80849951bd170800`, manifest blob
  `c7a71ae3e6759902e8e1cabce111b1ef9f25f559`, PyPI
  `research-hub-pipeline==1.9.0`, wheel SHA-256
  `54a1999d72662b3dd811aa2f5d9e36073a54b0d1c234aa7ca8f7cf7000857366`).
- Synchronize `marketplace.json` (`1.7.38`, `research-workspace` `0.5.51`),
  `catalog/skills.yml` (`research-hub-pipeline>=1.9.0`, One-Shot Topic Bootstrap,
  verified local Writing adapter auto-discovery, and cross-host `install --mcp`
  / `antigravity` sync note without altering `verified_on`),
  `docs/accepted-source-verification.md`, `README.md` / `README.zh-TW.md`,
  `docs/system-assessment*.md`, `docs/glossary*.md`, and exact-identity
  regression expectations (`tests/test_hub_source_acceptance.py`,
  `tests/test_install_contract.py`).

## [1.7.37] - 2026-12-05

### Changed

- Align the `academic-writing-skills` cache observation with the released
  `v2.0.3` manifest at merged `main` commit
  `573b20c80f5f1f39128083bb46c2fc1cd80e3449` (PR #64: forbidding baked-in main figure
  titles and in-figure `Note:` text, adopting direct `A`/`B`/`C` panel tags
  paired with concise group/facet labels, keeping default three-line table
  notes brief and data-metadata-only while keeping interpretive prose in the
  main text, regenerating `ex1_multipanel_after_*` and `ex4_table_after_*`,
  and aligning `evals/evals.json`, `README*.md`, and `USER_GUIDE*.md`);
  record its exact tree (`db7d1759db62aa7fd6a33f2cad95cf3ae0a0d252`),
  manifest blob (`f127d3b429a12391ecd9daa79171ee3f25450021`), adapter
  provenance (`1.0.0`, `177` verified files, `manifest_sha256`
  `900c096d8c1a560621cdae8ec4222e8d7791900fb0a955d1ed0005a7e9f5b51f`), and bytes in the manifest-only
  observation.
- Synchronize `marketplace.json` (`1.7.37`), observation provenance notes,
  glossary version labels (`1.7.37`), and exact-identity regression
  expectations. Historical accepted-source baseline (`1.3.24`) remains unchanged.

## [1.7.36] - 2026-12-04

### Changed

- Align the `research-workspace` cache observation and catalog snapshot with
  released `research-hub` `v1.8.0` (`0.5.50` manifest at merged `master`
  commit `a1f5806493bfb16d0a0cdbe6107047e616a471bd`, tree
  `34c3ec0ebae63c7355ad32fb194d2190d85e5c39`, manifest blob
  `615a16e0a2edba09796f26eebe03ea5e4726b066`, PyPI
  `research-hub-pipeline==1.8.0`, wheel SHA-256
  `5cd0c4628b1cd1dc6c8d68470f6eec5f1e2c9fd0f217d195e2f6c5b1642198b2`).
- Synchronize `marketplace.json` (`1.7.36`, `research-workspace` `0.5.50`),
  `catalog/skills.yml` (`updated: "2026-12-04"`, `research-hub-pipeline>=1.8.0`,
  `webmcp` integration, sync note without altering `verified_on`),
  `docs/accepted-source-verification.md`, `README.md` / `README.zh-TW.md`,
  `docs/system-assessment*.md`, `docs/glossary*.md`, and exact-identity
  regression expectations (`tests/test_hub_source_acceptance.py`,
  `tests/test_install_contract.py`).

## [1.7.35] - 2026-12-04

### Changed

- Align the `academic-writing-skills` cache observation with the released
  `v2.0.2` manifest at merged `main` commit
  `204997872a3439b62e1de26a8f16a4889ef5851f` (incorporating PR #62 user-first
  README value bullets and 4-row AI-tool setup table covering Claude Code,
  Codex, Cursor, Antigravity, OpenCode, Hermes Agent, OpenClaw/Clawdbot,
  Meta Muse / Muse Code, Factory Droid, and rules-only Web Chat across EN,
  zh-TW, and zh-CN, plus PR #63 `TOOL_VERSION = "2.0.2"` sync and `CHANGELOG`
  finalization); record its exact tree
  (`cc52609e8e3054b6e8a5aac76145a9bf1c533aba`), manifest blob
  (`8f3784c8f55c99e7ca0a57def03c14f16fa7fa38`), adapter provenance
  (`1.0.0`, `177` verified files, `manifest_sha256`
  `d711511f96d54cd177094a2ec405e5f5e37f12d27ddba6b892c2ad977973de6e`), and
  bytes in the manifest-only observation.
- Synchronize `marketplace.json` (`1.7.35`), observation provenance notes,
  bilingual glossary version labels (`1.7.35`), and exact-identity
  regression expectations. Historical accepted-source baseline (`1.3.24`)
  remains unchanged.

## [1.7.34] - 2026-12-02

### Changed

- Sync `marketplace.json` (`1.7.34`) and manifest-only cache observations to
  `research-workspace` `0.5.49` (`research-hub` `v1.7.0`, commit
  `e0fb905e81c2efba13f1b2ba8eca87e17e459104`, tree
  `dbf7fcdb1fd1abe46f218f07143bdb345d756f7f`, blob
  `beb470127ff60e1f8309574962b43121d574fbe7`, PyPI `research-hub-pipeline==1.7.0`,
  wheel SHA-256 `e38816c0b512850e2274ce0f2075c6d5e99771350e2571ccab9ecb7dd1e2232a`),
  `codex-delegate` `0.1.7` (commit `5b3d10112237e64716a685ec07170cb951e26c2d`,
  tree `a93cb546d601a3054cd0179d644895e0976c2b17`, blob
  `fbbebe86f95ea742eff0a9ae235cda2b687efed4`), `antigravity-delegate` `0.1.5`
  (commit `8f48484a41768fed3b67cbe37b41f57757dd7349`, tree
  `cfb9a366c3c75776557047b5a3d222ccdb27f5e4`, blob
  `92c119c72852a3317dbbddce81fb4776404bede4`), and `zotero-skills` `0.4.0`
  docs commit `9313766a53f1335929e59520fd5c33adbae601b5` while preserving
  `academic-writing-skills` `2.0.0`.
- Complete Phase 2 isolated sandbox live Stage 1–8 verification across all 14
  skills previously >120d since verification (`research-hub`,
  `research-hub-multi-ai`, `research-context-compressor`,
  `research-project-orienter`, `research-design-helper`,
  `literature-triage-matrix`, `paper-memory-builder`, `paper-summarize`,
  `notebooklm-brief-verifier`, `gap-to-topic`, `zotero-library-curator`,
  `paper-review`, `zotero-skills`, `codex-delegate`), recording `verified_on:
  "2026-12-02"` in `catalog/skills.yml` and `docs/verification.md`.
- Update `docs/glossary*.md` (`1.7.34`), `docs/accepted-source-verification.md`,
  `README.md` / `README.zh-TW.md` visual clarity and current CLI guidance, and
  regression expectations in `tests/test_hub_source_acceptance.py`,
  `tests/test_install_contract.py`, and `tests/test_catalog.py`.

## [1.7.33] - 2026-12-02

### Changed

- Align the `academic-writing-skills` cache observation with the released
  `v2.0.0` manifest at merged `main` commit
  `8d8a6633b908e3c00f78c90709a30e3be295ce6b` (incorporating PR #60 breaking
  rename of `ethan-style-overlay.md` -> `advisor-strict-overlay.md` with
  named-advisor de-personalization across EN/zh-TW/zh-CN, slimmed core
  `SKILL.md` across all three locales, and calibrated `manuscript_check.py`
  blocking vs. non-blocking diagnostic severity); record its exact tree
  (`af8cceab2a5b08b2f4fd2898d16bd344c764902c`), manifest blob
  (`2060c0eb8217693b1c33110a987918572b7646ae`), adapter provenance
  (`1.0.0`, `177` verified files, `manifest_sha256`
  `4d5c2f13c0176978a048302092a7d3d1b03b329c0ff9dfaf620af3ece7a630ee`), and
  bytes in the manifest-only observation.
- Synchronize `marketplace.json` (`1.7.33`), `catalog/skills.yml` and
  bilingual pipeline docs (`advisor-strict`), observation provenance notes,
  bilingual glossary version labels (`1.7.33`), and exact-identity
  regression expectations. Historical accepted-source baseline (`1.3.24`)
  remains unchanged.

## [1.7.32] - 2026-12-02

### Changed

- Align the `academic-writing-skills` cache observation with the released
  `v1.9.0` manifest at merged `main` commit
  `49aeda92aa22862b6f350c2acf9840911b8342f5` (incorporating PR #59 unified
  `manuscript_check.py` CLI, fail-closed `apply_verified_pass.py` write-back
  with `pass_receipt.json` SHA-256 verification and pre-replace OOXML
  inspection + `--preset`, CJK `PROSE021`/`PROSE022` readability diagnostics,
  public core `SKILL.md` neutrality, `examples/quickstart/` 3-minute sandbox +
  `examples/lab-overlay-template.md`, Web ChatGPT/Claude.ai guidance, and
  honest Turnitin/AI-detector FAQ); record its exact tree
  (`c900f74b1c2f27a57921377cfe11fc6702002bd7`), manifest blob
  (`34685c24bd63dbab365f0a67a768b5628059d22d`), adapter provenance
  (`1.0.0`, `177` verified files, `manifest_sha256`
  `00f1ba9ea8220c83be362590eedad82dad14578f826a23471504411e0b9215b1`), and
  bytes in the manifest-only observation.
- Synchronize `marketplace.json` (`1.7.32`), observation provenance notes,
  bilingual glossary version labels (`1.7.32`), and exact-identity
  regression expectations. Historical accepted-source baseline (`1.3.24`)
  remains unchanged.

## [1.7.31] - 2026-12-02

### Changed

- Sync `research-workspace` marketplace pin and manifest-only cache
  observation to `0.5.48` (`research-hub` `v1.6.0`, merged `master` PR #326 at
  commit `78bd02eb080f572660d667b2b61b67c4f4c07664`, tree
  `edb37995771b605c54f64b61f96870c4cf1fe408`, manifest blob
  `b39ed91086db604efa3a9856a0b18e91f17ada8d`; live PyPI
  `research-hub-pipeline==1.6.0`, wheel SHA-256
  `4c0641b7b3f18528f14b551e02815606dcdfa3e590e6bd40c7eafb449fa648ba`),
  preserving `academic-writing-skills` `1.8.0` and leaving historical
  accepted-source baselines (`research-workspace` `0.5.20`) and `verified_on`
  dates unchanged:
  - `research-hub`: records pre-approval delivery redaction
    (`ActionService.redact_action_for_read`), non-overwriting atomic ZIP
    placement + `POST /api/v1/actions/<id>/recover`
    (`inspect`/`retry`/`abandon`), strict `no_tools=True` LLM CLI isolation
    (excluding `gemini` from no-tools auto-selection), Zotero
    `expected_library`/`expected_plan_digest`/`expected_revisions` guards,
    progressive NotebookLM/Zotero sync receipts (`upload_receipt.json`,
    `sync_receipt.json` with `locked_notebook_id`), and decrypted flat
    `zotero_api_key` credentials.
  - `paper-memory-builder`: records residual `rejected`-claim exclusion in
    `supports_claims`, bounded `.docx`/`.tex`/`.md` embedded locator and
    structural heading verification, pinned `academic-writing-skills` `1.7.1`
    wrappers (`WritingAdapter.rebind`/`build_envelope`/`verify_numbers`),
    unified `.paper/` authority resolution across `context_cli.py` and
    `core.py`, and `GET /api/v1/tasks/<id>/preview` + Stage 4 freshness checks.
  - `research-workflow-orchestrator`: records `release_authorization` +
    `candidate_manifest_sha256` binding (`research-hub workflow complete`),
    fresh re-proposal after `declined`/`cancelled` (`prior_rejected_actions`),
    and visible `partial_failure`/`failed` sync receipts plus `.paper/`
    authority drift in `check_alignment`.
- Update `catalog/skills.yml` (`updated: "2026-12-02"` and install command
  `research-hub-pipeline>=1.6.0`), `docs/accepted-source-verification.md`,
  `docs/glossary*.md` (`1.7.31`), `docs/scientific-lifecycle*.md` (Stage 7–8
  `v1.6.0` additions), and exact-identity regression expectations in
  `tests/test_hub_source_acceptance.py` and `tests/test_install_contract.py`.

## [1.7.30] - 2026-12-01

### Changed

- Align the `academic-writing-skills` cache observation with the released
  `v1.8.0` manifest at merged `main` commit
  `e8bebcef31dcb646a1115b04e1148ef4e90c3469` (incorporating PR #58
  non-contiguous multi-block `prepare -> verify` contract +
  `GROUP_VALUE_SWAP` checks, unified scholarly sentence splitting +
  `PROSE019`/`PROSE020` cadence telemetry, opt-in `.writing/` outline &
  principles ledger with layered cache keys, fail-closed OOXML verification +
  `audit_revision_triad.py`, and complete `manuscript-delegate-pass`
  flat-shim assets); record its exact tree
  (`8dff6c27cdedabfd61f4664e91e89c0c6b3a4ff4`), manifest blob
  (`670240511f8ed4408293ac59f6057248590b2c5c`), adapter provenance
  (`1.0.0`, `171` verified files, `manifest_sha256`
  `2308adfbd6349087c891e3dd73a07ff1acbd75b63cd7aafb66db663b9447d780`), and
  bytes in the manifest-only observation.
- Synchronize `marketplace.json`, observation provenance notes, bilingual
  glossary version labels (`1.7.30`), and exact-identity regression
  expectations. Historical accepted-source baseline (`1.3.24`) remains
  unchanged.

## [1.7.29] - 2026-12-01

### Changed

- Sync marketplace pins and manifest-only cache observations for three upstream
  releases, keeping historical accepted-source baselines (`academic-writing-skills`
  `1.3.24`, `codex-delegate` `0.1.5`, `antigravity-delegate` `0.1.3`) and
  `verified_on` dates unchanged:
  - `academic-writing-skills` -> `1.7.1` (`main` commit
    `e13880e9b0c8b03f50e53be9e71b1a3e4aada440`, tree
    `05972995bbe2ac8d925d6b13c684187bc8bd4dc2`, manifest blob
    `2e1d1b5481f94b705b57174366f7aeb784a7a7aa`; adapter `1.0.0`, `165`
    verified files, `manifest_sha256`
    `77ac2ec65f8da0ba26086c136ff6e31e6085c1b002cd9f551cf36275063e30f5`,
    `bundle_sha256`
    `8eb010039b48b34621693280f0c8102f5337e6b231d74322b414b61e1c097e7a`):
    fixes multi-list YAML loading in `scripts/build_context_envelope.py`.
  - `codex-delegate` -> `0.1.6` (`master` commit
    `727ef10cfc37e0bcc822fd8dd29d48ff1ca30b1c`, tree
    `c88108123b3ffff9741fbd184a7a212a97a42c2d`, manifest blob
    `19ba25a845a2df4f1a170d3486d545692d817562`): adds opt-in
    `--stdin-prompt`, `--timeout` (`exit 124`), `--strict-exit`, and
    `--scope-check`, plus Windows/MSYS2 path and BOM-free UTF-8 hardening.
  - `antigravity-delegate` -> `0.1.4` (`master` commit
    `1cdc3b84b2457ea15851ea5fb0b66fa521071337`, tree
    `8f6cda9a3febfae31546a63027d5f60220b61d14`, manifest blob
    `331c443a2407bb4053cd47e4fa710a41e1f89056`): hardens `run_agy.sh`
    (MSYS2 path normalization, closed stdin, timeout `124`, opt-in
    `--scope-check`) and adds `run_agy.ps1` with CI coverage.
- Update `catalog/skills.yml` (`updated: "2026-12-01"`),
  `test-corpus/integration/manifest-observations.json`,
  `docs/accepted-source-verification.md`, `docs/glossary*.md` (`1.7.29`), and
  `tests/test_academic_manifest_observation.py`.

### Added

- Upgrade `scripts/check_skill_drift.py` with two read-only, report-only local
  layout checks (skipped cleanly when `~/.claude/` paths are absent):
  `check_installed_plugins_json` (verifies `<plugin>@ai-research-skills`
  recorded `version` and `installPath` against marketplace pins) and
  `check_skills_dir_layout` (flags non-symlink directories colliding with
  marketplace plugin/catalog names while reporting symlink/reparse shims such
  as `manuscript-delegate-pass` as info), backed by offline `tmp_path` unit
  tests in `tests/test_skill_health.py`.

## [1.7.28] - 2026-11-30

### Changed

- Align the `research-workspace` cache observation with the released
  `research-hub` `v1.5.0` / plugin `0.5.47` manifest at
  `095db197e407a5b4b7a6d85108a1eb32c32f80ab` (tree
  `93269299fa90bd4ee8571e71ab290ba4f58f3f3f`, manifest blob
  `3324421b368bf1e0b8d052ef1160fa96290676cb`), keeping the historical `0.5.20`
  accepted-source baseline unchanged.
- Update `catalog/skills.yml` (`updated: "2026-11-30"`),
  `docs/accepted-source-verification.md`, `docs/glossary*.md`, and
  `docs/scientific-lifecycle*.md` to document Stage 4–6 `v1.5.0` additions:
  `research-hub context check-scope` (`--write-snapshot` / `--before-snapshot`
  / `--baseline-commit`), immutable `context record-run` execution receipts,
  confirmatory `target_stage="confirmatory"` brief readiness gates, typed
  `.paper/claims.yml` ↔ `.paper/figures.yml` (`tables[]`) reciprocity with
  `manuscript_anchors` and `research-hub-check-claims` /
  `research-hub-check-figures --strict`, and Workspace `decision-preview` /
  exact `action_hash` approval binding.

## [1.7.27] - 2026-11-29

### Changed

- Align the `academic-writing-skills` cache version with the released `1.7.0`
  manifest at merged `main` commit `1077a61452232af0e9b22041b980da4d9073dd53`
  (tree `e079f39c9e611022a53ca3af00425c0cbcb99264`, manifest blob
  `1676fe38a97424fde99c7a48fefc8596e0f9fa80`), incorporating PR #56
  deterministic `<= 4,500`-token manuscript architecture spine and context
  envelope (`build_context_envelope.py`), partitioned numeric provenance and
  `Class B` downstream orphan verifier (`verify_delegate_numbers.py`),
  host-agnostic `Agent A -> Agent B` runner (`run_scoped_manuscript_pass.py` +
  `manuscript-delegate-pass` alias), `PROSE018` inline numeric overload
  diagnostic, and trilingual `en`/`zh-TW`/`zh-CN` two-stage evidence-value
  triage.
- Synchronize observation provenance notes, bilingual glossary version labels
  (`1.7.27`), and exact-identity regression expectations. Historical
  accepted-source pins (`1.3.24`) remain unchanged.

## [1.7.26] - 2026-11-28

### Changed

- Align the `research-workspace` cache observation with the released
  `research-hub` `v1.4.0` / plugin `0.5.46` manifest at
  `bd8369026de9fa4ee35334f2c23faccf51a273f3` (tree
  `d9041d6533c73fc46e73fd4a69be68fce5e5b4fa`, manifest blob
  `69e662675be4dba9c0ab6343ba0c7927d56f249c`), keeping the historical `0.5.20`
  accepted-source baseline unchanged.
- Update `catalog/skills.yml` (`updated: "2026-11-28"`),
  `docs/accepted-source-verification.md`, `docs/glossary*.md`,
  `docs/scientific-lifecycle*.md`, `docs/example-design-brief.md`, and
  `docs/example-design-to-build.md` to document Stage 3 `v1.4.0` pragmatic
  whole-brief approval (`reviewed` / `confirmed` / `locked` +
  `placeholder_segments: []` + resolved §1 RQ), unified `.research/` and
  `.research/projects/<id>/` layout parity, 7 research archetypes + Type C
  `reframing`, Gate 1 `already_in_library` retention with `--rank-by
  classic | dual`, redacted YAML diagnostics, and pilot stopping-rule framing.

## [1.7.25] - 2026-11-27

### Changed

- Align the `research-workspace` cache version with the merged `research-hub`
  `v1.3.9` / plugin `0.5.45` manifest at
  `de0268465859f356f33b058de86941783cba3a9e` (tree
  `d5c79a69a5f4f293d8a00eab5aede8a9f3f5c38c`, manifest blob
  `ea745d2a44eb722b975cfd6b5892d35b8225792d`), recording exact observation
  provenance while keeping the historical `0.5.20` accepted-source baseline
  unchanged.
- Update `docs/pipeline.md`, `docs/pipeline.zh-TW.md` (including fixing the
  cross-cutting skill count typo `3` -> `4`), `catalog/skills.yml` (`updated:
  "2026-11-27"`), `README.md`, `README.zh-TW.md`, `docs/accepted-source-verification.md`,
  and `docs/glossary*.md` to document Stage 1 three-track discovery
  (`classic-bedrock`, `frontier-recent`, `balanced-dual`), study-type routed
  full-text summaries on `paper-summarize` (7-section empirical contract vs
  5-part theoretical/conceptual/formal/historical contract, with deterministic
  7-slot Hub SQLite mapping when requested), scoped read-only Obsidian vault
  metadata import into Workspace SQLite (`obsidian/import`), workspace `.base`
  + Markdown export packs (`obsidian/pack` under `.research/exports/`), and
  targeted node-span YAML frontmatter updates for valid unique-key mapping
  frontmatter (failing closed without modifying non-mapping, duplicate-key, or
  invalid-YAML frontmatter).

### Fixed

- Remediate P0 schema violation in
  `test-corpus/ai-agents-social-interaction/.paper/lim-2025/claims.yml`:
  transition `C1`–`C5` from `supported`/`draft` (with empty
  `evidence_artifacts`) to `status: "gap"` with concrete `gap_reason`
  explanations detailing the missing full-text body, statistical tables, and
  protocols required under `abstract-only` scope.

## [1.7.24] - 2026-11-27

### Changed

- Align the `academic-writing-skills` cache version with the merged `1.6.0`
  manifest at `3bb7c4557d95353190f0293303fbe25e65974987` (incorporating PR #54
  `v1.5.0` pre-draft alignment blueprints / scientific figure standards / anti-miss
  ledger and PR #55 `v1.6.0` guided 5-step Results arc, second-wave AI-tell &
  flow upgrades, Antigravity host & flat-shim documentation, LaTeX/Word/figure
  linters, and 24 standalone Before/After examples); record its exact tree,
  manifest blob, and bytes in the manifest-only observation.
- Synchronize observation provenance notes, bilingual glossary version labels,
  and exact-identity regression expectations. Historical accepted-source pins
  (`1.3.24`) remain unchanged.

## [1.7.23] - 2026-11-25

### Changed

- Align the research-workspace cache version with the merged Hub `0.5.36`
  manifest at `353c11565ba405852778d285dc14fdc0ef1a869d` (incorporating PR #294
  MCP stdio guard / Zotero local API reconnect / NLM cookie refresh, PR #295
  bottom-left Integrations & setup UI / NLM login controls / browser
  auto-reconnect / `#288` portable Markdown export, and PR #296 verified-only
  BibTeX export guidance on `literature-triage-matrix`, resolving
  `WenyuChiou/ai-research-skills#49`); record its exact tree, manifest blob,
  and bytes in the manifest-only observation.
- Synchronize `catalog/skills.yml` (`literature-triage-matrix` optional
  `.research/literature_matrix.bib` output), observation guidance, bilingual
  glossary version labels, and exact-identity regression expectations.
  Historical accepted-source pins (`0.5.20`) remain unchanged.

## [1.7.22] - 2026-11-24

### Changed

- Align the research-workspace cache version with the merged Hub 0.5.35
  manifest at `0f9f6929f9cd217b791ae8538175dc7f9df68aed` (incorporating
  bilingual README refinement, fail-closed CI path routing, and Host-Agent-first
  skill refactoring); record its exact tree, manifest blob and bytes in the
  manifest-only observation.
- Synchronize observation guidance, bilingual glossary version labels and
  exact-identity regression expectations. Historical accepted-source pins,
  human verification dates and floating source refs remain unchanged.
- This is catalog cache metadata, not a package release, installed-host
  upgrade or renewed scientific/source-content acceptance.

## [1.7.21] - 2026-10-30

### Fixed

- Clarify the bilingual install guide: Hub CLI is needed only for selected
  operations that invoke its commands, not native Codex or Claude Code
  literature discovery or reading. Preserve shared research/source-audit rules.
- Add offline documentation regressions for this conditional prerequisite;
  these checks do not establish host loading or model behavior.

## [1.7.20] - 2026-10-29

### Fixed

- Align the research-workspace marketplace cache version with Hub 0.5.23.
  Record only the manifest observation at commit `9cbf601`; this does not
  advance accepted-source content or establish installed host behavior.

## [1.7.19] - 2026-10-29

### Fixed

- Align the research-workspace marketplace cache version with Hub 0.5.22.
  Record only the manifest observation at commit `929904b`; this does not
  advance accepted-source content or establish installed host behavior.

## [1.7.18] - 2026-10-28

### Fixed

- Align research-workspace with accepted upstream plugin 0.5.20 at
  `773650343f638295f96d0fb53bebf145a30e86c7`; refresh the exact source commit/tree,
  marketplace cache-buster, current bilingual references and active test guards.
- Preserve the previous 0.5.18 source-review record intact in history, along
  with prior verification dates and every other plugin/source identity.
- Keep all twelve skill identities and artifact contracts unchanged. This
  catalog-only alignment does not publish a Python wheel, run a research
  workflow or establish cross-agent functionality beyond the hosts checked.

## [1.7.17] - 2026-10-28

### Fixed

- Align research-workspace with the accepted upstream plugin manifest 0.5.18
  at `c1ab382e1bc4bfdb1d5df6a230d1ab4509a50d2a`, replacing the stale 0.5.14
  marketplace version and accepted-source commit/tree. Preserve the default
  `master` ref, all twelve skill identities and existing artifact contracts.
- Synchronize current bilingual source references and catalog-version labels;
  retain historical verification dates and every other plugin/source record.
- Advance the active source guards and acceptance-history record together,
  preserving the preceding 0.5.14 review and its evidence as explicit history.
- Keep version domains separate: research-workspace 0.5.18 is the plugin
  manifest version, while the Python project remains 1.2.0. This catalog-only
  correction does not publish or install a Python wheel, invoke a live research
  workflow, or establish scientific quality.

## [1.7.16] - 2026-10-28

### Changed

- Align academic-writing-skills with accepted release 1.3.24 at
  `586a5aa5cce3c32eb69629bfc0a631e95867c769` (upstream PR #46), including
  the preceding 1.3.23 research-identity and concern-closure clarifications.
- Refresh only the writing plugin version, immutable source commit/tree and
  bilingual assessment. The result-to-explanation check stays inside the existing
  reader walkthrough and cold-reader procedure, preserving useful short prose
  and rejecting invented mechanisms or connector-only repairs.
- Record verification limits: 347 source tests passed, two Windows symlink
  privilege skips, 27 bundled checks and a 52-file adapter round-trip. Both
  versions met the same 32 local criteria in eight fictional paired requests;
  one anonymous AI reader found no definite obstruction in 16 passages. This is
  not demonstrated improvement, human validation or universal reliability.
- Preserve all other accepted-source records and verification dates. Strict
  live health still reports the pre-existing research-workspace version drift;
  this scoped writing update is not an all-catalog health pass.

## [1.7.15] - 2026-10-26

### Fixed

- Align Stage 1 catalog discovery entrypoints with the existing Hub protocol:
  use available native Codex / Claude Code search and reading capabilities,
  retain source versions, actual reading levels, closest/contrary work and
  unresolved evidence, and keep storage integrations optional.
- Correct abstract-only `paper-summarize` output claims: remote unknown outcomes
  and guarded best-effort local compensation are not atomic cross-system writes.
- Observe merged Hub `068596fa` plugin 0.5.10 for marketplace cache metadata only;
  preserve the accepted `7e046383` snapshot and historical verification dates.
  No canonical skill copy, runtime/host installation or scientific revalidation.

Stage 3a's older auto-selection wording in the pipeline docs is a known separate
follow-up; this Stage 1-only change does not modify that stage or its behavior.

## [1.7.14] - 2026-10-25

### Changed

- Align antigravity-delegate marketplace metadata and accepted source snapshot
  with release 0.1.3 at `49d95696b5393b8faaa472d84e999c75ca5cdeff`
  (upstream PR #3): independent optional `--effort`, alone or with
  `--model`, including Argon selection; no default, permission or global
  settings change. Native CLI validates model-specific effort support.
- Refresh only that source assessment and current bilingual catalog labels.
  Preserve other accepted identities, historical dates and manifest-only
  observations. Two pytest tests and 62 synthetic assertions per wrapper passed;
  native metadata lists Argon, without live generation or renewed reliability proof.

## [1.7.13] - 2026-10-25

### Changed

- Align codex-delegate marketplace metadata and accepted source snapshot with
  release 0.1.5 at `5592763dcca0cf25cc841c0806d7b328886e8e73` (upstream PRs #14–#15).
  This collects previously merged patches including optional service-tier
  pass-through and separates bounded test-session shell startup from unchanged
  wrapper cases; runtime defaults, routing and permissions do not change.
- Refresh only the codex-delegate assessment date and bilingual version notes.
  Retain other accepted source identities, historical dates and manifest-only
  observations; source checks do not establish live model execution or host loading.

## [1.7.12] - 2026-10-24

### Changed

- Synchronize academic-writing-skills 1.3.22 to accepted source commit
  `0cd848b402daadb5a21f3a334c8c534b0dd7ce1b`: scoped comment revisions,
  comparison-layer acceptance, corrected Word selection projection and portable
  Unicode JSON output. Adapter 1.0.0, state 1.1 and six operations are unchanged.
- Refresh only the writing source identity/version/date and bilingual assessment.
  The paired ten-case writing exercise met local criteria in both versions, not
  demonstrated improvement; scope cases remain proposals, not Word/layout proof.
  Source tests passed 339 cases with 2 skipped, plus 27 bundled checks.
- Update catalog version labels to 1.7.12. Preserve other accepted-source pins,
  historical verification dates and the separate manifest-observation contract.

## [1.7.11] - 2026-10-22

### Fixed

- Separate installation checks from opt-in live smoke runs in bilingual entrypoints;
  require preflight and applicable data, cost, and write authorization before live work.
- Clarify that multi-AI plans require Hub CLI only when they call Hub; delegate-only
  plans still require available leaf/wrapper tools and authorized runtime preflight.

- Align Zotero marketplace metadata to source-manifest version 0.4.0 at
  `e390313c82e76856a525e87a0ae2d0281499e3ab`, an unpublished source candidate;
  the latest published Zotero release remains v0.2.0. This is metadata alignment,
  not a Zotero release or a refresh of accepted-source evidence.
- Coordinate research-workspace metadata 0.5.6 with its curator install-path
  correction. Preserve canonical repositories, branch refs, nested Zotero skill
  paths, and immutable accepted-source snapshots; no skill content is vendored.
- Include optional sibling Zotero manifests in offline version-drift checks,
  with deterministic matching, stale-version and absent-sibling regressions.
  These checks do not establish live host loading or installation.
- Separate manifest-only cache-version observations from historical accepted
  source snapshots. Changed metadata requires a matching immutable observation;
  the accepted-source checker, dates, source tables and content guards remain
  unchanged. Manifest evidence never promotes source or runtime acceptance.

## [1.7.10] - 2026-10-21

### Changed

- Synchronize academic-writing-skills 1.3.21 at accepted source `aff90bc`.
  Integrate workflow input/action/output continuity, configuration versus repeated
  actions, and conditional/diagnostic branches into existing writing guidance.
- Refresh only that source's immutable commit, tree and plugin-version evidence,
  plus bilingual current-version labels. Preserve other source identities and
  historical human verification records. The twelve-case candidate-only batch
  does not establish comparative improvement or human comprehension.

## [1.7.9] - 2026-10-19

### Changed

- Synchronize academic-writing-skills 1.3.20 at accepted source `d438241`.
  The existing display/SM guide now explains supplementary reader functions,
  preserves clear references, and distinguishes inference and variation levels.
- Refresh only that source's immutable commit and plugin-version evidence.
  Retain all other source identities, researcher verification dates, schemas,
  and runtime operations. The bounded forward test and targeted over-edit check
  are not a paired improvement or scientific-quality certification.

## [1.7.8] - 2026-10-19

### Changed

- Synchronize academic-writing-skills 1.3.19 at accepted source `6162cbc`.
  Include 1.3.18's paragraph-opening outline guidance and 1.3.19's layered
  explanation, all-section continuity, and inference-preserving controls.
- Refresh only that source's commit/version/date evidence and bilingual
  assessment. The single paired prose run met 72/72 criteria in both versions;
  no improvement or efficiency gain is claimed. Keep the additional first-use
  correction distinct from first-pass evidence and human-reader validation.
- Align the catalog version and bilingual glossary labels. Other source pins,
  researcher verification records, runtime operations and approved images remain
  unchanged. Source checks are not live host or scientific certification.

## [1.7.7] - 2026-10-17

### Changed

- Synchronize codex-delegate 0.1.3 (accepted at `73eb7d8`) and
  antigravity-delegate 0.1.2 (accepted at `6dbe89d`). codex-delegate adds an
  optional `--effort` / `-Effort` (default from `CODEX_DELEGATE_EFFORT`) that
  passes `-c model_reasoning_effort=<level>`, and result.json reports
  `reasoning_effort`; antigravity-delegate adds an optional `--model <id>`
  passed through to agy. Without the flag (or, for codex-delegate,
  `CODEX_DELEGATE_EFFORT`), each CLI's own configured default applies, and
  neither wrapper names a default model. Refresh the marketplace
  versions, immutable source pins, bilingual references and verification
  notes.

- Synchronize codex-delegate 0.1.2, accepted at `8207498`: the wrappers no
  longer pass a built-in `-m gpt-5.5` (HTTP 400 on accounts without it), so
  Codex uses its own configured default unless `--model` / `-Model` is given;
  `model_used`, the `[MODEL_USED]` log line and `.done` then report
  `codex/default`. Refresh the marketplace version, immutable source pin,
  bilingual references and verification dates.

- Synchronize academic-writing-skills 1.3.17 after upstream PR #36 was
  accepted at `06fbdfd`. Refresh the target marketplace version, immutable
  source pin and bilingual references. README openings now name supported
  agent clients and omit the tests badge; approved graphics, internal CI
  and writing/review behavior remain unchanged.

- Synchronize academic-writing-skills 1.3.16 after upstream PR #35 was
  accepted at `2e72d7a`. Refresh its marketplace version, immutable source
  snapshot and bilingual assessment references. The source adds workflow
  covers, a social preview and concise bilingual READMEs; writing/review
  behavior and the runtime file closure are unchanged.

- Synchronize academic-writing-skills 1.3.15 after upstream PR #34 was
  accepted at `b5b9c40`. Refresh its marketplace version, immutable source
  snapshot and bilingual workflow descriptions. The source adds staged
  coverage records and shared terminology safeguards; paired synthetic prose
  results were unchanged (8/8 versus 8/8), not evidence of improved quality
  or efficiency. Catalog checks do not certify live host loading.

- Synchronize academic-writing-skills 1.3.14 after upstream PR #33 was
  accepted at `ac45259`. Refresh its marketplace version, immutable source
  snapshot and bilingual assessment rows only. The source adds contextual
  evidence cases and narrow provenance checks; this does not certify
  diagnostic improvement, research quality or live host loading.

- Synchronize academic-writing-skills 1.3.13 after upstream PR #32 was
  accepted at `2732ed8`. Update only its marketplace version and immutable
  source-layout/manifest snapshot; other plugin identities remain unchanged.
  Upstream adds limitations, Results orientation, and terminology safeguards.
  This snapshot does not certify research quality or live host loading.

- Refresh the academic-writing-skills marketplace version and commit-bound
  source snapshot to upstream 1.3.12 at `dc70625`. Across 1.3.10–1.3.12, the
  source adds context-sensitive noun-chain and cross-disciplinary clarity
  guidance, an on-demand independent-reader guide, and a checklist routed only
  for supplied rubrics, coded reviews, or version comparisons. The portable
  adapter remains v1.0.0 with state schema 1.1 and unchanged operation
  signatures; the source check covers manifest and layout, not live host
  loading, general comprehension, or research quality.

- Synchronize academic-writing-skills from the prior catalog release's 1.3.7
  through 1.3.17. The 1.3.9 snapshot at `edc5ede` adds adjacent-sentence
  reader-continuity checks and limitation triage; the later accepted updates
  are detailed above. Refresh the commit-bound snapshot and bilingual
  assessment, README and install references without claiming live loading.

### Fixed

- Make installer contract tests use Git for Windows Bash and MSYS-compatible
  script paths on Windows, with the native PATH separator for command doubles.
- Restore UTF-8 bytes in this changelog after the 1.3.12 catalog sync.

### Added

- Repository-local code-review rules for catalog/source identities, integration
  contracts, bilingual parity and verification limits; every PR merge requires
  separate explicit user consent after reviewing changes and actual tests.

## [1.7.6] - 2026-10-07

### Changed

- Synchronize academic-writing-skills to the reviewed 1.3.7 release and its
  commit-bound source snapshot. Sentence-frame-family and connective diagnostics
  remain contextual; necessary order and deliberate parallelism are preserved.
  This catalog update does not certify general prose quality or live host loading.
- Update bilingual catalog/version references without changing skill counts,
  plugin names, source refs, other plugin versions, or existing unreleased work.

## [1.7.5] - 2026-10-07

### Changed

- **`zotero-skills` plugin pin `0.3.0 → 0.3.1`** in `marketplace.json` (and
  catalog `metadata.version 1.7.4 → 1.7.5`). The source repo merged PR #8 to
  `master` (`f5772f8b`); `.claude-plugin/plugin.json` now reports version
  0.3.1. Under `ref:master` pinning the `marketplace.json` version string is
  the only cache-buster, so the pin moves with the source `plugin.json`
  bump; `check_skill_health.py`'s `plugin_version_drift` check confirms the
  match. The catalog `description` field is already verbatim-identical to
  the 0.3.1 `plugin.json` description, so no text change was needed there.

### Fixed

- zotero-skills 0.3.1: attach_pdf sends a bare filename; it failed on every
  call in 0.3.0 (WenyuChiou/zotero-skills#8).

## [1.7.4] - 2026-10-07

### Changed

- Synchronize the `academic-writing-skills` marketplace version from 1.3.4 to
  1.3.6 for the released first-draft execution and handoff acceptance checks.
  Its source remains upstream `main`; plugin names, refs, other versions, and
  existing unreleased catalog changes are unchanged.

## [1.7.3] - 2026-10-05

### Changed

- Synchronize the `academic-writing-skills` marketplace version from 1.2.0 to
  1.3.4 so installers receive the current pre-draft paragraph-logic and
  evidence-led Results guidance. The upstream source remains `main`; no plugin
  is added or removed, and other plugin versions are unchanged.

## [1.7.2] - 2026-10-01

### Changed

- Synchronize the `academic-writing-skills` marketplace version from 1.1.6 to
  1.2.0 so installed clients receive the scope-aware writing checks. The source
  remains the upstream repository's `main` branch; no plugin is added or removed.

## [1.7.1] - 2026-10-01

### Changed

- **`zotero-skills` plugin pin `0.2.0 → 0.3.0`** in `marketplace.json` (and
  catalog `metadata.version 1.7.0 → 1.7.1`). The source repo merged PR #6 to
  `master` (`5b219747`); `.claude-plugin/plugin.json` now reports version
  0.3.0. Under `ref:master` pinning the `marketplace.json` version string is
  the only cache-buster, so the pin moves with the source `plugin.json`
  bump; `check_skill_health.py`'s `plugin_version_drift` check confirms the
  match. The catalog `description` field was also synced verbatim to the
  0.3.0 `plugin.json` description.

  Capability changes in 0.3.0:

  | Area | What changed |
  |---|---|
  | Credentials | New `credentials_status()` reports which credential source is active. |
  | Restore | New `restore_item()` / `restore_items()` pull trashed items back out of Zotero trash. |
  | PDF attach | New `attach_pdf()` writes to a safe, short temp filename, sets a readable title, and raises on failure instead of failing silently. |
  | Duplicate merge | New `merge_duplicates()` reproduces the core of a Zotero desktop merge over the Web API, not all of it: it refuses a self-merge or child or trashed items, refuses DOI/title mismatches unless `require_same_doi=False`, raises `ZoteroWriteError` naming what already happened if a step fails, and ends by trashing the duplicate (recoverable with `restore_item()`). |
  | Triggers | 8 more Chinese and 4 more English trigger phrases (merge, attach, download, trash, metadata fixes). |

  `SKILL.md` adds a capability table and a 'Common false negatives' list: an
  empty shell env var, the read-only `zotero` MCP server (configured
  separately, not bundled), or the missing merge endpoint is not proof a
  task is impossible, and a PDF not found yet does not mean a manual
  download; the key resolves env var, then `~/.claude/.env`, then
  `config.json`.

## [1.7.0] - 2026-08-31

### Added

- Added catalog schema v4 `extensions[]` and the optional
  `agent-collab-harness` v0.4.0 policy/checkpoint extension without changing the
  17-skill core.
- Added a deterministic v3 compatibility view, bilingual agent/harness builder
  guide, current official-project landscape, editable bilingual Mermaid
  architecture/state-machine diagrams, and a 12-case behavior-invariant corpus.

### Changed

- Updated the research-workspace marketplace pin to 0.5.0 for the released
  `research-hub` workflow runtime.
- Marked all retained Gemini verification commands as historical evidence;
  `gemini-delegate` remains absent from active catalog, install, and routing.

### Fixed

- Corrected the English README's stale 16-skill introduction and added an
  explicit boundary between core skills and the optional harness extension.

## [1.6.0] - 2026-08-30

### Added

- Registered the 12th research-workspace skill,
  `research-workflow-orchestrator`, with an eight-stage resumable HITL contract,
  scoped decision gates, provenance state, and MCP/CLI fallback guidance.
- Added schema-v3 lifecycle, workflow-stage, runtime, mutation, human-gate, and
  integration metadata for all 17 active skills.
- Added a report-only monthly health workflow: it checks source lifecycle,
  SKILL frontmatter identity, URL/cache/date drift, uploads artifacts, and opens
  or refreshes one human-review issue. It never auto-fixes, opens a PR, merges,
  publishes, or deletes.

### Changed

- Removed the archived, read-only `gemini-delegate` plugin from the active
  catalog and replaced it with the maintained `antigravity-delegate` bounded
  mechanical lane. Long-context, CJK, research judgment, governance, and final
  review remain with the primary model rather than being reassigned.
- Updated research-workspace to plugin 0.4.0 and academic-writing-skills to
  1.1.6; synchronized catalog metadata, install scripts, bilingual docs, and
  the 17-skill pipeline/social visuals.

### Fixed

- Corrected the previous 15/16-skill artwork drift and added the missing
  `paper-review` plus the new orchestrator to both English and Traditional
  Chinese workflow graphics.

## [1.5.39] - 2026-08-02

### Changed

- Updated the `academic-writing-skills` marketplace cache-buster from 1.1.0
  to 1.1.1 and the catalog metadata version from 1.5.38 to 1.5.39.
- Added selectively loaded equation-notation and derived-display provenance
  review, including symbol-ledger and source-to-claim tracing checks.
- Strengthened prior-comment regression review so author replies and resolved
  threads require verification in the current manuscript and affected
  companion artifacts before an issue is classified as resolved.

## [1.5.38] - 2026-08-02

### Changed

- Updated the `academic-writing-skills` marketplace cache-buster from 1.0.0
  to 1.1.0 and the catalog metadata version from 1.5.37 to 1.5.38.
- Generalized `paper-review` into a cross-disciplinary reviewer that
  progressively loads only the applicable psychometrics and SEM, AI and LLM,
  water and CNHS, flood and hydrodynamics, round, or explicit reviewer modules.
- Expanded the writing-core description to cover extended outlines,
  paragraph contracts, terminology consistency, repeated wording, observable
  stock phrasing, flow, and top-to-bottom review.
- Kept Ethan-style review as an explicit-only overlay rather than a default for
  water or modeling manuscripts, and synchronized the active bilingual catalog
  documentation with that boundary.

## [1.5.37] - 2026-08-02

### Added

- Registered `paper-review` as the second skill shipped by the
  `academic-writing-skills` plugin. The catalog now enumerates 16 skills.

### Changed

- Updated the `academic-writing-skills` marketplace pin from 0.3.0 to 1.0.0
  and the catalog metadata version from 1.5.36 to 1.5.37.
- Replaced the legacy banned-word and fixed-checklist positioning with the
  lifecycle-aware manuscript-integrity core and evidence-safe Ethan-style
  review overlay.
- Synchronized the machine-readable catalog, marketplace documentation,
  bilingual top-level READMEs, skill directory, and verification counts.

## [1.5.36] - 2026-07-16

### Changed

- **`zotero-skills` plugin pin `0.1.0 → 0.2.0`** in `marketplace.json` (and
  catalog `metadata.version 1.5.35 → 1.5.36`). The source repo shipped a
  security & correctness audit release (v0.2.0): hardened shared client (item
  version read from the authoritative Web API, per-item `delete_items` to avoid
  a batch 412, recoverable `trash_item`/`trash_items`, credential precedence
  env → `~/.claude/.env` → `config.json`, write-failure surfacing via
  `ZoteroWriteError`), a SKILL.md agent-safety rules section, corrected
  reference docs, `LICENSE` + `requirements.txt`, and a 59-test suite. Under
  `ref:master` pinning the `marketplace.json` version string is the only
  cache-buster, so the pin moves with the source `plugin.json` bump — keeping
  `test_release_hygiene.py`'s cross-source version-sync check green. The
  frontmatter/marketplace description was also scoped (PDF upload is via raw
  pyzotero, not a tested `ZoteroDualClient` method).

## [1.5.35] - 2026-07-10

### Changed

- **`research-workspace` plugin pin `→ 0.3.17`** in `marketplace.json` (catalog
  `metadata.version 1.5.34 → 1.5.35`). Source repo shipped a codex-fatal YAML
  frontmatter fix. (CHANGELOG entry backfilled — the pin/metadata bump in
  `675fa92` shipped without one, leaving `test_release_hygiene.py`'s
  newest-heading-equals-metadata check red until now.)

## [1.5.34] - 2026-06-30

### Changed

- **`academic-writing-skills` plugin pin `0.2.3 → 0.3.0`** in
  `marketplace.json` (and catalog `metadata.version 1.5.33 → 1.5.34`). The
  source repo shipped a corpus-calibrated content release: a new Study Area
  section checklist, writing principle §1.9 (paragraph-to-question alignment),
  a `style_overrides_customization.md` template, a figure-first Results
  carve-out on §1.1, a reporting-frame exemption on §2.1, and a Field-Native
  Exemptions block (with permitted-but-hedged `novel`/`first` in body sections)
  in `banned_words.md`. Under `ref:main` pinning the `marketplace.json` version
  string is the only cache-buster, so the pin moves with the source
  `plugin.json` bump — keeping `test_release_hygiene.py`'s cross-source
  version-sync check green and ensuring the next install or update re-clones
  the updated skill.

## [1.5.33] - 2026-06-07

### Changed

- **`academic-writing-skills` plugin pin `0.2.1 → 0.2.2`** in
  `marketplace.json`. The source repo shipped writing principle §1.7
  "Emphasis In The Subject (End-Focus)" (a sentence-level extension of
  §1.1 findings-first) in its `references/writing_principles.md`. Under
  `ref:main` pinning the `marketplace.json` version string is the only
  cache-buster, so the pin moves with the source `plugin.json` bump —
  keeping `test_release_hygiene.py`'s cross-source version-sync check
  green and ensuring the next install/update re-clones the updated skill.

## [1.5.32] - 2026-05-28

### Added

- **`docs/RELEASING.md`** — the catalog had no release runbook (unlike
  research-hub). Documents the bump → CHANGELOG-entry-with-footer-link →
  CI-green flow, names the mechanical gate (`test_release_hygiene.py`
  asserts CHANGELOG completeness + version freshness + plugin-version
  sync on every PR), and the plugin-version-bump rule (the
  `marketplace.json` version string is the only cache-buster under
  `ref:<branch>` pinning). Closes the audit's "catalog has no
  RELEASING.md" gap (the gate is "those tests must be green," so no shell
  scaffolding is needed).
- **`scripts/check_skill_drift.py`** — monthly, report-only drift sweep:
  the slow-moving counterpart to the per-PR gate. Owns the checks a build
  shouldn't (flaky/machine-local): `skill_url`/`repo_url` HEAD-request
  reachability, installed plugin-cache top version vs the marketplace pin
  (surfaces the 0.2.0-vs-0.3.16 install-cache staleness the audit found on
  the maintainer's machine), `verified_on` staleness (`--max-age-days`),
  and a CHANGELOG heading↔footer diff. `--strict` exits non-zero on
  drift; default is report + exit 0. Runs via cron / Task Scheduler.
  Network link-checking lives here (report-only) rather than in required
  CI, so transient throttling never blocks a PR.

This is the close-the-loop layer of the 2026-05-28 quality audit: every
load-bearing guarantee the audit found defended only by prose is now
either a per-PR test (1.5.30) or a monthly mechanical sweep (this
release), with the release flow documented end to end.

## [1.5.31] - 2026-05-28

### Fixed

- **`docs/glossary.md` stage map contradicted the canonical pipeline
  (O6).** Stages 4/5/6 read "Design dialog / Implementation
  (orient + replay context) / Cross-cutting delegation (Codex / Gemini
  handoff)" — a stale mapping. README §3 and `docs/pipeline.md` (the
  canonical source) agree on 4 = Build the model, 5 = Run & validate,
  6 = Visualise & interpret. A reader decoding a `*(Stages 3a, 4)*`
  skill tag got the wrong pipeline model. Aligned to canonical + added
  a note that Codex/Gemini delegation is cross-cutting (every stage),
  not Stage 6. Mirrored to `docs/glossary.zh-TW.md` (using the canonical
  Taiwan stage names 設計與建模 / 執行、校正、驗證 / 視覺化與結果解讀).
- **`docs/glossary.md` skill-count inconsistency (O7).** Said "15 skills
  total" but then "13 at T1, 1 at T2" (= 14) with no reconciling note.
  Added: those 14 are the skills audited on the 2026-05-09 verification
  header; `gap-to-topic` (the 15th, added 2026-05-21) was verified
  separately. Mirrored to zh-TW.
- **`docs/pipeline.md` dead anchor (O8).** Intro linked
  `../README.md#pick-your-starting-point`, which no longer exists after
  the README restructure. Repointed to `../README.md#pick-by-goal` (the
  `### Pick by goal` section in README §4). The zh-TW pipeline.md already
  links the correct `#找到你的起點` anchor — EN-only fix.

All three surfaced by the catalog quality audit (2026-05-28).

## [1.5.30] - 2026-05-28

### Added

- **`tests/test_example_artifacts.py`** — closes the catalog's silent-failure
  surface: until now nothing opened the `docs/example-*` artifacts the catalog
  ships (which is how the 1.5.29 dangling `linked_claim: C6` reached users).
  Asserts: every `example-*.yml` parses; every non-null `linked_claim` resolves
  to a real claim id in `example-paper-memory-claims.yml` (the O1 regression
  net); every `figures[].supports_claims` id resolves to a claim (figure↔claim
  reciprocity); the topic-dossier gaps file names its `downstream_consumer` and
  every gap carries a `verdict`.
- **`tests/test_release_hygiene.py`** — closes the version-drift surface. Asserts:
  every `## [x.y.z]` CHANGELOG heading has a matching `[x.y.z]:` footer
  compare-link (and vice versa); versions strictly descend; `marketplace.json`
  `metadata.version` equals the newest heading; the 5-plugin set + semver shape
  are well-formed; and — best-effort, skip-clean on CI — each marketplace plugin
  version matches its sibling source `plugin.json` when that repo is cloned (the
  only cache-buster under `ref:<branch>` pinning). Both test files run on every
  PR via the existing `pytest tests/` CI step — no new wiring.

### Fixed

- **CHANGELOG footer comparison-link backfill (1.5.7 – 1.5.26).** 20 version
  headings rendered as dead, non-hyperlinked text on GitHub because their
  `[x.y.z]:` compare-link footers were never added (drift that accumulated
  silently from 1.5.7 onward — exactly because no test referenced the CHANGELOG).
  All 20 backfilled; `test_changelog_heading_footer_parity` now keeps the footer
  complete on every future release.

## [1.5.29] - 2026-05-28

### Fixed

- **P0 — dangling cross-reference in a shipped example
  (`docs/example-literature-review-deliverable.gaps.yml`).** Gaps G1
  and G2 carried `linked_claim: C6` and `linked_claim: C5`, but this
  synthetic cognitive-biases deliverable ships **no companion
  `.paper/claims.yml`** — the `example-paper-memory-claims.yml` (C1–C5)
  is a different, unrelated example (HydroLLM / water resources). C6
  resolves to nothing anywhere in the corpus, and even C5 was a
  cross-topic mis-link. A researcher copying the example would wire a
  research gap to a claim that doesn't exist — the exact
  producer↔consumer drift the catalog advertises it prevents. Both
  set to `null`, matching the convention `example-topic-dossier.gaps.yml`
  already uses (a gaps file with no same-topic claims companion uses
  `linked_claim: null`). Surfaced by the catalog quality audit
  (2026-05-28); a regression test (`tests/test_example_artifacts.py`)
  ships in 1.5.30 to keep it fixed.
- **P0 — false headline claim in README §5.** "Every shipping skill
  has at least one worked-example file" was untrue: the §5 table is
  organized by **pipeline stage deliverable**, not per-skill, so the
  orchestration / cross-cutting skills (`research-hub`,
  `research-project-orienter`, `research-hub-multi-ai`,
  `notebooklm-brief-verifier`) had no linked artifact despite being
  demonstrated end-to-end. Reworded to "Each pipeline stage's
  deliverable has a worked-example file" (accurate) and added a
  pointer to the committed `test-corpus/` dogfood run that exercises
  those four skills — surfacing already-validated evidence
  (`orientation_memo.md`, `multi-ai-routing-decision.md`, the
  NotebookLM `brief-verify-*.md`) that the README had been ignoring.
  Mirrored to `README.zh-TW.md`.

## [1.5.28] - 2026-05-28

### Changed

- **README opening abstracted — no longer names a specific skill in
  the tagline or "What this is" paragraph.** The 1.5.26 gap-first
  repositioning mentioned `gap-to-topic` twice in the opening (once
  in the tagline, once in "What this is" with a `Stage 2 in the
  8-stage pipeline` callout). Reader feedback: naming a single skill
  in the identity-density opening (a) makes the catalog look like
  "one skill is the whole story" — flattening the other 14 skills
  into supporting cast, (b) creates a maintenance liability if the
  skill is ever renamed, (c) adds friction for new readers who don't
  yet know what `gap-to-topic` is.
  - Tagline now reads "Every candidate thesis topic goes through a
    3-gate decision dossier first" — capability-focused, no skill
    handle.
  - "What this is" now reads "The pipeline opens with a structured
    decision dossier — three gates: open / contribution /
    feasibility" — capability-focused, no skill handle, no
    `Stage 2 in the 8-stage pipeline` callout.
  - Per-skill names continue to appear in §3 Pipeline table,
    §4 Use it trigger table, §4 All-15-skills `<details>` block,
    §5 deliverable table — these are reference contexts where
    naming the skill is the point. Only the opening identity
    paragraphs are abstracted.
- Both changes mirrored to `README.zh-TW.md`.

## [1.5.27] - 2026-05-28

### Removed

- **Two README badges dropped** as overclaiming / off-positioning:
  - `SKILL.md spec compliant` (https://img.shields.io/badge/SKILL.md-spec_compliant-2DA89C)
    — there is no canonical maintained "SKILL.md spec". The original
    `agentskills.io spec compliant` badge was renamed to `SKILL.md` in
    a prior pass to de-emphasize agentskills.io, but the rename
    accidentally produced a self-asserted spec claim with no upstream
    referee. The badge linked to `.research/hermes-compatibility-audit.md`
    even though that audit document is about Hermes runtime
    verification, not about a SKILL.md format spec — link semantics
    didn't match label.
  - `Hermes 0.13.0 skill-load verified` (https://img.shields.io/badge/Hermes_0.13.0-skill--load_verified-2DA89C)
    — the verification covered exactly one skill
    (`literature-triage-matrix`) at the 2026-05-10 audit, when the
    catalog had 14 skills; `gap-to-topic` (the 15th) was added later
    and isn't covered. Hermes is also not a host most readers
    recognize, so the badge functioned as weak trust signal rather
    than credible portability evidence.
- Both badges also conflicted with the 1.5.26 gap-first repositioning:
  the new tagline carries researcher-pain identity, and the badges
  carried agent-infrastructure technical detail. Different audiences,
  diluted the tagline's force.

### Preserved

- `License: MIT` badge kept (the only standard, unambiguous claim
  among the three).
- Cross-runtime evidence preserved at higher resolution **inside §7
  Compatibility** — the table row for Hermes still lists the
  `literature-triage-matrix` audit with all its caveats; readers who
  want runtime evidence see the actual scope, not an oversold badge.

## [1.5.26] - 2026-05-28

### Changed

- **Repositioned the catalog around `gap-to-topic` (the 3-gate
  decision dossier) as the unique differentiator.** Previously the
  README tagline + "What this is" framed the catalog as a generic
  "research workflow" tool — same shape as many AI-for-research
  catalogs. The differentiator that's actually unique is the
  Stage-2 `gap-to-topic` skill, which emits a structured decision
  dossier with three gates (open / contribution / feasibility) and
  gates downstream stages on a candidate clearing all three. New
  tagline leads with the punchier framing: *"a skill catalog that
  won't let you spend 6 months on a research gap that's already
  closed, isn't a real contribution, or isn't feasible."* New
  "What this is" reframes as *"15 skills built around one stubborn
  question most research-AI tools dodge: is this research gap
  actually worth doing?"* Cross-runtime loading (Codex CLI, Gemini
  CLI, Cursor, Windsurf, Hermes, OpenClaw, generic API) demoted
  from identity-claim to capability-line at the end of the
  paragraph. Audience naming (graduate students / PhDs / postdocs /
  research support staff) preserved. The `For literature automation,
  the SKILL.md catalog and the executable research-hub runtime are
  separate layers` runtime-contract sentence preserved verbatim
  (unchanged operator addition).
- **§7 Compatibility — soften remaining `agentskills.io` identity
  references.** Two table rows used `agentskills.io-style hosts` /
  `other agentskills.io hosts` as the audit-cohort name. Renamed to
  `Generic \`SKILL.md\`-loading hosts` / `other \`SKILL.md\`-loading
  hosts` so the catalog's identity stays around the file format
  (the asset) rather than the namesake org/spec. The
  `agentskills.io` spec is still mentioned in `.research/hermes-
  compatibility-audit.md`-linked transcripts; no claim of
  incompatibility, just lower identity prominence.
- Both changes mirrored to `README.zh-TW.md`; same 3 edits with
  technical terms (`gap-to-topic`, `SKILL.md`, `Codex CLI` etc.)
  preserved verbatim in English per locale convention.

## [1.5.25] - 2026-05-26

### Added

- **`docs/examples.zh-TW.md` backfill** — 5 missing per-skill example
  sections added to bring zh-TW examples to parity with the EN file:
  - `## \`gap-to-topic\` — 候選主題的 3-gate 決策檔` (added EN
    1.5.16, missing in zh-TW until now)
  - `## \`research-design-helper\` — Stage 3a 設計簡報` (added EN
    1.5.18)
  - `## \`research-context-compressor\` — Stage 3b 專案 manifest`
    (added EN 1.5.18)
  - `## \`paper-memory-builder\` — Stage 7 論文 memory` (added EN
    1.5.18)
  - `## Stage 4 — 從設計簡報到鷹架程式碼 (cookbook, 兩條路徑)`
    (added EN 1.5.19)
  - Translation via `gemini-delegate`. All skill names, file paths,
    YAML field names + enum values, technical terms (Socratic, BibTeX,
    DOI, arXiv, frontmatter, sentinel, anti-leakage, Likert,
    confounders, etc.), and `.docx` colour names (`Light red`,
    `Light yellow`, `Light green`, `Light grey`) preserved verbatim
    in English per locale convention. Table column headers translated
    (`File` → `檔案`, `What it captures` → `捕捉的內容`, etc.).
    Existing zh-TW sections (`literature-triage-matrix`,
    `academic-writing-skills`, `zotero-library-curator`,
    `paper-summarize`, `把它組起來`, `上面範例**沒**展示的`) preserved
    unchanged.
- Pre-commit fix: Gemini drift detected on review — pre-existing line
  107 had its DOI `doi:10.1175/jhm-d-19-0157.1` truncated to
  `doi:1175/...` (Gemini dropped the `10.` registrar prefix). Manually
  reverted before commit so the diff is pure addition (+123, -0).

## [1.5.24] - 2026-05-23

### Added

- **README `## Contents` table-of-contents** — 8-row numbered link list
  placed between the awesome-agentic-ai-zh callout and `## 1. Install`.
  After 1.5.20–1.5.23 the README reached 8 numbered sections (Install /
  Why / Pipeline / Use it / Examples / FAQ / Compatibility / Limitations)
  plus License; without an anchored TOC, a reader landing from a promo
  post had to scroll past the entire identity card + image to know what's
  in the file. The TOC gives a one-screen overview + jump-to-section
  anchors. Anchors follow GitHub's auto-generated slugs (e.g.
  `#1-install--get-the-skills`, `#3-the-pipeline--what-each-stage-delivers-to-the-next`)
  including the double-hyphen artifact where the section header contains
  an em-dash.
- **`README.zh-TW.md`** mirrored with `## 目錄 (Contents)`, same 8 rows,
  zh-TW anchor slugs (Unicode chars preserved per GitHub's slug
  algorithm, e.g. `#1-安裝-install--取得這套-skills`,
  `#6-常見問題-faq`).

## [1.5.23] - 2026-05-23

### Added

- **README §6 FAQ section** — new section between §5 (See what each
  skill produces) and §7 (Compatibility, was §6). Two pre-empted
  questions, deliberately short to avoid bloating the README:
  - *"Does this work with Chinese-language literature?"* — yes, skills
    are language-agnostic; output language follows the user's prompt;
    NotebookLM / Claude / Gemini all handle Traditional + Simplified
    Chinese.
  - *"How do I export to `.docx` for an advisor?"* — Stage 2 dossier
    and Stage 1–2 literature-review deliverable ship with `.docx`
    generators; direct links in the §5 table. Other stages
    (`design_brief.md`, `project_manifest.yml`, `claims.yml`) emit
    Markdown / YAML; pipe through `pandoc` or Word's "Open Markdown".
  - Both questions surfaced from the 1.5.20 promo cycle pre-flight:
    Taiwan / international researchers ask "中文行不行?" before
    installing anything, and non-AI-using advisors / committees need
    `.docx` not Markdown. Without the FAQ readers bounce off or ask
    in promo-post comments (where the answer doesn't scale).
- **§5 deliverable table — `.docx` inline links** for Stage 1–2 and
  Stage 2 rows (the two stages that currently ship `.docx`
  generators). Format: existing Markdown / YAML link · `.docx` link
  appended in the same cell, so a reader scanning §5 can pick
  Markdown-for-AI or Word-for-advisor in one glance. zh-TW table
  uses the `.zh-TW.docx` variants
  (`example-topic-dossier.zh-TW.docx`,
  `example-literature-review-deliverable.zh-TW.docx`); EN uses the
  base variants. Stages without `.docx` generators (3a brief, 3b
  manifest, 4 cookbook, 7 claims) are not linked — adding empty
  `.docx` cells would imply incomplete coverage; the FAQ answer
  explicitly names the pandoc fallback for those stages.

### Changed

- **Section renumbering**: `## 6. Compatibility → ## 7. Compatibility`,
  `## 7. Limitations → ## 8. Limitations` (both READMEs) to make room
  for the new FAQ at §6. Internal anchor links updated correspondingly:
  the "What this is" identity card line 18 now points to
  `(#7-compatibility)` (EN) and `(#7-相容性-compatibility)` (zh-TW)
  instead of `#6-`. No other internal cross-references touch these
  sections.

## [1.5.22] - 2026-05-23

### Added

- **README §4 `### Already use Zotero / Obsidian / NotebookLM?`
  callout** — surfaces `research-hub`'s library-management integration
  loop as its own subsection in §4 (between the trigger table and the
  `All 15 skills` `<details>` blocks). Previously this integration story
  lived in a single line buried inside the 11-skill bullet list
  (`research-hub — search, ingest, organise papers across Zotero /
  Obsidian / NotebookLM`); readers arriving from the 1.5.20 promo cycle
  (which calls out the 4-tool loop explicitly) had no matching §-level
  landing point. The callout addresses three things in one block:
  - **What the loop is** — *search new literature (arXiv, Semantic
    Scholar) → Zotero metadata + ingest → per-paper notes synced to
    Obsidian → NotebookLM briefs verified against source bundles.*
  - **Optionality (critical correction)** — all three tools (Zotero,
    Obsidian, NotebookLM) are **optional**; `research-hub` adapts to
    whichever subset the user has connected, or runs in sample-dashboard
    mode with none. The previous bullet-list line implied the
    integration required all three.
  - **Skill route vs MCP route distinction** — the integration runs on
    the `research-hub` Python CLI (`pip install research-hub-pipeline`),
    not on third-party MCP servers. Independent MCP servers
    (`paper-search-mcp`, Zotero / NotebookLM MCPs) coexist for readers
    who already use them: skills orchestrate workflows, MCPs give raw
    tool access. The `research-hub` CLI itself also exposes an MCP
    interface (`research-hub serve`) for hosts that prefer MCP
    integration; this is one tool, two interfaces.
  - Closes with a direct link to the
    [research-hub project README](https://github.com/WenyuChiou/research-hub)
    so a reader who wants tool-by-tool setup detail lands on the source
    repo's own onboarding, not on a SKILL.md sub-page.
- **`README.zh-TW.md` mirror** — Traditional Chinese version of the
  same callout. All technical terms (`research-hub`, MCP server names,
  `paper-search-mcp`, `research-hub serve`, `pip install
  research-hub-pipeline`, sample-dashboard mode) preserved verbatim in
  English per locale convention; surrounding narrative translated.

### Changed

- **`research-hub` in §4 `All 15 skills` `<details>` summary header is
  now a hyperlink** to the project root
  (`https://github.com/WenyuChiou/research-hub`). Previously the term
  was a `<code>` span with no `<a>` wrapper; the 11 skill bullets
  inside the `<details>` block link to per-skill SKILL.md sub-pages,
  but the project root (which renders the upstream README with full
  setup + end-to-end demos + MCP integration docs) had no surfaced
  link path from the catalog README outside the collapsed clone block
  in §1. Now a reader hovering on the section header for "11 skills
  from research-hub" can one-click into the project itself, not just
  the sub-pages. Same change applied to `README.zh-TW.md`.

## [1.5.21] - 2026-05-23

### Changed

- **README §5 "See what each skill produces" — bullet list → direct-link
  table.** Previously the section was 7 descriptive bullets pointing at a
  single `docs/examples.md` link; readers wanting to *see* the actual
  artifact (a topic dossier, a design brief, a project manifest, a
  claims roster) had to click `docs/examples.md`, scroll to the relevant
  section, then click again. Two clicks of friction per artifact, on
  the section that exists specifically to lower friction. With 1.5.20's
  promo cycle calling out the four named deliverables (gap decision
  table / design brief / project manifest / paper claim roster), the
  landing path from a Threads / X post → repo → §5 → actual artifact
  needs to be one click, not three.
  - **`README.md` §5 restructured into a 6-row table** with three
    columns: Stage / What the skill produces / Example file. Every
    bullet now resolves to a direct link to the artifact file in
    `docs/` (`example-literature-review-deliverable.md`,
    `example-topic-dossier.md` + `.gaps.yml`, `example-design-brief.md`,
    `example-project-manifest.yml`, `example-design-to-build.md`,
    `example-paper-memory-claims.yml` + `figures.yml`). The descriptive
    text per row carries the *schema feature* that makes the artifact
    distinctive — the 3-gate decision (open / contribution /
    feasibility) for Stage 2; the Socratic-walked five-segment shape
    for Stage 3a; `provenance.from_gap` for Stage 3b; the `status: gap`
    anti-leakage rule for Stage 7. A reader can now scan the table,
    pick the artifact closest to what they care about, and land on it
    in one click. The narrative tour link at the bottom
    (`docs/examples.md`) is preserved for readers who want the per-skill
    input/output context.
  - **`README.zh-TW.md` §5 mirrored** with the same 6-row table
    structure. All 8 example file paths are byte-identical to EN (no
    `.zh-TW` variants exist for example YAMLs); the descriptive column
    is translated to Traditional Chinese with technical terms
    (`provenance.from_gap`, `status: gap`, `anti-leakage`, sentinel,
    Socratic) preserved verbatim per the locale convention.

### Fixed

- **README §5 click-depth** for the four named deliverables emphasised
  in the 1.5.20 promotional copy. The bullet→table change cuts two
  clicks of friction per artifact, aligning the README's actual click
  path with the promo copy's implicit promise that the deliverables
  are *seeable*, not just *describable*.

## [1.5.20] - 2026-05-23

### Added

- **`docs/img/pipeline-overview.png`** regenerated from the existing
  `docs/img/pipeline-overview-prompt.md` English prompt block.
  Replaces the 2026-05-12 PNG which had drifted: previous subtitle
  read *"14 AI skills"* (now 15), bottom badge read *"14 skills total
  / 10 from research-hub"* (now 15 / 11), Stage 2 chip row had 4
  chips missing `gap-to-topic` (now 5 chips with `gap-to-topic`
  inserted between `literature-triage-matrix` and `research-hub`).
  All other stage chips, the cross-cutting band, icon styles, fonts,
  color palette, and dotted-line routing preserved verbatim per the
  reference-image + diff regeneration approach documented in the
  prompt file's *Known iteration pitfalls* block.
- **`docs/img/pipeline-overview.zh-TW.png`** regenerated with the
  same 4 fixes plus the Taiwan-localized stage-title labels (chip
  names stay in English per the convention).
- **`docs/img/social-preview.png`** regenerated for the GitHub
  Open-Graph card. Replaces the previous *"13 AI skills for the full
  research workflow"* subtitle (drift) with *"15 AI skills for the
  full research workflow"* (the count `15` rendered in teal #2DA89C
  for visual emphasis), and replaces the 6-stage simplified pipeline
  chain (*Discover → Plan → Build → Validate → Write → Submit*) with
  the 8-stage chain matching the new README §3 narrative
  (*Discover → Find the Gap → Frame → Plan → Build → Run → Visualise
  → Submit*). 8 glyph icons (magnifying glass / table grid /
  light bulb / checklist / wrench / gauge / chart / paper plane)
  connected by thin teal arrows. Left-third title block (`AI` glyph,
  *"AI Research Skills"* title, repo URL footer) preserved.
- **GitHub repo About widget refreshed** (set via `gh repo edit` —
  this is a network-state change visible immediately on the repo
  page, not a file change in this PR but recorded here for
  traceability): description rewritten from *"14 Claude Code skills
  for common research tasks…"* to *"15 Claude Code skills that fix
  five research pain points: state loss across AI sessions,
  hallucinated citations, vague gap analysis, AI-smell prose,
  cross-AI handoff. 5-plugin marketplace, one install."* (aligned
  with the new pain-first README §2). Added three topics:
  `agentic-ai`, `research-workflow`, `multi-agent` (10 existing
  topics retained).

### Changed

- **`README.md` restructured into a 7-section pain-first narrative.** The
  previous `What is this → Install → How to use → Pick by goal → All 15
  skills` flow organised the catalog around its surface area (5 plugins ×
  N skills) rather than what readers actually want to know (what pain
  does this fix? how do I install? what's the workflow?). Three views
  of the same skill list (auto-trigger / goal / source-repo) competed
  without a single load-bearing **pipeline-as-workflow** narrative
  carrying the catalog's identity. The 8-stage pipeline lived only in
  the rendered PNG and `docs/pipeline.md` — invisible to landing-page
  skimmers who read README body text. New structure:
  - **§1 Install — get the skills.** Promoted to first content section
    (was §3). Opens with a 30-second TL;DR (2-line install), then an
    explicit AI-paste hook ("Reading this in Claude / ChatGPT? Paste
    this whole §1 into your assistant and ask 'Install all 5 plugins
    for me and verify.'") so the install block is self-contained for
    AI-assisted onboarding. Keeps the additive 5-step block and `Verify`
    section. Adds a collapsed `<details>` "I'd rather clone the repo"
    block explaining that the catalog is a registry, not a monorepo
    (lists the 5 source repos).
  - **§2 Why this catalog exists.** Five pain points (P1–P5) named
    concretely — *"I keep re-explaining context"*, *"AI cites papers
    that don't exist"*, *"can't tell which gap is worth a thesis"*,
    *"AI-written prose smells like AI"*, *"switching Claude/Codex/
    Gemini wipes my state"* — followed by a three-principle architecture
    table (`Manifests` / `Schemas with anti-leakage` /
    `Character-driven routing`) that maps each principle to the pains
    it solves. Image embed `pipeline-overview.png` moves here from the
    top, so it lands at the moment the reader is being told *what the
    catalog is for*, not as decoration above the install commands.
  - **§3 The pipeline — what each stage delivers to the next.** A
    9-row table covering Stages 1, 2, 3a, 3b, 4, 5, 6, 7, 8 with
    explicit `Output → next stage` columns naming the schema files
    (`topic_dossier.gaps.yml` → `design_brief.md` →
    `project_manifest.yml` → `.paper/claims.yml`). This is the
    **主線 (main line)** — a single load-bearing pipeline narrative
    that previous READMEs delegated entirely to `docs/pipeline.md`.
    Stage 4 explicitly labelled *cookbook* with the path-split rule
    (Claude direct ≤4 files, `codex-delegate` ≥5).
  - **§4 Use it.** Trigger table compressed from 8 rows to 4 (most
    distinctive use cases); the rest moved to
    [`docs/skill-directory.md`](docs/skill-directory.md). Keeps `All
    15 skills` collapsed `<details>` blocks (research-hub / standalone),
    time-cost table, and the Zotero CRUD backup warning.
  - **§5 See what each skill produces.** Pure pointer section — 7
    bullets, each linking to a worked example in
    [`docs/examples.md`](docs/examples.md). No inlined example
    content per the design rule that examples live in `docs/`, README
    only signposts.
  - **§6 Compatibility, §7 Limitations, License** — preserved
    unchanged.
- **"What this is" identity card.** A 6-line plain-text paragraph
  inserted between the language-switcher row and the badges row at
  the top of the README — names the catalog ("5 Claude Code plugins,
  15 skills"), the audience ("grad students, PhDs, postdocs, research
  support staff"), and the agentskills.io compliance + cross-runtime
  loadability in one place. This single block answers *"what am I
  looking at?"* before the reader reaches §1 Install.
- **`README.zh-TW.md` regenerated from scratch via `gemini-delegate`**
  to mirror the new EN structure section-by-section (7 sections + License),
  preserving all skill names, plugin names, file paths, YAML field
  names, YAML enum values, commands, URLs, and brand names in English
  per the locale convention. Stage names in §3 follow the canonical
  Taiwan-localized set (找文獻 / 整理比較、找 gap / 框問題 / 寫計畫 /
  設計與建模 / 執行、校正、驗證 / 視覺化與結果解讀 / 論文撰寫與修改 /
  投稿、回覆審查、收尾) matching the labels rendered in
  `pipeline-overview.zh-TW.png`. P1–P5 translated in natural Taiwan
  voice, not formal academic Chinese, matching the EN's direct
  pain-first register.

### Fixed

- **`docs/img/pipeline-overview.png` subtitle drift** (14 → 15 skills),
  bottom-badge counts (14 → 15 skills total, 10 → 11 from research-hub),
  and Stage 2 chip-row count (4 → 5, adding the missing
  `gap-to-topic` chip). Captured implicitly by the regeneration above
  but recorded here so a future drift-audit can see the deltas
  in one place.

## [1.5.19] - 2026-05-23

### Added

- **Stage 4 design-to-build cookbook published — fills the Stage 3a → 4
  handoff gap.** Stage 4 (*"Design and build the model"*) is intentionally
  not a dedicated skill in this catalog: its input is the Stage 3a
  `design_brief.md` and its output is **code in the operator's project
  repo** (prompt files, runnable scripts, analysis modules, a test
  harness), not a YAML manifest with a fixed schema. A skill-shaped
  abstraction would over-constrain that output. Until now the handoff
  was operator-glue without a worked example; this release adds a
  cookbook documenting it.
  - **`docs/example-design-to-build.md`** — A pedagogical cookbook
    that takes the existing `example-design-brief.md` (1.5.18) as its
    shared starting point and shows **two paths** for producing the
    Stage 4 scaffold:
    - **Path A — Claude-direct** (no codex): for scaffolds ≤ 4 files
      OR judgment-heavy work (architecture decisions, library picks,
      tight prompt-shape iteration). Uses Claude's `Write` / `Edit`
      tools in-conversation; acceptance is `python -m py_compile` +
      a mock-API smoke test + diff review.
    - **Path B — `codex-delegate`** (with codex): for scaffolds ≥ 5
      files AND a stable pattern (parameterised test skeletons,
      baseline variants, scripted directory layout). Includes a
      complete codex brief template (`.ai/codex_task_stage4_scaffold.md`
      shape) listing exact file paths and acceptance commands; the
      wrapper invocation; the `.result.json` inspection step; the
      mandatory `code-reviewer` gate per CLAUDE.md trigger #1
      (≥ 5 files).
    - Decision table mapping scaffold characteristics to the right
      path (file count, judgment density, pattern stability,
      mixed-work split rule).
    - Anti-patterns table covering the failure modes the cookbook
      prevents: skipping the brief re-read; sending Codex an
      open-ended scaffold prompt (F11 over-application risk);
      letting Codex implement business logic in the first pass;
      committing scaffold without a `code-reviewer` run; mixing
      scaffold and business-logic work in one commit.
- **`docs/examples.md`** — New `## Stage 4 — design brief to
  scaffolded code (cookbook, two paths)` section inserted between
  the Stage 7 section and the "Putting it together" section, with
  the same two-path decision table and a pointer into the full
  cookbook. Surfaces the cookbook from the catalog's main examples
  index so a researcher browsing the per-stage examples sees Stage
  4 has documented coverage even though the form is a cookbook
  rather than an artifact file.

### Changed

- **`.claude-plugin/marketplace.json`** — `metadata.version`
  `1.5.18 → 1.5.19`. No plugin version changes (documentation-only
  release).

## [1.5.18] - 2026-05-23

### Added

- **Three new catalog examples published — Stage 3a, Stage 3b, and
  Stage 7 outputs.** Prior catalog example coverage was uneven:
  `example-literature-review-deliverable.*` and `example-topic-dossier.*`
  covered Stages 1–2, but the planning and writing skills downstream of
  Stage 2 had no standalone example artifact. A reader who landed on
  the catalog without intending to run the full pipeline could not
  preview what `research-design-helper`, `research-context-compressor`,
  or `paper-memory-builder` actually produce. This release adds
  per-stage example artifacts so each skill's output is inspectable
  in isolation.
  - **`docs/example-design-brief.md`** — `research-design-helper`
    Stage 3a output for a `conditional-go` candidate carried over
    from the existing `example-topic-dossier.gaps.yml` (Candidate
    `G2`, socio-hydrology framing). The frontmatter shows three
    skill features simultaneously: `source` + `gap_verdict` for the
    v0.3.12+ provenance wire back to the dossier; `placeholder_segments:
    [2, 3, 4]` for the v0.3.15+ machine-flag that downstream tools
    use to refuse to gate real research on AI-generated stub content;
    and §0 auto-pre-fill in segments 1 and 5 contrasted with
    dialog-only segments 2-4.
  - **`docs/example-project-manifest.yml`** — `research-context-compressor`
    Stage 3b output that mirrors the design brief's sharpened research
    question into the manifest's `research_question` field and copies
    the design brief's `source` into `provenance.from_gap` (v0.3.12+
    wire registered in research-hub `docs/research-workspace-manifest.md`).
    Empty descriptive fields (`tools: []`, `datasets: []`) honour the
    compressor's "empty manifest field is better than an invented one"
    rule rather than fabricating context that the upstream brief
    does not warrant.
  - **`docs/example-paper-memory-claims.yml`** +
    **`docs/example-paper-memory-figures.yml`** —
    `paper-memory-builder` Stage 7 output illustrated against the
    publicly cited Kizilkaya et al. 2025 *Toward HydroLLM* paper
    (already in `example-topic-dossier.bib`; the cross-link lets a
    reader follow the same paper from the Stage 2 dossier through to
    its Stage 7 paper-memory). The claims file demonstrates the
    anti-leakage rule in action (claim C5 — a scope limitation the
    abstract alone cannot back — carries `status: gap` + a non-empty
    `gap_reason`); the figures file demonstrates the v0.3.16+
    `embedded-in-manuscript` `file:` sentinel. The claims are
    abstract-level because the example is built from the public
    abstract, not the full manuscript — a real
    `paper-memory-builder` run against the full paper would produce
    more granular Methods / Results claims with concrete figure
    paths.

- **`docs/examples.md` — three new sections.** One per new example
  family (`## research-design-helper — Stage 3a design brief`, `##
  research-context-compressor — Stage 3b project manifest`, `##
  paper-memory-builder — Stage 7 paper memory`), each showing the
  Input shape, Output schema-feature table, and cross-references to
  the upstream example artifacts. The sections are placed between
  the existing `## gap-to-topic` section and the closing
  `## Putting it together` synthesis paragraph, preserving the
  pipeline-stage ordering of the existing document.

- No `marketplace.json` plugin version changes — this release adds
  catalog-side documentation only; no upstream plugin code shipped.
  Catalog metadata version `1.5.17 → 1.5.18`.

## [1.5.17] - 2026-05-23

### Changed

- **Two upstream plugin bumps propagated: `academic-writing-skills`
  `0.2.0 → 0.2.1` and `research-workspace` `0.3.15 → 0.3.16`.**
  This release bundles the producer-side and consumer-side halves of a
  single cross-plugin contract fix surfaced by the 2026-05-23 Stage 7-8
  dogfood (`paper-memory-builder` → `academic-writing-skills` claim
  handoff). The two plugins ship in lockstep here because the dogfood
  identified one friction split across them; shipping either alone
  would leave the chain partial.
  - **`academic-writing-skills 0.2.1` (PR #6, `5a1cbe0` on `main`)** —
    `references/claim_evidence_audit.md` gains a `## When .paper/claims.yml
    is present (schema-aware audit, v0.2.1+)` section. Before this PR,
    the skill's `SKILL.md` description said *"use `.paper/claims.yml`
    as ground truth instead of re-reading the manuscript"*, but the
    actual workflow reference (`claim_evidence_audit.md`) had no
    mentions of any schema field. A consuming agent walking the
    reference would either re-read the manuscript (defeating the
    contract) or guess the field-to-column mapping. The new section
    maps `claims[].sentence_in_manuscript` → "Claim" column,
    `claims[].evidence_artifacts` + `figure_or_table` → "Evidence
    Source", `claims[].status` → "Certainty Allowed", and
    `claims[].risk` → "Problem"; it also documents the
    `status → certainty allowed` enum mapping and the four
    audit-driven status transitions
    (`draft ↔ supported`, `draft → gap`, `any → rejected`). The fix is
    pure additive — readers without `.paper/claims.yml` follow the
    pre-existing generic-audit workflow unchanged.
  - **`research-workspace 0.3.16` (research-hub PR #100, `d45acac` on
    `master`)** — `paper-memory-builder` documents two
    producer-side improvements that the same dogfood identified:
    - `references/yaml-schemas.md` adds a `### file: sentinel values
      (v0.3.16+)` section recording three documented sentinels for
      `figures[].file` when the figure is embedded inside the
      manuscript with no separable source file:
      `embedded-in-manuscript`, `embedded-in-supporting-information`,
      and `embedded-in-presentation`. The dogfood used the first
      sentinel for all 10 LLM-ABM manuscript figures; without
      documentation, downstream consumers would have no way to
      distinguish an honest sentinel from a typo. The section also
      states explicitly that sentinels are a documented limitation
      rather than a permanent solution, leaving room for a future
      pre-processing step that extracts embedded figures to a
      `.paper/figures/` subdirectory.
    - `SKILL.md` adds a `### Scanning the paper repo for evidence
      artifacts (v0.3.16+)` sub-section under Inputs. The previous
      Inputs list described figures and manifest files but did not
      address non-figure evidence (simulation CSVs, analysis scripts,
      drawio sources, reviewer-response artifacts) — exactly the
      artifact types that populate `claims[].evidence_artifacts` for
      a statistical claim like the LLM-ABM chi-squared test (the
      evidence is the per-agent decision log, not a figure). The
      new sub-section lists four typical artifact types with a
      concrete YAML example mirroring the dogfood C8 claim
      (CSV + script + manuscript anchor).

- **`catalog/skills.yml` `verification_notes` appended for the two
  changed skills** (`paper-memory-builder` + `academic-writing-skills`).
  `gap-to-topic` is unchanged because PRs #97–#99 made no changes to
  that skill itself; its notes still end at the v0.3.10 / v0.3.11
  history. (PR #100 in research-hub is a `paper-memory-builder` PR,
  not gap-to-topic.) Both updated skills' `verification_status` stays
  `pass`.

`source.ref` for all plugins remains `master` / `main` (no ref-pinning
introduced). Skill count remains 15. Catalog metadata version
`1.5.16 → 1.5.17`.

## [1.5.16] - 2026-05-23

### Changed

- **`research-workspace` plugin registry version `0.3.12` → `0.3.15`**
  (`.claude-plugin/marketplace.json`). Bundles three upstream
  `research-hub` releases:
  - **PR #97 (v0.3.12 → v0.3.13)** — SKILL.md prose tightenings from
    the v0.3.12 dogfood. `research-context-compressor` `## Outputs`
    section now shows an explicit `provenance.from_gap` example block
    (the wire was registered in the schema doc but the Output example
    didn't show it — F1). `research-design-helper` §0 explicitly
    forbids `_PRE-FILL_`-style annotations in the design_brief file
    content (chat message signals pre-fill, file content stays clean —
    F2).
  - **PR #98 (v0.3.13 → v0.3.14)** — `brief_to_docx.js` ships inside
    `skills/research-design-helper/scripts/` as the sister generator
    to `dossier_to_docx.js`. `design_brief.md` becomes shareable as a
    Word document for advisor / committee review — closes F4 from the
    v0.3.12 dogfood. Not part of the contracted Stage 3a output;
    downstream skills read the `.md`, the `.docx` is human-only.
  - **PR #99 (v0.3.14 → v0.3.15)** — codex review tightenings from
    the independent eval of the v0.3.12-v0.3.14 deliverables. C2:
    new multi-eligible `.gaps.yml` fixture exercises the §0
    "2+ candidates → ask the user" branch (was documented in
    SKILL.md, never run against a real multi-eligible fixture).
    C4: `design_brief.md` frontmatter gains optional
    `placeholder_segments: []` field so dogfood / test-fit content
    can be machine-flagged (downstream tools should refuse to gate
    research on a brief with non-empty list).

- **Codex C1 fix — `docs/examples.md` verdict-shape table.** The
  table previously claimed "each candidate gets one of three outcomes"
  but listed four rows, the fourth being `Not assessed`. Per the
  codex independent review: `Not assessed` is a *gate-cell status*
  inside the scorecard table (a gate skipped because an earlier gate
  failed), NOT a fourth candidate-level verdict. The table is now
  relabeled to make this distinction explicit: three rows for the
  three candidate verdicts (`Do not pursue` / `Worth pursuing
  conditionally` / `Worth pursuing`), and the `Not assessed` row is
  separated under a sub-heading explaining it applies to gate cells
  in the per-candidate scorecard, not the candidate-level verdict.

- **`catalog/skills.yml`** — `research-design-helper` +
  `research-context-compressor` `verification_notes` appended with
  the v0.3.13 / v0.3.14 / v0.3.15 descriptions (`gap-to-topic`
  unchanged — PRs #97–#99 made no changes to that skill itself; its
  notes still end at the v0.3.10 / v0.3.11 history). Both skills'
  `verification_status` stays `pass`.

`source.ref` unchanged (`master`). Skill count unchanged at 11.
Catalog metadata version `1.5.15` → `1.5.16`.

## [1.5.15] - 2026-05-23

### Added

- **`docs/example-topic-dossier.*` published** — six-file example
  deliverable for `gap-to-topic`, matching the existing
  `docs/example-literature-review-deliverable.*` pattern:
  `.md`, `.docx`, `.bib`, `.gaps.yml`, `.zh-TW.md`, `.zh-TW.docx`.
  Copied from the dogfood at
  `~/.claude/audits/dogfood_runs/2026-05-21-gap-to-topic-llm-abm-profiles/`
  (LLM applications in water resources — Candidate 2 conditional-go).
  `docs/examples.md` gains a corresponding section. Catalog users can
  now read what the `gap-to-topic` skill emits without installing.

### Changed

- **`research-workspace` plugin registry version `0.3.10` → `0.3.12`**
  (`.claude-plugin/marketplace.json`). Bundles two upstream
  `research-hub` releases:
  - **PR #95 (v0.3.10 → v0.3.11)** — schema reference for
    `topic_dossier.gaps.yml` refreshed to match what the skill
    actually emits since v0.3.6 (the `--screen` fit-check) and v0.3.9
    (the 7-section reflow): now documents top-level `run_type` /
    `recall` (with full `screen` sub-block) / `pipeline`, plus
    per-gap `open_confidence` / `dead_end_evidence` /
    `borderline_reason` / `verdict` / `verdict_reason`. New
    `downstream_consumer: research-design-helper` top-level key as a
    forward-compat hook. Companion: `gap-to-topic` made discoverable
    in research-hub's own `docs/ai-research-skills.md` (it was
    invisible there since the skill shipped at v0.3.10).
  - **PR #96 (v0.3.11 → v0.3.12)** — Stage 2 → 3a → 3b handoff
    wiring. `research-design-helper` now reads
    `.research/topic_dossier.gaps.yml` as new Input #2: when a recent
    `gap-to-topic` run is present, segment 1 (RQ) is pre-filled from
    the chosen `gaps[].statement` and segment 5 (risks) from
    `open_questions[]` + the specific concern hinted by
    `gaps[].feasibility`. Segments 2–4 (mechanism / identifiability
    / validation) are never pre-filled. Candidate selection is
    verdict-aware (filters `gaps[]` to
    `verdict in {conditional-go, go}`). `design_brief.md` frontmatter
    gains optional `source` (URI-fragment pointer to the chosen gap,
    e.g. `topic_dossier.gaps.yml#G2`) and `gap_verdict` (frozen
    snapshot of `verdict` + first 60 chars of `verdict_reason`) so
    provenance is recorded. Companion fix: `research-context-compressor`
    now reads `.research/design_brief.md` as Input #2 (matching the
    `pipeline.md` contract) and copies the `source` gap-id to the
    manifest's `provenance.from_gap` field (registered in
    `docs/research-workspace-manifest.md` upstream). First cross-skill
    handoff integration test ships at
    `tests/test_handoff_gap_to_topic_design_helper.py`.

- **Catalog drift fixed — `gap-to-topic` now visible in all
  narrative docs.** Since the skill shipped (research-hub PR #93 →
  catalog `1.5.14` via ai-research-skills PR #30), `README.md`
  "All 15 skills" details block claimed
  "11 skills" but only listed 10. `docs/pipeline.md` Stage 2 table
  omitted it. `docs/img/pipeline-overview-prompt.md` Stage 2 chip set
  + 11-skill enumeration omitted it. This PR adds `gap-to-topic` to:
  - `README.md` + `README.zh-TW.md` "All 15 skills" research-hub list
  - `docs/pipeline.md` + `.zh-TW.md` Stage 2 table (and updated Stage 3a
    row to reflect the v0.3.12 `.gaps.yml` handoff)
  - `docs/img/pipeline-overview-prompt.md` Stage 2 chip set + the
    canonical 11-skill enumeration in the regen pre-conditions
  - **Hand-off action (not gating this merge):** `docs/img/pipeline-overview.png`
    and `pipeline-overview.zh-TW.png` need manual regeneration via
    ChatGPT image-gen using the updated prompt. Until that ships, the
    image is one chip behind reality.

- **`catalog/skills.yml`** — `research-design-helper` and
  `research-context-compressor` `verification_notes` appended with the
  v0.3.12 handoff description. `gap-to-topic` `verification_notes`
  appended with the v0.3.11 schema refresh description. All three
  `verification_status` stay `pass`.

`source.ref` unchanged (`master`). Skill count unchanged at 11.
Catalog metadata version `1.5.14` → `1.5.15`.

## [1.5.14] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.9` → `0.3.10`**
  (`.claude-plugin/marketplace.json`). Mirrors upstream `research-hub`
  PR #93, which ships `dossier_to_docx.js` as a first-class artifact
  inside the `gap-to-topic` skill (`skills/gap-to-topic/scripts/`). The
  `.docx` is now a contracted deliverable, not an operator-local
  post-processing step: the script handles Markdown table-separator
  skipping (so `|---|---|` rows do not leak as literal "---" cells in
  Word), bilingual verdict-cell colour coding (light red "do not pursue"
  / "不予推進", light yellow conditional "worth pursuing … only if" /
  "值得推進 … 須其待決條件成立", light green unconditional, light grey
  "not assessed" / "未評估"), and en / zh-TW font auto-selection
  (Microsoft JhengHei when the filename matches `.zh|zh-|zh_|-tw|-cn`,
  Arial otherwise). Prereq: `npm install -g docx` (one-time global) or
  per-skill `npm install docx`. `source.ref` unchanged (`master`); skill
  count unchanged at 11. `gap-to-topic` `verification_notes` in
  `catalog/skills.yml` updated; `verification_status` stays `pass`.
  Catalog metadata version `1.5.13` → `1.5.14`.

## [1.5.13] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.8` → `0.3.9`**
  (`.claude-plugin/marketplace.json`). Mirrors upstream `research-hub`
  PR #92, which reflowed the `gap-to-topic` dossier as a 7-section
  research-grade decision memo: Executive Summary with per-candidate
  verdict cards → Candidate Definitions → per-candidate Decision Scorecards
  → Evidence Base → Gate-by-Gate Assessment (fixed five-field skeleton) →
  Risks & Upgrade/Kill Tests → Recommended Next Steps → reproducibility-log
  Appendix A → file-list Appendix B. `source.ref` unchanged (`master`);
  skill count unchanged at 11. `gap-to-topic` `verification_notes` in
  `catalog/skills.yml` updated; `verification_status` stays `pass`.
  Catalog metadata version `1.5.12` → `1.5.13`.

## [1.5.12] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.7` → `0.3.8`**
  (`.claude-plugin/marketplace.json`). Mirrors upstream `research-hub`
  PR #89, a section-by-section rework of the `gap-to-topic` dossier for
  researcher value: a 5-point Likert Decision scorecard, a "what it would
  contribute" claim and a minimum-validation sketch in Gate 2, design /
  scale / proposal-vs-dissertation feasibility in Gate 3, a
  conditional-recommendation framing in the decision section, and a
  method-note Appendix. `source.ref` unchanged (`master`); skill count
  unchanged at 11. `gap-to-topic` `verification_notes` in
  `catalog/skills.yml` updated; `verification_status` stays `pass`. Catalog
  metadata version `1.5.11` → `1.5.12`.

## [1.5.11] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.6` → `0.3.7`**
  (`.claude-plugin/marketplace.json`). Mirrors upstream `research-hub`
  PR #87, which reworked the `gap-to-topic` dossier to read as a plain
  summary report — the `G1`/`G2` machine codes dropped from the document
  (kept only in `.gaps.yml`), the Decision-scorecard glyphs replaced with
  plain words, the "no-go / go" verdict jargon replaced with plain phrasing,
  and an in-document "What's in this deliverable" index added. `source.ref`
  unchanged (`master`); skill count unchanged at 11. `gap-to-topic`
  `verification_notes` in `catalog/skills.yml` updated; `verification_status`
  stays `pass`. Catalog metadata version `1.5.10` → `1.5.11`.

## [1.5.10] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.5` → `0.3.6`**
  (`.claude-plugin/marketplace.json`). Mirrors upstream `research-hub`
  PR #86, which wired `gap-to-topic` §1 onto the new `search --screen`
  fit-check BM25 relevance gate (research-hub PR #84) — §1 step 1 now runs
  `search --adversarial --screen --json` and builds the matrix and `.bib`
  from the on-topic results only. `source.ref` unchanged (`master`); skill
  count unchanged at 11. `gap-to-topic` `verification_notes` in
  `catalog/skills.yml` updated; `verification_status` stays `pass`. Catalog
  metadata version `1.5.9` → `1.5.10`.

## [1.5.9] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.2` → `0.3.5`**
  (`.claude-plugin/marketplace.json`). Mirrors three upstream `research-hub`
  plugin bumps that iterated the `gap-to-topic` dossier for readability:
  reader-first layout (PR #78), scannability tables incl. a Decision
  scorecard (PR #80), and evidence-strength tags plus an upgrade/kill test
  from a Codex evaluation (PR #82). `source.ref` unchanged (`master`); skill
  count unchanged at 11. `gap-to-topic` `verification_notes` in
  `catalog/skills.yml` updated to record the dossier iteration; the skill's
  `verification_status` stays `pass`. Catalog metadata version
  `1.5.8` → `1.5.9`.

## [1.5.8] - 2026-05-22

### Changed

- **`research-workspace` plugin registry version `0.3.1` → `0.3.2`**
  (`.claude-plugin/marketplace.json`). Mirrors the upstream `research-hub`
  `.claude-plugin/plugin.json` bump (PR #76), which fixed a `gap-to-topic`
  §1 workflow gap — the SKILL.md named `literature-triage-matrix` as the
  default prior-art tool but no §1 step produced its matrix; §1 now has an
  explicit step that runs it. `source.ref` unchanged (`master`); skill
  count unchanged at 11. `gap-to-topic` `verification_notes` in
  `catalog/skills.yml` updated to record the fix and the end-to-end
  re-test on the corrected pipeline (topic: "LLM applications in water
  resources"). Catalog metadata version `1.5.7` → `1.5.8`.

## [1.5.7] - 2026-05-21

### Changed

- **`gap-to-topic` verification status `not_yet` → `pass`, tier `T3` → `T1`**
  (`catalog/skills.yml`). The skill was dogfood-verified end-to-end on
  2026-05-21: a run on the topic "LLM-generated agent profiles in
  agent-based models" produced a complete five-section `topic_dossier.md`
  plus `.bib` and `.gaps.yml` companions matching the dossier template.
  The run surfaced one Gate 1 bug — the `.bib` instruction relied on
  `cite`, which resolves only already-ingested Zotero items — fixed
  upstream in research-hub plugin v0.3.1. YAML-side verification counts
  are now 15 pass + 0 caveat + 0 not_yet (`test_catalog.py` updated).
- **`research-workspace` plugin registry version `0.3.0` → `0.3.1`**
  (`.claude-plugin/marketplace.json`). Mirrors the upstream `research-hub`
  `.claude-plugin/plugin.json` bump (PR #75) that fixed the `gap-to-topic`
  Gate 1 `.bib` instruction. `source.ref` unchanged (`master`); skill
  count unchanged at 11. Catalog metadata version `1.5.6` → `1.5.7`.

## [1.5.6] - 2026-05-21

### Changed

- **`research-workspace` plugin registry version `0.2.0` → `0.3.0`**
  (`.claude-plugin/marketplace.json`). Mirrors the upstream `research-hub`
  `.claude-plugin/plugin.json` bump — research-hub added an 11th packaged
  skill, `gap-to-topic` (a topic-decision dossier that runs a candidate
  research topic through a 3-gate go/no-go test). The registry entry now
  matches the upstream `0.3.0`, so a
  `claude plugin update research-workspace@ai-research-skills` pulls a
  fresh cache that includes the new skill. `source.ref` unchanged
  (`master`); the plugin description is updated 10 → 11 skills.

## [1.5.5] - 2026-05-21

### Added

- **`docs/example-literature-review-deliverable.md` (+ `.zh-TW.md`,
  `.docx`, `.zh-TW.docx`, `.bib`, `.gaps.yml`) — a full
  literature-review deliverable example.** The per-skill entries in
  `docs/examples.md` show output *fragments*; this new file shows the
  consolidated 9-section document the research-hub literature pipeline
  (`search` → `literature-triage-matrix` → `research-design-helper`)
  produces end to end — literature inventory, per-paper summaries,
  cross-paper
  synthesis, tagged research-gap analysis, recommended next step,
  references, and a provenance section. Doubles as a reusable
  section-contract template. Fully synthetic (6 fabricated papers,
  placeholder identifiers) per the catalog's no-real-artifacts policy.
  Markdown + Word, English + 繁中. Ships machine-readable companions
  too — a BibTeX `.bib` (references) and a `.gaps.yml` (structured
  research gaps + open questions). `docs/examples.md` and `.zh-TW.md`
  gain a "Putting it together" pointer section.

## [1.5.4] - 2026-05-21

### Changed

- **`academic-writing-skills` plugin registry version `0.1.0` → `0.2.0`**
  (`.claude-plugin/marketplace.json`). Mirrors the upstream
  `academic-writing-skills` `.claude-plugin/plugin.json` bump
  (Phase 8.1). A 2026-05-21 Phase 9 behavioral verification found the
  `§8 step 10` claim-gap cross-reference (added in the prior
  `academic-writing-skills` release) had shipped to that repo's `main`
  but not to user installs — the plugin cache directory is keyed on
  the version string, and the prior change never bumped it. The
  registry entry now matches the upstream `0.2.0` so a
  `claude plugin update academic-writing-skills@ai-research-skills`
  pulls a fresh cache. `source.ref` unchanged (`main`).

## [1.5.3] - 2026-05-21

### Changed

- **`research-workspace` plugin registry version `0.1.0` → `0.2.0`**
  (`.claude-plugin/marketplace.json`). Mirrors the upstream
  `research-hub` `.claude-plugin/plugin.json` bump (Phase 8 Wave 1).
  A 2026-05-20 dogfood test found fresh `claude plugin install` users
  were still served the pre-Phase-7 cached `0.1.0` skill bundle — the
  `paper-memory-builder` anti-leakage rule (Phase 7 Wave A) and the
  `zotero-skills` shadow removal (Wave C) had shipped to the
  `research-hub` `master` branch but not propagated to installs,
  because the plugin cache directory is keyed on this version string.
  The registry entry now matches the upstream `0.2.0` so a
  `claude plugin marketplace update` pulls a fresh cache. The plugin
  `source.ref` is unchanged (`master`); only the version label moves.

## [1.5.2] - 2026-05-20

### Added

- **Standalone-skills callout in `README.md` + `README.zh-TW.md`** at
  the top of the `## Install` section: explicit list of the 7 of 14
  skills that work immediately with only Claude Code (no Python /
  Zotero / Codex / Gemini CLI setup) — the 6 manifest / triage /
  design skills inside `research-workspace`
  (`literature-triage-matrix`, `research-design-helper`,
  `research-context-compressor`, `research-project-orienter`,
  `paper-memory-builder`, `research-hub-multi-ai`) plus
  `academic-writing-skills`. Closes the "如果其他人只有 Claude
  怎麼辦" question raised during the Phase 5.3.b verification dogfood.

## [1.5.1] - 2026-05-20

### Fixed

- **README badges rendered as literal markdown text instead of shield
  images.** The Phase 6 PR-2 (`v1.5.0`) "badge clutter" cleanup wrapped
  the three badges in `<sub>...</sub>` for smaller font, but per
  CommonMark / GFM rules a multi-line markdown block inside an HTML
  block tag (with no blank line separator) is not processed as
  markdown — so the three badges shipped as literal
  `[![License](...)](LICENSE)` text on GitHub's renderer. Replaced
  the markdown image syntax with equivalent pure-HTML
  `<a><img></a>` inside the same `<sub>` wrapper, on a single line.
  Now the badges render correctly as 3 small shields linking to
  `LICENSE` and `.research/hermes-compatibility-audit.md`. Same fix
  applied to `README.zh-TW.md`. No behavior change beyond the visual
  fix; the link targets are unchanged.

## [1.5.0] - 2026-05-20

### Added

The usability content that the Phase 6 agent-team analysis flagged as
the highest-impact missing pieces. PR-1 (`1.4.3`) shipped only bug
fixes; this minor release adds net-new docs.

- **`docs/verification.md` + `docs/verification.zh-TW.md` § 2026-05-20 Phase 6 post-merge re-verification on v1.5.0** — captures the install round-trip + 14-skill auto-trigger + three dogfood walks re-run against the v1.5.0 (`1b557fc`) HEAD. Phase A passes (5 / 5 ✔ enabled). Phase B strict count 10 / 14 (lenient 13 / 14, one routing overlap with `agent-collab-workspace:agent-task-splitter`, three conservative input-first responses). Phase C three ⚠ partial walks, all gaps roll into the existing Phase 2 hard-gated research-hub backlog. (Originally landed in PR #15 on top of `v1.5.0`; recorded here under the version it actually exercised.)

- **`docs/examples.md`** + **`docs/examples.zh-TW.md`** — synthetic
  deliverable samples for the 4 most-common skills
  (`literature-triage-matrix`: 5-paper × 9-column matrix;
  `academic-writing-skills`: banned-word audit table + reviewer-response
  table; `zotero-library-curator`: preview-only audit report; 
  `paper-summarize`: per-paper Key Findings / Methodology / Relevance
  markdown block). Closes the dogfood-report finding that fresh users
  install on faith without ever seeing what each skill produces.
- **`docs/glossary.md`** + **`docs/glossary.zh-TW.md`** — defines the
  catalog-specific terms used across the docs (plugin vs skill, bare
  name vs qualified name, `.research/` and `.paper/` conventions,
  Obsidian cluster, NotebookLM brief, `research-hub auto`, T1/T2/T3
  verification tiers, skill router, marketplace cache vs
  `~/.claude/skills/`, stage 1–8 phase numbers used in the skill list).
  Closes the dogfood-report finding that 4 of those terms were used
  without definition.
- **README.md + README.zh-TW.md — "Time + cost expectations" table**:
  maintainer-observed wall-time + conversation-turn ranges for the 5
  most common tasks (compare 5 papers, banned-word audit, reviewer
  response, Zotero audit, summarize 5 papers). Closes the dogfood
  finding that the docs gave no time/cost signal.
- **README.md + README.zh-TW.md — Zotero backup callout**: explicit
  "⚠️ Back up before any Zotero CRUD" block before any path that lets
  `zotero-skills` write. Closes the dogfood finding that 800-item
  library cleanup had no backup warning.
- **README.md + README.zh-TW.md — cross-links**: new top-of-page links
  to `docs/examples` and `docs/glossary`; new pointer to
  `docs/pipeline.md` + `docs/glossary.md`'s "Phase numbers" section
  from the All-14-skills section, so the dangling `*(Stages X, Y)*`
  tags now resolve.
- **`docs/install.md` + `docs/install.zh-TW.md` "Worked invocation
  examples"**: concrete recipes for `codex exec`, `gemini`, and Cursor
  rules-dir layout. Closes the per-host F3 gap (mechanism table was
  present in 1.4.x but no concrete invocation snippets).

### Changed

- **`docs/verification.md` + `docs/verification.zh-TW.md` — zotero-skills
  shadow collision workaround section rewritten** in plain language
  with a concrete `Skill(skill="zotero-skills:zotero-skills")` worked
  example and a clear explanation of when to use the qualified form
  vs the bare form. The 1.4.x version was honest but used too much
  jargon — fresh users could not act on it. (Underlying collision
  remains; the real fix is still Phase 2-gated.)
- **README.md + README.zh-TW.md — badge placement**: the 3 compatibility
  badges (MIT, agentskills.io, Hermes verified) moved from above the
  tagline into a `<sub>` block below the language selector. The
  promotional-feel-at-the-top issue flagged by the dogfood report;
  badges still verifiable, just less prominent.

### Out of scope for this release (Phase 2 hard-gated, unchanged)

- SKILL.md `description` rewrites in `WenyuChiou/research-hub` for
  auto-trigger keyword overlap (research-hub, paper-memory-builder,
  research-design-helper, notebooklm-brief-verifier,
  zotero-library-curator).
- Delete `research-hub/skills/zotero-skills/` to resolve the bare-name
  shadow collision at the source.
- Align `research-hub/.claude-plugin/plugin.json` to declare all 10
  shipped skills.
- v0.3 backlog: cross-model independent judge, corpus-scale FNR/FPR
  calibration, domain generalisation beyond water-resources / ABM.

## [1.4.3] - 2026-05-20

### Fixed

Stale-fact + install-path-consistency sweep driven by the Phase 6 agent-team
analysis (Explore + code-reviewer + fresh-user dogfood). All findings of the
"would actually break a new user's experience" class — no new content,
no schema changes. The matching usability *additions* ship in [1.5.0].

- **Verify-step bug across 4 user-entry-point docs** (6 distinct
  occurrences total): `README.md`, `README.zh-TW.md`,
  `docs/setup-guide.md` (3 locations: Phase B1, B-extra, C3),
  `docs/setup-guide.zh-TW.md` (same 3 locations) all instructed
  `ls ~/.claude/skills/<name>` after `claude plugin install`, but
  marketplace plugins do **not** extract there — they live under
  `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/skills/<name>/`.
  A new user running the prior verify command saw an empty directory
  and concluded the install failed. Replaced every occurrence with
  `claude plugin list` + an inline explanation. (The Phase 5.3.b
  addendum had documented this correctly in `docs/verification.md` but
  the fix never propagated to the user-entry-point docs.)
- `CONTRIBUTING.md`: `# 11 tests, < 1s` → `# 25 tests, < 1s` (test count
  was stale since the schema layer landed in 1.4.0).
- `CONTRIBUTING.md`: research-hub upstream description "9 skills" →
  "10 skills" (every other doc in the repo had already said 10;
  CONTRIBUTING.md was the lone holdout).
- `docs/skill-directory.zh-TW.md`: added the `paper-summarize` row that
  was present in the EN counterpart but missing in zh-TW, so 繁中 readers
  could not discover the skill from the directory.
- `docs/install.md` + `docs/install.zh-TW.md`: "9 skills under
  `~/.claude/skills/`" → "10 skills"; updated the enumeration to include
  `paper-summarize`.
- `docs/install.md` + `docs/install.zh-TW.md`: rewrote the
  `knowledge-base` deprecation note from "slated for removal in
  research-hub-pipeline v0.70" (future tense) to a past-tense
  observation that v0.70+ has dropped the alias — the prior wording was
  stale relative to current research-hub releases.
- `docs/install.md` §2–§5: relabeled the canonical install path for
  each of `academic-writing-skills` / `zotero-skills` / `codex-delegate`
  / `gemini-delegate` to `claude plugin install …@ai-research-skills`,
  collapsed the bare `git clone … ~/.claude/skills/<name>` blocks into
  `<details>` "Legacy alternative" sections. README and `install.md`
  now agree on which install path is canonical.
- `docs/setup-guide.md` + `docs/setup-guide.zh-TW.md` (Phase D verify):
  expected version `0.7x or higher` → `0.45.0 or higher` to match the
  baseline documented in `docs/verification.md`.
- `docs/setup-guide.md` + `docs/setup-guide.zh-TW.md` (Phase E3):
  added Node.js 18+ prerequisite before the `npm install -g` commands
  (Python-only environments hit `npm: command not found` with no
  diagnostic path); fixed the Codex CLI link from
  `WenyuChiou/codex-delegate#readme` (the skill wrapper) to
  `github.com/openai/codex` (the actual upstream CLI), same for the
  Gemini CLI link.

### Out of scope for this release

These came up in the Phase 6 analysis but cannot ship in 1.4.3 because
they require changes to the `WenyuChiou/research-hub` source repo,
which is Phase-2 hard-gated:

- SKILL.md `description` rewrites for `research-hub`, `paper-memory-builder`,
  `research-design-helper`, `notebooklm-brief-verifier`, `zotero-library-curator`
  to improve auto-trigger keyword overlap.
- Removing the embedded `research-hub/skills/zotero-skills/` copy to
  resolve the bare-name shadow collision documented in `docs/verification.md`
  §2026-05-20.
- Aligning `research-hub/.claude-plugin/plugin.json` to declare all 10
  shipped skills (currently declares 3).

## [1.4.2] - 2026-05-20

### Added

- [`docs/verification.md`](docs/verification.md) +
  [`docs/verification.zh-TW.md`](docs/verification.zh-TW.md) — Phase
  5.3.b end-to-end addendum: real `claude plugin marketplace add` →
  `install-all.sh` → bare-name skill resolution chain exercised on a
  clean Claude Code 2.1.142 machine. All 14 expected skill names
  resolve; trigger-routing prompts hit 14/14 (one resolution lands on
  the wrong copy of `zotero-skills` — see collision note in the
  addendum). Provides the first documented evidence for the
  "no install round-trip is asserted by CI" gap that the README
  Limitations section called out. CI still does not assert this path
  — only manual evidence now exists.
- [`README.md`](README.md) + [`README.zh-TW.md`](README.zh-TW.md)
  Limitations — documented the silent `zotero-skills` name collision
  (`research-workspace` embeds an old copy that shadows the canonical
  standalone via bare-name invocation), with the
  `Skill(skill="zotero-skills:zotero-skills")` workaround for users
  who need the canonical standalone variant. Upstream fix is deferred
  to Phase 2 (research-hub source edit).

### Changed

- `.claude-plugin/marketplace.json` — `research-workspace`
  description now enumerates all 10 listed research-hub skills (the
  previous text listed 9 items for a stated count of 10 — the
  `project orientation` item for `research-project-orienter` was
  missing). No behavioural change; documentation polish to match the
  stated count.
- `.claude-plugin/marketplace.json` `metadata.version`: `1.4.1 → 1.4.2`.

## [1.4.1] - 2026-05-20

### Removed

- `docs/public-post-outline.md` — was launch-marketing material, no
  longer needed after the marketplace shipped.
- `docs/repo-map.md` + `docs/repo-map.zh-TW.md` — content duplicated
  by `CONTRIBUTING.md` §"Where the change belongs" and
  `docs/skill-directory.md`.

### Changed

- `docs/index.html` — removed the "Repo map" link card.

## Upstream ecosystem notes

> This section is **not** part of any catalog release. It records
> changes that landed in plugin source repos during the catalog's
> Phase 5.3.a audit window (2026-05-20) so future readers can trace
> when the maturity floor moved.

- [`WenyuChiou/academic-writing-skills`](https://github.com/WenyuChiou/academic-writing-skills)
  — added `CHANGELOG.md`, `.github/workflows/test.yml` (first CI),
  and fixed a latent test path bug (silent since the 2026-04-26
  marketplace migration). Tagged
  [`v0.1.0`](https://github.com/WenyuChiou/academic-writing-skills/releases/tag/v0.1.0).
- [`WenyuChiou/zotero-skills`](https://github.com/WenyuChiou/zotero-skills)
  — added MIT `LICENSE` (was previously legally ambiguous despite
  README's `## License: MIT` declaration); added `CHANGELOG.md`;
  tagged
  [`v0.1.0`](https://github.com/WenyuChiou/zotero-skills/releases/tag/v0.1.0).
- [`WenyuChiou/codex-delegate`](https://github.com/WenyuChiou/codex-delegate)
  — added `CHANGELOG.md`; tagged
  [`v0.1.0`](https://github.com/WenyuChiou/codex-delegate/releases/tag/v0.1.0).
- [`WenyuChiou/gemini-delegate-skill`](https://github.com/WenyuChiou/gemini-delegate-skill)
  — added `CHANGELOG.md`; tagged
  [`v0.1.0`](https://github.com/WenyuChiou/gemini-delegate-skill/releases/tag/v0.1.0).

Pinning `marketplace.json` plugin `ref` to `v0.1.0` is deferred — see
`docs/design-philosophy.md` §Roadmap.

## [1.4.0] - 2026-05-19

### Added

- `schema/skills.schema.json` — JSON Schema (Draft 2020-12) formalising
  the shape of `catalog/skills.yml`. Every field, every URL pattern,
  every enum is now machine-checked.
- `scripts/check_catalog_schema.py` — CI-runnable validator that loads
  the YAML, validates against the schema, and prints JSON-pointer-style
  error paths on failure.
- `tests/test_catalog_schema.py` — 14 pytest cases: 1 positive (live
  catalog validates), 1 meta (schema itself is valid Draft 2020-12),
  12 negative (ad-hoc mutations are correctly rejected — guards the
  schema from being silently weakened).
- `CHANGELOG.md` (this file) — reconstructed from PR history.
- `.github/workflows/test.yml` — installs `jsonschema` and runs
  `python scripts/check_catalog_schema.py` as a CI step alongside the
  existing pytest + consistency check.

### Changed

- `.claude-plugin/marketplace.json` `metadata.version`: `1.3.0 → 1.4.0`.
- `docs/design-philosophy.md` + `.zh-TW.md` — "JSON schema for
  catalog/skills.yml is on the roadmap" moved from the Roadmap section
  into the **What the catalog machine-checks** list, now that it ships.

## [1.3.0] - 2026-05-19

### Removed

- `audit-first-skills` sibling plugin (PR
  [#9](https://github.com/WenyuChiou/ai-research-skills/pull/9)).
  Was briefly registered in `1.2.0` earlier the same day; the scope
  was a misread — the sibling repo (`WenyuChiou/audit-first-skills`)
  was deleted and the catalog reverted to 5 plugins.
- `docs/why-not-ARS.md`, `docs/audit-first-design.md` — both specific
  to the deleted sibling.
- `docs/demo-walkthrough.md` + `.zh-TW.md` — out of scope for the
  curated-catalog framing; `docs/pipeline.md` + `docs/skill-directory.md`
  are the user-facing entry points.
- `templates/test_skill_integrity.template.py` — no consumer remains
  after the sibling deletion.

### Added

- `docs/design-philosophy.md` + `.zh-TW.md` — bilingual honest design
  contract: what the catalog is, what it machine-checks, what it does
  not, what's borrowed from ARS (shape, not scale), Roadmap.
- `README.md` + `README.zh-TW.md`: `## Limitations` / `## 限制`
  sections with concrete honest scope statements (one researcher;
  water-resources / ABM domain bias; no CI-asserted install round-trip).

### Fixed

- `.claude-plugin/README.md` `research-workspace` skill count `9 → 10`
  (the `paper-summarize` skill was missing from the enumeration; a
  pre-existing off-by-one surfaced by the cleanup pass).

## [1.2.0] - 2026-05-19  *(reverted same day in 1.3.0)*

### Added

- `audit-first-skills` sibling plugin registered via PR
  [#8](https://github.com/WenyuChiou/ai-research-skills/pull/8). A
  5-skill bundle (verify-references, senior-author-review,
  abstract-writer, scientific-writing, skill-lint) sourced from
  `WenyuChiou/audit-first-skills`.

> ⚠️ **Reverted in 1.3.0 (same day, ~2h later).** The user's intent
> was to mature `ai-research-skills` itself, not spin off a sibling
> repo. If you installed during the ~2-hour window the sibling was
> registered, run `claude plugin update` to refresh.

## [1.1.0] - 2026-05-09

### Added

- `scripts/check_marketplace_consistency.py` — CI script that verifies
  `catalog/skills.yml` and `.claude-plugin/marketplace.json` agree on
  plugin order, repo URLs, and skill counts.
- `.github/workflows/test.yml` — CI runs `pytest tests/ -q` and the
  new consistency script on every push / PR to `main`.

### Changed

- `codex-delegate` verification tier `T2 → T1` after upstream PR
  [`WenyuChiou/codex-delegate#1`](https://github.com/WenyuChiou/codex-delegate/pull/1)
  documented the `-m gpt-5.4` workaround + stdin-close requirement.
- `paper-summarize` verification tier `T2 → T1` after upstream PR
  [`WenyuChiou/research-hub#31`](https://github.com/WenyuChiou/research-hub/pull/31)
  surfaced the existing 23-test end-to-end suite in the skill's own
  Verification section.
- `research-hub-multi-ai` role repositioned (still T1) as the **router**
  in a router/leaves architecture via upstream PR
  [`WenyuChiou/research-hub#30`](https://github.com/WenyuChiou/research-hub/pull/30);
  triggers only when ≥2 delegates are needed in the same round.

## [1.0.0] - 2026-04-26

### Added

- Initial public Claude Code plugin marketplace at
  `WenyuChiou/ai-research-skills` with 5 plugins:
  - `research-workspace` — 10 skills auto-discovered from
    `WenyuChiou/research-hub`.
  - `academic-writing-skills`.
  - `zotero-skills`.
  - `codex-delegate`.
  - `gemini-delegate` (source: `WenyuChiou/gemini-delegate-skill`).
- 14 SKILL.md files across the 5 plugins.
- `catalog/skills.yml` — machine-readable catalog.
- Bilingual entry-point docs: `README.md` + `README.zh-TW.md`,
  `docs/install.md` + `.zh-TW.md`, `docs/verification.md` + `.zh-TW.md`,
  `docs/pipeline.md` + `.zh-TW.md`, `docs/researcher-workflow-checklist.md`
  + `.zh-TW.md`, `docs/skill-directory.md` + `.zh-TW.md`.
- `scripts/install-all.sh` + `install-all.ps1` batch installers.
- `tests/test_catalog.py` — structural pytest covering catalog YAML,
  marketplace JSON, README phrase invariants, persona table, verification
  counts.
- `.claude-plugin/marketplace.json` — Claude Code marketplace registry.
- `CONTRIBUTING.md` — coordination rules for source-dir renames,
  skill-output contracts, marketplace ↔ source repo plugin-name
  matching, default-branch ↔ marketplace `ref` matching.
- `LICENSE` — MIT.

[Unreleased]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.7...HEAD
[1.11.7]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.6...v1.11.7
[1.11.6]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.5...v1.11.6
[1.11.5]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.4...v1.11.5
[1.11.4]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.3...v1.11.4
[1.11.3]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.2...v1.11.3
[1.11.2]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.1...v1.11.2
[1.11.1]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.11.0...v1.11.1
[1.11.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.10.0...v1.11.0
[1.10.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.15...v1.10.0
[1.9.15]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.14...v1.9.15
[1.9.14]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.13...v1.9.14
[1.9.13]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.12...v1.9.13
[1.9.12]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.11...v1.9.12
[1.9.11]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.10...v1.9.11
[1.9.10]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.9...v1.9.10
[1.9.9]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.8...v1.9.9
[1.9.8]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.7...v1.9.8
[1.9.7]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.6...v1.9.7
[1.9.6]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.5...v1.9.6
[1.9.5]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.4...v1.9.5
[1.9.4]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.3...v1.9.4
[1.9.3]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.2...v1.9.3
[1.9.2]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.1...v1.9.2
[1.9.1]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.9.0...v1.9.1
[1.9.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.8.0...v1.9.0
[1.8.0]: https://github.com/WenyuChiou/ai-research-skills/compare/aa2e33f49c0117187dda9f81ec1e7906c3ad1aa5...v1.8.0
[1.7.41]: https://github.com/WenyuChiou/ai-research-skills/compare/5256c911dd65833faed23f1e0ac7109701e937b4...aa2e33f49c0117187dda9f81ec1e7906c3ad1aa5
[1.7.40]: https://github.com/WenyuChiou/ai-research-skills/compare/aee64816ef263d040a9f67d44fc46242ced6803d...5256c911dd65833faed23f1e0ac7109701e937b4
[1.7.39]: https://github.com/WenyuChiou/ai-research-skills/compare/c5edf70787625d518f72507ac69dffa65ac7ee4c...aee64816ef263d040a9f67d44fc46242ced6803d
[1.7.38]: https://github.com/WenyuChiou/ai-research-skills/compare/5468115fc39f9ee7765f4179ba67bfbbab3056b1...c5edf70787625d518f72507ac69dffa65ac7ee4c
[1.7.37]: https://github.com/WenyuChiou/ai-research-skills/compare/0f68e888acf82efe0d5547c4247b070abcc24d21...5468115fc39f9ee7765f4179ba67bfbbab3056b1
[1.7.36]: https://github.com/WenyuChiou/ai-research-skills/compare/5e82d59247de665b322a4b5b9c9fc8e8d90c2c51...0f68e888acf82efe0d5547c4247b070abcc24d21
[1.7.35]: https://github.com/WenyuChiou/ai-research-skills/compare/3fe4499e2a5b076b11eb342d7e14544f3e722e07...5e82d59247de665b322a4b5b9c9fc8e8d90c2c51
[1.7.34]: https://github.com/WenyuChiou/ai-research-skills/compare/f08a922db0de53dce37bef0406c1d48d50dc864e...3fe4499e2a5b076b11eb342d7e14544f3e722e07
[1.7.33]: https://github.com/WenyuChiou/ai-research-skills/compare/4ed4b743065d5e469a80995aa83fa91d7dc4ae21...f08a922db0de53dce37bef0406c1d48d50dc864e
[1.7.32]: https://github.com/WenyuChiou/ai-research-skills/compare/33364def0ed8ba9a2b2e7d120b2a780a84b92ab5...4ed4b743065d5e469a80995aa83fa91d7dc4ae21
[1.7.31]: https://github.com/WenyuChiou/ai-research-skills/compare/82d2af39418e880e77ded4730ba71a307fa0ba04...33364def0ed8ba9a2b2e7d120b2a780a84b92ab5
[1.7.30]: https://github.com/WenyuChiou/ai-research-skills/compare/a1df7accfd5a958473a32d932aa596b0e01f9d16...82d2af39418e880e77ded4730ba71a307fa0ba04
[1.7.29]: https://github.com/WenyuChiou/ai-research-skills/compare/5c4deb2a691ca77d1ff925a08a62c3e597936e3f...a1df7accfd5a958473a32d932aa596b0e01f9d16
[1.7.28]: https://github.com/WenyuChiou/ai-research-skills/compare/c4078965f6aabe3fe84da5fa006d9b1df63d731e...5c4deb2a691ca77d1ff925a08a62c3e597936e3f
[1.7.27]: https://github.com/WenyuChiou/ai-research-skills/compare/94801766cb24d16f7d87311ba1e5fcf0532111c5...c4078965f6aabe3fe84da5fa006d9b1df63d731e
[1.7.26]: https://github.com/WenyuChiou/ai-research-skills/compare/d85483b065ab8da923426a258e741077da6d4631...94801766cb24d16f7d87311ba1e5fcf0532111c5
[1.7.25]: https://github.com/WenyuChiou/ai-research-skills/compare/12095be33843e6a840971e6a1665ec628163c335...d85483b065ab8da923426a258e741077da6d4631
[1.7.24]: https://github.com/WenyuChiou/ai-research-skills/compare/79393565f838599fa5d20ba0edce329f274c055d...12095be33843e6a840971e6a1665ec628163c335
[1.7.23]: https://github.com/WenyuChiou/ai-research-skills/compare/35b8989ef56afd4d9a6311c1acb597987125151f...79393565f838599fa5d20ba0edce329f274c055d
[1.7.22]: https://github.com/WenyuChiou/ai-research-skills/compare/8547d889612ca624d523f39d20d35a97dbd87802...35b8989ef56afd4d9a6311c1acb597987125151f
[1.7.21]: https://github.com/WenyuChiou/ai-research-skills/compare/bbf159423fdea1a9be446e3152d043aac9e04dc2...8547d889612ca624d523f39d20d35a97dbd87802
[1.7.20]: https://github.com/WenyuChiou/ai-research-skills/compare/99397bfd232739a090e642e99b5c55063eb751bb...bbf159423fdea1a9be446e3152d043aac9e04dc2
[1.7.19]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.18...99397bfd232739a090e642e99b5c55063eb751bb
[1.7.18]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.17...v1.7.18
[1.7.17]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.16...v1.7.17
[1.7.16]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.14...v1.7.16
[1.7.15]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.14...v1.7.15
[1.7.14]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.13...v1.7.14
[1.7.13]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.12...v1.7.13
[1.7.12]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.10...v1.7.12
[1.7.11]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.10...v1.7.11
[1.7.10]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.9...v1.7.10
[1.7.9]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.8...v1.7.9
[1.7.8]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.7...v1.7.8
[1.7.7]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.6...v1.7.7
[1.7.6]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.5...v1.7.6
[1.7.5]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.4...v1.7.5
[1.7.4]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.3...v1.7.4
[1.7.3]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.2...v1.7.3
[1.7.2]: https://github.com/WenyuChiou/ai-research-skills/compare/b58aad47df9f4b699e8b1c405eaa9c231d583bde...v1.7.2
[1.7.1]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.39...v1.6.0
[1.5.39]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.38...v1.5.39
[1.5.38]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.37...v1.5.38
[1.5.37]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.36...v1.5.37
[1.5.36]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.35...v1.5.36
[1.5.35]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.34...v1.5.35
[1.5.34]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.33...v1.5.34
[1.5.33]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.32...v1.5.33
[1.5.32]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.31...v1.5.32
[1.5.31]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.30...v1.5.31
[1.5.30]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.29...v1.5.30
[1.5.29]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.28...v1.5.29
[1.5.28]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.27...v1.5.28
[1.5.27]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.26...v1.5.27
[1.5.26]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.25...v1.5.26
[1.5.25]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.24...v1.5.25
[1.5.24]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.23...v1.5.24
[1.5.23]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.22...v1.5.23
[1.5.22]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.21...v1.5.22
[1.5.21]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.20...v1.5.21
[1.5.20]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.19...v1.5.20
[1.5.19]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.18...v1.5.19
[1.5.18]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.17...v1.5.18
[1.5.17]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.16...v1.5.17
[1.5.16]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.15...v1.5.16
[1.5.15]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.14...v1.5.15
[1.5.14]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.13...v1.5.14
[1.5.13]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.12...v1.5.13
[1.5.12]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.11...v1.5.12
[1.5.11]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.10...v1.5.11
[1.5.10]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.9...v1.5.10
[1.5.9]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.8...v1.5.9
[1.5.8]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.7...v1.5.8
[1.5.7]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.6...v1.5.7
[1.5.6]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.5...v1.5.6
[1.5.5]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.4...v1.5.5
[1.5.4]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.3...v1.5.4
[1.5.3]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.2...v1.5.3
[1.5.2]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.1...v1.5.2
[1.5.1]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.4.3...v1.5.0
[1.4.3]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.4.2...v1.4.3
[1.4.2]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.4.1...v1.4.2
[1.4.1]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/WenyuChiou/ai-research-skills/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/WenyuChiou/ai-research-skills/releases/tag/v1.0.0
