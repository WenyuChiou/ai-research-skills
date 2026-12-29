# Skill 驗證報告（zh-TW 摘要）

> **目前支援邊界（2026-08-31）。** `gemini-delegate` 已 retired，且不在 active
> catalog、marketplace、install 或 routing surface。下方 Gemini 指令只保留為歷史
> 證據。目前 machine-readable 狀態是 catalog v4 與選配 `agent-collab-harness`。

**目前 catalog 同步：** 2026-12-28，對應 catalog 1.11.7 文件。
機器可讀狀態以 [`catalog/skills.yml`](../catalog/skills.yml) 為準：
5 個 plugin、18 個 active skills 另登記 2 個選配伴隨技能（`technical-visual-explainer`
`v1.2.0`、`research-talk-coach` `v1.0.0`）；`research-workspace` 有 13 個 skills，
包含 `research-workflow-orchestrator` 與 `research-analysis-verifier`；16 個 skill 是 T1，
`research-workflow-orchestrator` 與 `antigravity-delegate` 是 T2。這次 2026-12-20 同步納入
Phase 2 閉環接線：`research-hub` / `research-workspace`（`v1.15.0` / `0.5.67`，`009c2803`，PR #367）、
`academic-writing-skills`（`v2.5.0`，`c9ea3309`，PR #73）、`technical-visual-explainer`
（`v1.2.0`，`3b887762`，PR #7），以及跨倉合約冒煙腳本（`scripts/check_cross_repo_smoke.py`）。

下方保留 point-in-time 歷史稽核證據，包含 2026-05-09 archived
`gemini-delegate` checks。

靜態結構檢查不代表 live host 行為已驗證；每月 report-only health／drift 檢查不會更新人工驗證日期，未解決的發現仍需人工審查。

**最近一次完整歷史 run：** 2026-05-09（delegate 清理 pass；接續 2026-04-25 T1 升級 pass）
**測試環境：** Windows 11、Python 3.14、`research-hub-pipeline` 0.45.0、`codex-cli` 0.121.0、`gemini` 0.38.2。
**測試者：** Claude（Opus 4.7），對使用者真實工作區（`knowledge-base` 1100+ 篇論文、活躍 Zotero 庫、現役 NotebookLM session）執行。

完整逐項命令、預期、實際輸出與證據路徑見英文版 [verification.md](verification.md)。本檔提供中文使用者的快速摘要與本次 pass 變更紀錄。

[`catalog/skills.yml`](../catalog/skills.yml) 的 `verified_on` 欄位是機器可讀的真實來源。

## 2026-12-28 — v1.11.7 Academic Writing v2.11.0 同步（T1）

- **`academic-writing-skills`（`v2.11.0`，commit `a80b8e71`，PR #89；含 `v2.10.0` `7b061295`，PR #88）：**
  - `v2.10.0`：新增 `exemplar-style-calibration.md`（EN/zh-TW/zh-CN），含優先順序護欄、僅存中繼資料的 `.research/exemplar_style_profile.yml` 與主動檢索公開取用（OA）論文（不繞過付費牆／CAPTCHA）；於 `manuscript_state_template.json` 新增可選 `audience` 與 `exemplar_style_profile` 欄位；於 `build_context_envelope.py` 與 `run_scoped_manuscript_pass.py` 接線 `--exemplar-profile`（`EXEMPLAR STYLE:` + `Onboarding reminder:` 邊界摘要與 `pass_manifest.json` 雜湊）；將 `paper-review/SKILL.md` 的 `READER:` 升級為主動引導、語域漂移與優先順序檢查。
  - `v2.11.0`：於 `methods-and-assumptions.md`、`introduction-and-study-context.md`、`outline-to-paragraph.md`、`structure-and-flow-review.md`、`prose-and-citation-editing.md`、`field-writing-profiles.md`、`paper-review/SKILL.md` Pass 2 與 `academic-writing-skills/SKILL.md`（EN/zh-TW/zh-CN，未新增 `FLOW008` regex）加入「以研究為主體、角色先於細節」的敘述順序規則，並補強 stdlib YAML 撇號／註解邊界（`_can_open_yaml_quote` + `bracket_depth`）與第 7 列 `reviewer preferences` 措辭。
- **Manifest observation 同步：** 更新 `marketplace.json`（`1.11.7`、`academic-writing-skills` `2.11.0`）、`catalog/skills.yml`、`test-corpus/integration/manifest-observations.json`、`docs/accepted-source-verification.md`、`docs/glossary{,.zh-TW}.md` 及 `tests/test_academic_manifest_observation.py`。Accepted baseline 維持 `1.3.24`；floating ref 維持 `main`。

## 2026-12-28 — v1.11.6 Academic Writing v2.9.0 同步（T1）

- **`academic-writing-skills`（`v2.9.0`，commit `f37d4cab`，PR #87）：** 新增 EN/zh-TW/zh-CN 三語系多篇文獻綜合（multi-study citation synthesis）規則與 4 列關係對照收尾表（`introduction-and-study-context.md`、`discussion-and-limitations.md`、`prose-and-citation-editing.md`、`banned_words.md`，並同步更新 `paper-review/SKILL.md` 的 Framing 與 Discussion 檢查）；擴充 `audit_prose_patterns.py` 中非阻斷、以段落為範圍的 `PROSE012` 收尾提示（`"severity": "diagnostic"`，排除字面 `show up` 但保留 `show up to`）；並於 `figures-tables-and-supplements.md` 記錄依唯讀 OOXML 量測建立的作者預設 `.docx` 排版基線（啟用目標期刊指南時會被覆蓋）。
- **Manifest observation 同步：** 更新 `marketplace.json`（`1.11.6`、`academic-writing-skills` `2.9.0`）、`catalog/skills.yml`、`test-corpus/integration/manifest-observations.json`、`docs/accepted-source-verification.md`、`docs/glossary{,.zh-TW}.md` 及 `tests/test_academic_manifest_observation.py`。Accepted baseline 維持 `1.3.24`；floating ref 維持 `main`。

## 2026-12-28 — v1.11.5 Research Hub v1.17.0 引文驗證與 Undermind 對齊同步（T1）

- **`research-hub` / `research-workspace`（`v1.17.0` / `0.5.72`，commit `970ecbeb`，PR #372 + PR #374/#375，PyPI `research-hub-pipeline==1.17.0`，wheel SHA-256 `3712d4d40aff11bb8c8a08a537686d7f4a548c6b04bb0252694d9a309ce0410e`）：** 新增多資料庫 `verify_reference_metadata`（arXiv Atom 顯式 `vN` 衝突偵測、CrossRef、OpenAlex、DataCite、Semantic Scholar）、SSRF/重新導向受限的 `fetch_oa_fulltext` + EuropePMC JATS XML 回退與 `.paper/source_texts/<slug>.txt`、認識論安全的 `auto_signals`/`screening_status`、Nature/Vancouver/APA `_parse_in_doc_references`、`[DISPUTED QUOTE — NOT IN SOURCE]` 跨稽核/Obsidian/Zotero 傳播、MCP `sync_manuscript_citations` `verify_online`+`fetch_oa`、`analysis_verifier.py` 主張指標交叉核查，以及工作流檢查點與核可規則更新（`31/31` CI + Greptile Review 全綠；Pre-PR Round 1–2 與 Astra Option-B Round 1–2 均通過、`0` must-fix）。
- **Manifest observation 與預覽圖釘選同步：** 更新 `marketplace.json`（`1.11.5`、`research-workspace` `0.5.72`）、`catalog/skills.yml`（`research-hub-pipeline>=1.17.0`）、`test-corpus/integration/manifest-observations.json`、`docs/accepted-source-verification.md` 及 5 語系 README 中的 Research Hub 預覽圖 commit（`cb82a9dc` -> `970ecbeb`）。Accepted Hub baseline 維持 `0.5.20`。

## 2026-12-23 — v1.11.4 子儲存庫徽章精修同步（T1）

- **Manifest observation 與預覽圖釘選同步：** 更新 3 個子儲存庫徽章精修後的 commit/tree 觀測紀錄與 5 語系 README 中的 Research Hub 預覽圖 commit：`research-hub` `0.5.68`（`cb82a9dc`，PR #371）、`zotero-skills` `0.4.0`（`1a0492cb`，PR #15）、`academic-writing-skills` `2.8.2`（`1878310b`，PR #85）。Accepted baseline 與 plugin 版本維持不變；僅核對 manifest。

## 2026-12-23 — v1.11.3 Academic Writing v2.8.2 同步（T1）

- **Manifest observation 同步：** 更新 `academic-writing-skills` 至 `2.8.2`（`655db5d3`，PR #81/#82/#83/#84）。只核對 manifest；未檢查實際安裝與更新是否送達。

## 2026-12-23 — v1.11.2 README 徽章精修、自訂 Chip 幾何校準與 AWS v2.7.3 同步（T1）

- **5 語系 README 徽章精修：** 移除封面圖上方衝突的綠色 Shields.io MIT 徽章（改為封面置頂、下方語言切換並加粗當前語系）；精簡為 4 列真實平台／工具（15 枚 chip，移除重複 `Gemini` 與自製內部模組 chip）；收緊分類標題與 chip 間距（`<sub>**Category**</sub><br>`）；校準自訂 chip 字重與基線對齊 `reply-like-me`（`Segoe UI` semibold `1.74 px`、`x_start=32.7`、`baseline_y=19.04`、`cap_h=10.19`），並為 `NotebookLM`（`#0a0a0a`/`#43474b`）與 `Obsidian`（`#26143c`/`#4c356b`）補上內框描邊；經 Playwright 深淺雙底色實拍核驗。
- **Manifest observation 同步：** 更新 `academic-writing-skills` 至 `2.7.3`（`d55b2143`，PR #79/#80）。

## 2026-12-23 — v1.11.1 封面優先 README、矢量代理徽章與 Academic Writing v2.7.1 同步（T1）

- **`academic-writing-skills`（`v2.7.1`，commit `3de3acc`，PR #76/#75/#77/#78）：** 同步 `v2.6.1` 的 `paper-review` 10 秒第一屏與 `docs/PAPER_REVIEW{,.zh-TW,.zh-CN}.md`、`v2.7.0` 結構與圖表範本（`audit_revision_coherence.py`、`figure_kit.py`、`ex5_diagram`、`ex6_printsize`）、`v2.7.1` `MEANING_DRIFT` 嚴格校對修正與完整 flat-host shim，以及 PR #78 三列標準代理徽章（`pytest`、`skill-version-guard`、`Greptile Review` 全綠）。
- **`research-hub`（`v1.16.0` / `0.5.68`，commit `df47cbf0`，PR #370）與 `zotero-skills`（`0.4.0`，commit `5a4c20b1`，PR #14）：** 僅更新文件與三列標準加粗矢量徽章（`Personal agents`：`Claude Duet · Muse · Grok Bot · dots`），`src/`、`skills/` 與 `plugin.json` blob 不變（CI + Greptile `5/5` APPROVED + Codex 0 findings）。
- **`ai-research-skills`（`v1.11.1`）：** 改版 5 語系封面優先 README、匯入 18 枚加粗 `28px` 矢量 chip（`docs/img/chips/`）、收合全景路線圖 `<details>`、精簡為 6 列任務表、移除過度 disclaim（細項集中至本頁）、精簡 `docs/optional-connectors.md` 標題，並更新 `test_catalog.py` 與 `test_closeout_documentation.py`。

## 2026-12-22 — v1.11.0 Layer 1 契約、選用連接器與 Phase 3 同步（T1）

- **`research-hub` / `research-workspace`（`v1.16.0` / `0.5.68`，commit `d07b9a4f`，PR #368，PyPI `research-hub-pipeline==1.16.0`）：** 新增唯讀 `context revision-impact`（`revision_impact.v1`）、`supp_file` + `figure_sha256`（`FIGURES.UNHASHED_SUPP_SENTINEL`）、質性領域包與漸進式披露 SKILL 更新（`31/31` CI + Greptile Review 全綠）。
- **`academic-writing-skills`（`v2.6.0`，commit `2be81289`，PR #74）：** 新增 `PROSE023`–`PROSE027` 結構化去 AI 診斷、CJK 斷句、`PROSE017` 降級、`audit_epistemic_diff.py`（`EPIST001`–`EPIST004`）、`audience-contract.md`、`paper-review` `READER:` 與報告指引，以及 `ANALYSIS007`（`201` 檔 adapter、`68/68` 語系檢查、Greptile Review 全綠）。
- **`ai-research-skills`（`v1.11.0`）：** 新增 `scripts/check_layer1_contracts_and_routing.py`（`63/63` 三語系與反例路由）、`docs/optional-connectors.md`、`scripts/project_citation_audit_to_viewer.py`，以及擴充 `--installed` 跨倉冒煙探針。

## 2026-12-20 — v1.10.0 Phase 2 閉環接線與跨倉冒煙守衛（T1）

- **`research-hub` / `research-workspace`（`v1.15.0` / `0.5.67`，commit `009c2803`，PR #367，PyPI `research-hub-pipeline==1.15.0`）：** 保留 `schema_version = "analysis_verifier.v1"` 並新增快照溯源欄位（`project_id`、`project_scopes`、1 MiB 流式 SHA-256 + `size` 之 `inputs_manifest`、`inputs_digest`、`discovery`），強化 `FIGURES.HASH_MISMATCH` 與缺失／越界引用 fail-closed、同步雙份 schema、提供相容 AWS `<2.5.0` 與 `>=2.5.0` 的 `WritingAdapter.manuscript_check` 及 `workspace manuscript check` 審計參數（`31/31` 跨平台 CI + Greptile Review 全綠）。
- **`academic-writing-skills`（`v2.5.0`，commit `c9ea3309`，PR #73）：** 新增純標準函式庫 `audit_analysis_report.py`（`ANALYSIS001`–`ANALYSIS006`）並接入三語系位元組一致的 `manuscript_check.py` 與平鋪 shim（`install_flat_host_shims.py`），嚴格阻斷空審計／SKIP／空快照、支援逐碼 `--analysis-accept-warn`、要求顯式 `--project-root` 與有效 `project_scopes`（`192` 檔 adapter、`64` 語系檢查、Greptile `4/5`）。
- **`technical-visual-explainer`（`v1.2.0`，commit `3b887762`，PR #7）：** 新增只讀 `audit_figures_manifest.py`，支援缺 PyYAML exit 2、不安全路徑／Windows junction 拒絕、流式 SHA-256 核驗、全內嵌／不支援副檔名 `NO_CHECKS` exit 1 與顯式 `palette` 色盲檢測（`PAL001`，`12/12` 單元 + `55/55` evals）。
- **目錄驗證：** 新增 `scripts/check_cross_repo_smoke.py`、`tests/fixtures/unsafe_paths_vectors.json` 與 `tests/test_cross_repo_smoke.py`；通過 10 場景 Phase 2 E2E（`10/10 PASS`）與 CloudCoFable Round 2 **`GO`**。

## 2026-12-19 — v1.9.15 生態系發佈同步、伴隨技能登記、工具分工總表與 Frontmatter 守衛（T1）

- **`research-hub` / `research-workspace`（`v1.14.0` / `0.5.66`，merge commit `8ca7099c`，PR #365，PyPI `research-hub-pipeline==1.14.0`）：** 同步 plugin manifest observation、`.claude-plugin/marketplace.json`、`catalog/skills.yml` 與 5 語系 README 預覽連結至 40 位 merge commit SHA（`8ca7099cd84c934c7e5512d0fde9a4fe80308ddf`）。納入 ClaimReview 工作台、預覽式 3 檔匯入、熱快取 `Workspace.snapshot()`、極速 `--inputs-only`、精簡 MCP `view="summary"` 與 **BREAKING** `sync-citations` 顯式 `--apply` / `apply=True` + `--approve-candidates` 寫入閘門（預設 dry-run）。
- **伴隨技能與 Schema 登記：** 於 `schema/skills.schema.json` 新增可選 `companions:`（`$defs.companion`，`scripts/catalog_v3_view.py` 自動相容忽略），於 `catalog/skills.yml` 登記 `technical-visual-explainer`（`v1.1.2`，`854b3f8`，修正 PR #6 YAML `description: >-` 並加測）與 `research-talk-coach`（`v1.0.0`，`aae018f7`），並紀錄 `agent-collab-skills` PR #13（`bce24870`）。
- **工具分工與 Stage 5–6 對齊：** 更新 `docs/pipeline{,.zh-TW}.md` 之 Stage 5–6 技能對應，並在 `docs/skill-directory{,.zh-TW}.md` 嵌入 7 大場景工具分工總表（5 語系 README 皆補上入口連結），明確區分畫圖 4 分流、多 Agent 5 分流、`--apply`／`--human-approvals` 邊界與外部選配工具。
- **漂移守衛：** 於 `scripts/check_skill_drift.py` 新增 `check_installed_frontmatter`（以 `yaml.safe_load` 檢查 `~/.agents/skills` 與 `~/.codex/skills` 下核心與伴隨技能之 `SKILL.md`）並補齊 `tests/test_skill_health.py` 單元測試。

## 2026-12-18 — v1.9.14 Catalog 同步與生態系文件／伴隨技能發佈對齊（T1)

- **全 5 個市集外掛上游文件與發佈同步（manifest blob 不變）：**
  - `academic-writing-skills`（`2.3.0`，`main` commit `4ef6aea5`，PR #70/#71）：精簡封面 README、於 `docs/USER_GUIDE{,.zh-TW,.zh-CN}.md` 補齊三語章節指南連結表並統一 `Meta Muse Code` 標記（`78 passed`、`64/64` 語系檢查）。
  - `research-hub` / `research-workspace`（`0.5.65`，`master` commit `cdc9b017`，PR #364）：README 新增 CI 徽章與 `Cursor` 主機、對齊 `notebooklm-py` `0.8.6` 文件版號、將 Writing 介接說明鎖定至 CI 實測 `2.0.1`（`1.8.0` 截圖基線），並補充 `v1.13.0` 引文查證與同步入口。
  - `zotero-skills`（`0.4.0`，`master` commit `f86213a6`，PR #12，GitHub Release `v0.4.0`）：補齊 Antigravity 主機列、`CHANGELOG.md` 標註 `[0.4.0] - 2026-12-18` 並發布 `v0.4.0` Release（`129 passed, 1 skipped`）。
  - `codex-delegate`（`0.1.7`，`master` commit `70fe6b18`，PR #19）與 `antigravity-delegate`（`0.1.7`，`master` commit `3c4753b6`，PR #9）：補齊 CI／MIT 徽章、精簡主機表、修正 PowerShell `-BriefPath` 文件與 `v0.1.7` 相容性標頭。
- **伴隨技能發佈對齊：** `technical-visual-explainer`（`v1.1.1`，commit `810616ae`，PR #5；新增 `CHANGELOG.md`、`v1.1.1` 徽章、`research-hub` 連結、多主機安裝並移除過時範例圖，`4/4` tests）與 `research-talk-coach`（`v1.0.0`，commit `aae018f7`，PR #2，首發 GitHub Release `v1.0.0`；新增 `CHANGELOG.md`、`v1.0.0` 徽章、精簡封面與跨技能連結，`7/7` tests）。
- **Manifest observation 與目錄同步：** 更新 `test-corpus/integration/manifest-observations.json`、`tests/test_academic_manifest_observation.py`、`tests/test_hub_source_acceptance.py`、`.claude-plugin/marketplace.json`（`1.9.14`）、`catalog/skills.yml` 與 `docs/skill-directory{,.zh-TW}.md`（新增伴隨技能索引區）。

## 2026-12-18 — v1.9.13 Catalog 同步與 4 環境互動式引文查證／Zotero-Obsidian 潔淨同步驗證（T1）

- **`paper-memory-builder` 與 `research-hub`（`v1.13.0` / plugin `0.5.65`，commit `a5c24172`，PR #363，PyPI `research-hub-pipeline==1.13.0`）：** 新增互動式 4 環境手稿引文拆解（`.md`、`.txt`、`.tex`+`.bib` 及具備 zip-bomb/XXE 防護且略過 `<w:del>` 刪除痕跡的 `.docx`）、6 類引用角色與 `cited_aspect`（「被引用來說明哪一部分」）、本地原文引句防幻覺核對、寫入外部資料庫前的 Fail-Closed DOI/arXiv 驗真閘門，以及可冪等重跑與 `--clean` 清除的 4 模式同步引擎（純本地 `.paper/`、純 Obsidian、純 Zotero、Zotero + Obsidian 全套；CLI 未傳 `--project` 時預設當前目錄避免誤寫全域 vault；含 `context verify-citations`/`sync-citations` 與 MCP `manuscript_slug` 契約驗證）。通過完整跨平台 CI（Ubuntu/macOS/Windows × Python 3.10–3.14 共 `31/31` 項 + Greptile Review）、`244` 項發佈前 targeted 測試、`5/5` 4 環境端到端實測、第二輪內部 Swarm `APPROVE`，以及 PyPI `1.13.0` 隔離 CLI 實測 `PASS`（`RESEARCH_HUB_NO_ZOTERO=1` ＋ 獨立 Obsidian vault）。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.65`，commit `a5c24172`）於 `test-corpus/integration/manifest-observations.json`、`tests/test_hub_source_acceptance.py`、`tests/test_install_contract.py` 與 `.claude-plugin/marketplace.json`。

## 2026-12-18 — v1.9.12 Catalog 同步與跨平台路徑字串／顯示字面值結案驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.10` / plugin `0.5.64`，commit `f0563fd2`，PR #362，PyPI `research-hub-pipeline==1.12.10`；承接 `v1.12.9` / PR #361..`v1.12.0` / PR #352）：** 透過 `_is_ast_platform_path_str` 與 `path_str_vars` 追蹤依賴作業系統的路徑字串運算（`str(Path)`、`f"{Path}"`、`os.path.join`、`os.fspath`），保留跨平台分支避免在 Windows 被誤裁而漏保（關閉 `P1-R2-01`）；並透過 `_visit_display_arg` 排除純顯示用的 `print()`/`logging.*`/`warnings.warn()` 字面值路徑誤判同時保留巢狀真實 I/O（關閉 `P2-R2-01`）。通過 Python 3.10–3.14 完整 CI（`31/31` 項非略過檢查通過）及 PyPI 隔離環境使用者 E2E `PASS`（12 個受保護路徑阻擋覆寫、7 個誘餌／稽核輸出路徑可寫）。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.64`，commit `f0563fd2`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。
- **生態夥伴發佈驗證（`technical-visual-explainer` `v1.1.1`，commit `1442453c`，PR #3）：** 驗證確定性 Mode 2 SVG 與同步 `.drawio` 生成器（`flowchart_kit.py`）、`audit_paper_figure.py` 之 `FIG011` SVG preflight 檢查及精簡中英文 README（`24/24` eval、`4/4` 單元測試、CI 通過與本機 `19/19` SHA-256 一致）。

## 2026-12-17 — v1.9.11 Catalog 同步（`academic-writing-skills` `2.3.0` 與伴隨 skill `technical-visual-explainer` `1.1.0`）（T1）

- **`academic-writing-skills`（`2.3.0`，commit `c1118e59`，PR #69）：** 將 `publication_figure_template.py` 預設子圖標籤調整為括號小寫 `(a)` / `(b)` / `(c)`，並明訂 `nature`（`a`/`b`）與 `science-cell`（`A`/`B`）領域切換鍵；於 `audit_figure_style.py` 新增 `FIG010`（PDF `/Type3` 點陣字體與損毀 PDF 阻斷）及 `>= 11 pt` PDF `FIG008` 微小文字檢查（含上下標幾何豁免）與 O(N) 負數科學記號 mathtext `FIG003` 豁免；升級三語 `Table 1.` / `表 1.` 分層表頭範例，並將複雜跨領域圖表、4 步混合概念／架構圖與簡報視覺圖組統一路由至伴隨 skill `WenyuChiou/technical-visual-explainer`（`v1.1.0`）；上游通過 `64` 項語系檢查、`186` 檔 adapter bundle 驗證、`43/43` 迴歸測試、`169 passed, 2 skipped` targeted pytest 與 Ubuntu CI 檢查（`pytest`、`skill-version-guard`、`Greptile Review` PASS）。
- **伴隨 skill 與五語 README 同步：** 更新 5 份語系 README（`README.md`、`README.zh-TW.md`、`README.zh-CN.md`、`README.ja.md`、`README.ko.md`）中 `technical-visual-explainer`（`v1.1.0`，PR #2）說明，並於 `test-corpus/integration/manifest-observations.json`、`tests/test_academic_manifest_observation.py` 與 `.claude-plugin/marketplace.json` 同步 `academic-writing-skills`（`2.3.0`，commit `c1118e59`）。

## 2026-12-17 — v1.9.10 Catalog 同步與迴圈流程／寬度／Token 邊界結案驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.9` / plugin `0.5.63`，commit `93e7c9ec`，PR #361，PyPI `research-hub-pipeline==1.12.9`；承接 `v1.12.8` / PR #360..`v1.12.0` / PR #352）：** 於 `_resolve_formatted_value` 剝除前導零後再做整數上限檢查以支援長零補寬度（`0*4400 + 2d`）；新增靜態布林求值（`_resolve_ast_bool`）、迴圈 `break`/`continue`/`maybe_exit` 控制流與不確定退出時跨疊代清除變異變數及 `Path` 純量分離（`path_vars`）；支援數值 `ast.Div` / `/=` 浮點除法並保留 `Path / str` 路徑拼接；將 `=` 旗標與位置參數子命令遞迴同步限制於 `allow_subcmd_flags and not after_double_dash` 並改善 Pass-1 單引號區段跳過（保留 `cmd_root_apostrophes`）；避免未建立 POSIX `\` 跳脫鏈提早切出前綴殘片同時保留既有結尾反斜線目錄。通過 Python 3.10–3.14 完整 CI 與 PyPI 隔離環境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.63`，commit `93e7c9ec`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-17 — v1.9.9 Catalog 同步與邊界案例 P1-05..P1-09 結案驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.8` / plugin `0.5.62`，commit `6da163f3`，PR #360，PyPI `research-hub-pipeline==1.12.8`；承接 `v1.12.7` / PR #359..`v1.12.0` / PR #352）：** 關閉 `v1.12.7` 所列 5 項邊界缺口：於多個 `Rscript -e`/`--expr` 間保留 `rscript` 模式至 `--args`/腳本/`--` 為止；於 AST 靜態解析支援 f-string `format_spec`、純量指派與有限小迴圈展開，並補齊 `OverflowError`/`ValueError`/`ZeroDivisionError` 與突變清除防護（相容 Python 3.10+ AST）；支援組合短旗標單引號（`-uc'...'`/`-lc'...'`）；將 wrapper `--`（`uv run --`、`env --`、`timeout 5 --`）重設為 `init` 以續析子直譯器，同時保留腳本後 `--` 為 `user_args`；遞迴解析未加引號之 `cmd /c` / `powershell -Command` 多 token 指令尾。通過 Python 3.10–3.14 完整 CI 與 PyPI 隔離環境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.62`，commit `6da163f3`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-17 — v1.9.8 Catalog 同步與靜態 Python `-c` 內嵌產物／P2 誘餌 `--write-report` 防護驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.7` / plugin `0.5.61`，commit `39ac73cf`，PR #359，PyPI `research-hub-pipeline==1.12.7`；承接 `v1.12.6` / PR #358、`v1.12.5` / PR #357、`v1.12.4` / PR #356、`v1.12.3` / PR #355、`v1.12.2` / PR #354、`v1.12.1` / PR #353 與 `v1.12.0` / PR #352）：** 透過 `_SubcmdTracker.step_ex` 派送純靜態 AST Python `-c`（`_extract_python_inline_candidates` 含 `_resolve_ast_path_expr` 支援常數、區域指派、f-string、`Path /`、`os.path.join`、`Path(...).mkdir()`/`open()` 與 `subprocess.*`）及 `SyntaxError`／`Rscript -e` 字串回退擷取（`_extract_quoted_string_candidates`），保護 `results/` 之外既存與未來產物（如 `outputs/inline_out.csv`、`outputs/mk_dir/`、`outputs/noext`）且不沾附尾端逗號或 `_IO_MODE_STRINGS`（`w`、`r`、`c`）誤擋無關誘餌；於 `=` 連接之 `--command=`/`--cmd=` 套用 `allow_subcmd_flags` 保護未建立參數免遭誤拆，並防堵 Pass-1 未建立 POSIX `\` 跳脫空白路徑鏈誤擋根目錄誘餌（同時保留 Windows 結尾反斜線目錄與接續旗標保護），通過 Python 3.10–3.14 完整 CI 與 PyPI 隔離環境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.61`，commit `39ac73cf`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-17 — v1.9.7 Catalog 同步（`academic-writing-skills` `2.2.0`）（T1）

- **`academic-writing-skills`（`2.2.0`，commit `3a6e40af`，PR #68）：** 新增純淨 MIT 版 `publication_clean.mplstyle` 與 `publication_figure_template.py`（三語鏡像並納入 `adapter.json` 186 檔與全部 7 個 flat host shims）、於 `audit_figure_style.py` 增設 `FIG008`（`< 11 pt` 微小文字）與 `FIG009`（`.bar_label()` 雜訊）AST 檢查、新增確定性產生器 `scripts/generate_example_figures.py` 並重繪 18 張 Before/After 量化範例圖；上游通過 `42/42` 迴歸測試、`575` 項本地端 pytest 及 Ubuntu CI 中英實測渲染。
- **Manifest observation 同步：** 在 `test-corpus/integration/manifest-observations.json`、`tests/test_academic_manifest_observation.py` 與 `.claude-plugin/marketplace.json` 同步 `academic-writing-skills`（`2.2.0`，commit `3a6e40af`）。

## 2026-12-17 — v1.9.6 Catalog 同步與腳本 `-c` 參數／Windows 混合分隔結尾反斜線 `--write-report` 防護驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.6` / plugin `0.5.60`，commit `c4e1cdd4`，PR #358，PyPI `research-hub-pipeline==1.12.6`；承接 `v1.12.5` / PR #357、`v1.12.4` / PR #356、`v1.12.3` / PR #355、`v1.12.2` / PR #354、`v1.12.1` / PR #353 與 `v1.12.0` / PR #352）：** 以具狀態之命令位置分類器（`_SubcmdTracker`、`_classify_executable_token` 與 `_extract_single_argv_token` 路徑優先解析）取代無差別子命令旗標比對，讓使用者腳本 `-c`／`--command`／`--cmd` 參數（如 `python scripts/train.py -c "configs/my cfg.yml"`、`["python", "scripts/train.py", "-c", "configs/run -v2.yml"]`、`bash scripts/run.sh -c ...`）維持完整路徑而不誤拆為誘餌，同時保留真正巢狀子命令遞迴解析（`srun -u bash -ce`、`uv run --with pyyaml bash -lc`、`cmd /c`、`powershell -Command`）；並限定 Pass-1 POSIX 反斜線跳脫合併與單引號區間處理，確保混合分隔符之 Windows 結尾反斜線（`outputs/win_trail\`）接續旗標（`--config=configs/train.yml`）與含撇號 Windows 檔名均受 `--write-report` 保護；上游通過 `pytest tests/test_analysis_verifier.py` 與 PyPI 隔離環境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.60`，commit `c4e1cdd4`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-16 — v1.9.5 Catalog 同步與結構化 `list[str]` argv／Windows 特殊字元檔名 `--write-report` 防護驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.5` / plugin `0.5.59`，commit `abc21ff3`，PR #357，PyPI `research-hub-pipeline==1.12.5`；承接 `v1.12.4` / PR #356、`v1.12.3` / PR #355、`v1.12.2` / PR #354、`v1.12.1` / PR #353 與 `v1.12.0` / PR #352）：** 於 `_collect_protected_write_targets` 保留結構化 `list[str]` / `argv` 元素邊界（`_extract_structured_argv_candidates` 與 `_extract_single_argv_token`），完整保護含連字號或分號之旗標值（`--config=configs/run -v2.yml`、`--config=configs/run;final.yml`），並於 `_extract_command_candidates` 導入 Microsoft `CommandLineToArgvW` + POSIX shell 雙路解析（`_tokenize_windows_argv` + `_tokenize_posix_shell`），確保未加引號之 `&`、`;`、`'` 或結尾反斜線 Windows 路徑（`scripts/fit&eval.py`、`scripts/o'neill_fit.py`、`outputs\win_trail\`）受 `--write-report` 保護，且不誤擋根目錄無關誘餌檔案；上游通過 `pytest tests/test_analysis_verifier.py` 與 PyPI 隔離環境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.59`，commit `abc21ff3`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-16 — v1.9.4 Catalog 同步與整段 Windows/POSIX 命令引號 `--write-report` 防護驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.4` / plugin `0.5.58`，commit `8acb991d`，PR #356，PyPI `research-hub-pipeline==1.12.4`；承接 `v1.12.3` / PR #355、`v1.12.2` / PR #354、`v1.12.1` / PR #353 與 `v1.12.0` / PR #352）：** 以具狀態之混合 POSIX/Windows argv 解析器（`_tokenize_hybrid_argv`、`_looks_like_subcommand` 與獨立 `list[str]` `--flag=value` 處理）取代 `_extract_command_candidates()` 單純 regex 斷詞，確保整段加引號旗標（`"--config=configs/my cfg.yml"`、`'--config=configs/single quoted.yml'`、`subprocess.list2cmdline(...)`）、Windows 雙引號反斜線跳脫、`list[str]` argv 參數值與巢狀 `bash -lc` 命令均受 `--write-report` 保護，同時保留無旗標檔名內的 `=`；上游通過 `pytest tests/test_analysis_verifier.py` 與 PyPI 隔離環境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.58`，commit `8acb991d`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-16 — v1.9.3 Catalog 同步與方括號字面路徑／引號含空白命令／未來 glob `--write-report` 防護驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.3` / plugin `0.5.57`，commit `d2e25e9e`，PR #355，PyPI `research-hub-pipeline==1.12.3`；承接 `v1.12.2` / PR #354、`v1.12.1` / PR #353 與 `v1.12.0` / PR #352）：** 封鎖含方括號字面檔名（`checkpoints/model[1].bin`、`outputs/fold[1]/`）、引號含空白腳本與設定路徑（`_extract_command_candidates`），以及 `./` 前綴或根目錄未來 glob（`_compile_workspace_glob_regexes`）；上游通過 `pytest tests/test_analysis_verifier.py` 與負向情境使用者 E2E `PASS`。
- **Manifest observation 同步：** 更新 `research-hub`（`0.5.57`，commit `d2e25e9e`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`。

## 2026-12-16 — v1.9.2 Catalog 同步與完整證據清單 `--write-report` 防護驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.2` / plugin `0.5.56`，commit `c12212ba`，PR #354，PyPI `research-hub-pipeline==1.12.2`；承接 `v1.12.1` / PR #353 與 `v1.12.0` / PR #352）：** 將 `--write-report` 防護擴大至整個工作區宣告與執行證據清單，不因 `--data` / `--results` 篩選或狀態而略過（涵蓋 `data/`、`results/`、`data_dictionary.yml`、`experiment_matrix.yml`、`project_manifest.yml`、run receipt `inputs`/`outputs`/`execution`、`.research/workflow_state.yml`、萬用字元與未建立結尾斜線目錄）；上游通過 `pytest tests/test_analysis_verifier.py` 與負向情境使用者 E2E `PASS`。
- **Manifest observation 與圖片校驗同步：** 更新 `research-hub`（`0.5.56`）於 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json`，將 `docs/img/image-2-assets.sha256` 擴展為 15 張已審查 PNG 完整清單並對齊 `docs/img/image-2-generation.md`。

## 2026-12-16 — v1.9.1 Catalog 同步與強化版 `research-analysis-verifier` 驗證（T1）

- **`research-analysis-verifier`（`research-hub` `v1.12.1` / plugin `0.5.55`，commit `b494d187`，PR #353，PyPI `research-hub-pipeline==1.12.1`；承接 `v1.12.0` / PR #352）：** 強化 `--write-report` 證據保護、嚴格 `RUNS` 溯源驗證、分案別 `FIGURES` claim 檢查與 `--project` 唯讀零寫入派送；上游通過 `pytest tests/test_analysis_verifier.py`（27/27）與負向情境使用者 E2E `PASS`。
- **Manifest observation 同步：** 在 `test-corpus/integration/manifest-observations.json` 與 `.claude-plugin/marketplace.json` 同步 `research-hub`（`0.5.55`）、`academic-writing-skills`（`2.1.2`，commit `95f3295a`，PR #67）與 `antigravity-delegate`（`0.1.7`，commit `26d53802`，PR #8）。

本次 pass 涵蓋 2026-05-09 當時 catalog 內的 14 支 skill。
`gap-to-topic`（2026-05-21 在 catalog v1.5.6 新增）已於 2026-05-21 單獨做過
dogfood 驗證——catalog v1.5.7 記錄其 `verification_status: pass`（tier T1），
詳見 [`catalog/skills.yml`](../catalog/skills.yml) 的 `verification_notes`。
會併入下一次完整驗證 pass。

## 本次 pass 變更

2026-04-25 那次 pass 把 6 個純推理 skill 從 T3 升到 **T1**：建好真實 5 篇論文 test corpus（AI agents + 社會互動主題，由 `research-hub search` 抓取），逐個 skill 端到端跑過。所有產出 commit 在 `test-corpus/ai-agents-social-interaction/`。

2026-05-09 這次 pass 清掉剩下兩個非 T1 項目：

- **codex-delegate**：caveat ⚠ → ✓ pass（T2 → T1）。先前 `gpt-5.5` model mismatch 的 caveat 已由上游 PR [WenyuChiou/codex-delegate#1](https://github.com/WenyuChiou/codex-delegate/pull/1) 在 skill 自己的 SKILL.md 解掉：新增 Model Selection（`-m gpt-5.4` 與 `~/.codex/config.toml` override）、Non-Interactive Shell Note（`< /dev/null` 要求）、Quota Fallback（`.fallback_claude` sentinel）、Multi-Agent Coordination（leaf 角色）、Five Workflow Patterns 五段；同時 `references/patterns.md` 提供可貼上的 prompt 模板。
- **paper-summarize**：T2 thin → T1。上游 PR [WenyuChiou/research-hub#31](https://github.com/WenyuChiou/research-hub/pull/31) 把 skill 既有的 23 個端到端測試（stub LLM、真實 Obsidian 寫入、Zotero rollback 不變式）寫進 SKILL.md 的 `## Verification` 區塊。先前的 T2 評等是文件落差，不是覆蓋率落差 — 測試套件其實已端到端覆蓋。
- **research-hub-multi-ai**：保留 T1，但角色重新定位。上游 PR [WenyuChiou/research-hub#30](https://github.com/WenyuChiou/research-hub/pull/30) 把它定位為 router / leaves 架構中的 router；現在只有「同一回合需要 ≥2 個 delegate」才會觸發，並寫出 `.coord/multi_ai_plan.md`。先前 9 步 routing 計畫的產物 `test-corpus/ai-agents-social-interaction/.research/multi-ai-routing-decision.md` 仍是 router 化前的有效歷史 artifact，保留。

## 驗證等級

- **T1 — 功能 smoke test。** 用真實輸入啟動 skill；檢查輸出。能抓到「CLI 跑不起來」與「指令語法跟文件 drift」。
- **T2 — Binary / SKILL.md 健康檢查。** 外部 CLI 版本探測 + 一次端到端呼叫。給「價值在外部 CLI」的 delegate skill 用。
- **T3 — SKILL.md 內部審查。** Frontmatter、結構、reference 檔案檢查。給純推理 skill 用 — 這類 skill 的 runtime 是 Claude 自己的對話 context，沒法獨立「跑」，但內部一致性與支援 tooling 仍可驗。

T3 不代表較弱，只是反映純推理 skill 性質不同。對這類 skill 最強的證據，是 catalogued 行為符合使用者實際在做的事（例如 `banned_words.md` 真的含有使用者自己 `CLAUDE.md` 描述的詞）。

## 14 個 skill 總覽（簡表）

| # | Skill | Tier | 狀態 | 證據摘要（詳見英文） |
|---|---|---|---|---|
| 1 | `research-hub` | T1 | ✓ pass | doctor 全綠 + 真實 search 回傳 3 筆結果；test corpus 全套 ingest |
| 2 | `literature-triage-matrix` | T1 | ✓ pass | `literature_matrix.md`（5 篇 × 9 欄比較表） |
| 3 | `notebooklm-brief-verifier` | T1 | ✓ pass（雙模式） | research-hub-managed 與 manual fallback 同樣抓到 1/5 source coverage 的真實 NLM 缺漏 |
| 4 | `research-context-compressor` | T1 | ✓ pass | `.research/{project_manifest,experiment_matrix,data_dictionary}.yml` 都 parse 過 |
| 5 | `research-project-orienter` | T1 | ✓ pass | `orientation_memo.md`（讀 0 個 `.research/` 外的檔案） |
| 6 | `research-hub-multi-ai` | T1 | ✓ pass | router 化前 9 步 routing 計畫 + 本次重新定位為 ≥2 delegate router |
| 7 | `paper-memory-builder` | T1 | ✓ pass | `claims.yml` 5 個 claim 抽出；`figures.yml` 空（誠實的 abstract-only run） |
| 8 | `paper-summarize` | T1 | ✓ pass | 23 個端到端測試（stub LLM + 真 Obsidian + Zotero rollback），已寫進 skill SKILL.md |
| 9 | `academic-writing-skills` | T1 | ✓ pass | banned-word 稽核找到 `leveraging`、`crucial`、`highlight`（符合 `banned_words.md`） |
| 10 | `zotero-skills` | T1 | ✓ pass | local API 回傳 `我的文獻庫` 真實 collection；test corpus ingest 走過 |
| 11 | `codex-delegate` | T1 | ✓ pass | `gpt-5.5` caveat 已解；wrappers 預設 `-m gpt-5.4`；leaf 角色寫進 SKILL.md |
| 12 | `gemini-delegate`（歷史、已 retired） | T2 | ✓ historical pass | `gemini -p "Say only PING"` 回傳 `PING`；不要作為目前安裝指令 |
| 13 | `research-design-helper` | T1 | ✓ pass | `design_brief.md` 5 段都填好，含 Cliff's δ 等具體可證偽條件 |
| 14 | `zotero-library-curator` | T1 | ✓ pass | 抓出真實 vault 的 10 個重複 DOI、44 對 case-only 重複 tag、435 個 sparse tag |

**統計：** 14 ✓ pass · 0 ⚠ caveat · 0 ✗ fail · 0 not_yet · **14 個 skill 中 13 個達到 T1**，剩下 1 個（gemini-delegate）保持 T2 — 對「價值在外部 CLI」的 delegate skill 來說，T2 就是合適的等級。

## 進一步資訊

- **完整逐項命令、預期、實際輸出與分支判斷：** [verification.md](verification.md)（英文）
- **未結 follow-up：** [verification.md#open-follow-ups](verification.md#open-follow-ups)（英文）
- **整體 pipeline 與 stage 對應：** [pipeline.md](pipeline.md) 或 [pipeline.zh-TW.md](pipeline.zh-TW.md)
- **Skill catalog 機器可讀來源：** [`catalog/skills.yml`](../catalog/skills.yml)

---

## 2026-05-20 — Phase 5.3.b 端到端驗證(中文摘要)

跟上面的 T1/T2 逐項 skill 驗證**性質不同**。上面的 pass 是針對單個
skill 對真實 input 的行為。這次 pass 是針對 **marketplace 的安裝
路徑本身** —— `claude plugin marketplace add` → `claude plugin
install` → bare-name skill 解析整套鏈條 —— 在乾淨機器上跑。

**測試環境:** Windows 11 / Claude Code 2.1.142 / git-bash 5.2.37 /
Python 3.14。測試者:Claude(Opus 4.7),在 maintainer 機器上。
完整 artifact 放在 `/tmp/airs-verify/`(00–15),沒 commit,但相關
輸出引用在英文版
[verification.md §2026-05-20](verification.md#2026-05-20--phase-53b-end-to-end-verification)。

### Phase A — install round-trip

| Step | 指令 | 結果 |
|---|---|---|
| 1 | `claude plugin marketplace add WenyuChiou/ai-research-skills` | ✅ "Successfully added marketplace" |
| 2 | `bash scripts/install-all.sh` | ✅ 5/5 plugin 安裝完成 |
| 3 | `claude plugin list` | ✅ 5 個都顯示 `Status: ✔ enabled, Scope: user, Version: 0.1.0` |
| 4 | 14 個預期 skill 名字可以用 bare name 解析 | ✅ 在乾淨 `claude -p` session 全部解析得到 —— 但其中一個(`zotero-skills`)解析到錯的副本;見下方[靜默 skill-name 碰撞](#找到一個靜默的-skill-name-碰撞zotero-skills) |

**文件勘誤:** 原本的 verification recipe 預期 plugin 安裝後 skill 會
解開到 `~/.claude/skills/<name>/`,事實上不會 —— Claude Code 把
plugin skill 放在
`~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/skills/<skill>/`,
然後透過 `.claude-plugin/plugin.json` 的 auto-discovery 註冊。
驗證該檢查的應該是「`claude -p` 是否能用 bare name 解析到
`Skill(skill=<name>)`」,而不是 `~/.claude/skills/` diff。這次
pass 改用前者。

### Phase B — 每個 skill 的觸發測試(14 / 14)

對 14 個預期 skill 名字,各餵一個代表性 trigger prompt 到乾淨
`claude -p` session,記錄它會 route 到哪個 skill。14/14 命中。

完整 trigger 表跟 prompt 文字看英文版
[verification.md §2026-05-20 — Phase B](verification.md#phase-b--per-skill-trigger-14--14)。

**#11 的小註記:** `academic-writing-skills` 可以 route 到,但
"banned" 這個字在 plugin description 裡是隱含("GPT-style prose
cleanup")不是字面寫出來,所以信心降到 medium。未來小幅微調 description 是
候選改進。

### 找到一個靜默的 skill-name 碰撞(zotero-skills)

**白話版總結。** Catalog 5 個 plugin 裡有兩個都註冊了名叫
`zotero-skills` 的 skill。當你說「search 我 Zotero library tag 是 X 的
item」之類 Claude Code auto-trigger 挑到 `zotero-skills` 時,**它每次都會
落在 `research-workspace` 裡內嵌的那份**(那是 research-hub 帶的舊大份
副本)—— **絕對不會**落在 standalone `zotero-skills` plugin(canonical 那份)
上。沒錯誤訊息、沒 prompt、沒 warning —— bare-name 解析就直接 hit 到
registry 順序排第一的那個。

**實際影響。** 大部分 prompt 兩份副本做的事一樣,使用者通常不會注意到。
但如果你想用的是 standalone canonical 新加的某個行為,你的 prompt 會落
在舊的內嵌副本上,然後你會困惑為什麼新 feature 沒生效。

**證據。**

| 來源 plugin | 磁碟路徑 | SKILL.md 大小 | 註冊名稱 |
|---|---|---|---|
| `research-workspace`(research-hub 內嵌) | `…/research-workspace/0.1.0/skills/zotero-skills/` | 11,321 B(舊、較大) | `zotero-skills` |
| standalone `zotero-skills`(canonical) | `…/zotero-skills/0.1.0/skills/zotero-skills/` | 4,391 B(canonical) | `zotero-skills` |

**Phase 2 修好之前的 workaround。** 用 qualified 形式強制指定 canonical
那份。在 Claude Code prompt 裡:

```
Skill(skill="zotero-skills:zotero-skills")
```

`<plugin-name>:<skill-name>` 這個寫法(`zotero-skills:zotero-skills`)
能 disambiguate,因為 canonical 那份剛好 plugin name 跟 skill name
都叫同樣的。research-workspace 那份內嵌的對應寫法則是
`research-workspace:zotero-skills`。**只有真的需要 canonical
standalone 時才用 qualified form**;一般 Zotero workflow,內嵌那份就夠了。

**正確修法**是從 `WenyuChiou/research-hub` 刪掉 `skills/zotero-skills/`,
讓 canonical standalone 成為唯一來源。research-hub 那邊一個 PR 就解決。
但**目前被 Phase 2 hard-gate 擋住**(這 round 不能改 research-hub 的源碼),
會在 Phase 2 Task B1 + E4 視窗一起處理。屆時 bare-name 解析就會回到安全狀態。

**分類:** pre-existing —— 早於 Phase 5.3.b 驗證。
**延後到:** Phase 2。

### 這次 pass **沒有**做的事(誠實列出落差)

- **跨 model second-opinion routing**(Codex / Gemini 當第二 judge) ——
  還在 v0.3 backlog,這次沒跑。
- **使用者真實資料上的 skill 行為驗證** —— 已由 2026-04-25 / 2026-05-09
  的 T1 pass 涵蓋,這次沒重跑。
- **`marketplace.json` `ref:` 釘到 v0.1.0 tag** —— 還在 default
  branch。路線圖項目見
  [`docs/design-philosophy.md`](design-philosophy.md) §Roadmap。
- **水資源 / agent-based modeling 以外的 domain 驗證** —— 還寫在
  README §限制 裡。

### 結論

Marketplace 安裝 + 每個 skill 的 auto-trigger 在乾淨 Claude Code
2.1.142 機器上 **PASSES**。找到一個靜默碰撞已記錄;修法因 hard-gate
延後到 Phase 2。這 addendum 落地後標 `v1.4.2` tag。

---

## 2026-05-20 — Phase 6 post-merge re-verification on v1.5.0

對 v1.5.0(`1b557fc`)HEAD 重跑 Phase 5.3.b 的 install + trigger 流程,
再加三個 dogfood walk 對著 Phase 6 PR-2 新加的文件
(`docs/examples.md`、`docs/glossary.md`、README 時間/成本表 + Zotero
備份提醒)走一遍,看新文件有沒有把 agent-team 分析指出的落差補起來。

**測試環境:** Windows 11、Claude Code 2.1.145、git-bash 5.2.37、Python
3.14。**測試者:** Claude(Opus 4.7),在維護者機器上跑。
所有輸出收在 `~/airs-verify-phase6/`(00 baseline → 11 dogfood notes)
—— 沒 commit。Phase B 每個 trigger 都用一個獨立的 `claude -p` 程序、
`< /dev/null` 把 stdin 關掉,確保 in-session skill registry 不會污染結果
(Phase 5.3.b 的方法論教訓)。

### Phase A —— install 來回

| 步驟 | 指令 | 結果 |
|---|---|---|
| 1 | `claude plugin marketplace remove ai-research-skills` | ✅ "Successfully removed" |
| 2 | `claude plugin marketplace add WenyuChiou/ai-research-skills` | ✅ "Successfully added marketplace" |
| 3 | 從 v1.5.0(`1b557fc`)`git clone --depth 1` 後跑 `bash scripts/install-all.sh` | ✅ 5/5 plugin 都裝起來 |
| 4 | `claude plugin list` | ✅ 5 個都 `Status: ✔ enabled`、`Scope: user`、`Version: 0.1.0`:`academic-writing-skills`、`codex-delegate`、`gemini-delegate`、`research-workspace`、`zotero-skills` |

### Phase B —— 14 個 skill auto-trigger

每個 prompt 都餵給一個獨立的 `claude -p`;結尾 sentinel 要 model 回報
有沒有真的呼叫 Skill tool。結果:

| # | 預期 | Sentinel 回報 | 分類 |
|---|---|---|---|
| 1 | `research-hub` | `research-workspace:research-hub` | ✅ hit(qualified) |
| 2 | `research-hub-multi-ai` | `agent-collab-workspace:agent-task-splitter` | ⚠ routing 重疊 —— 見下方說明 |
| 3 | `research-context-compressor` | `research-workspace:research-context-compressor` | ✅ hit(qualified) |
| 4 | `research-project-orienter` | `research-workspace:research-project-orienter` | ✅ hit(qualified) |
| 5 | `research-design-helper` | `research-design-helper` | ✅ hit(bare) |
| 6 | `literature-triage-matrix` | `research-workspace:literature-triage-matrix` | ✅ hit(qualified)—— skill 先問論文來源才產出 matrix |
| 7 | `paper-memory-builder` | `paper-memory-builder` | ✅ hit(bare) |
| 8 | `paper-summarize` | `NONE` | ⚠ 回覆裡有指名 `paper-summarize` 但沒實際呼叫 —— model 先問 cluster 名稱 |
| 9 | `notebooklm-brief-verifier` | `notebooklm-brief-verifier` | ✅ hit(bare) |
| 10 | `zotero-library-curator` | `zotero-library-curator`(重跑後成功;第一次 180 秒 timeout) | ✅ hit(bare) |
| 11 | `academic-writing-skills` | `NONE` | ⚠ 回覆裡有指名 `academic-writing-skills`/`banned-word-auditor` 但沒實際呼叫 —— model 先問段落文字;見下方 C2(餵真實文字後輸出符合 examples.md 表格) |
| 12 | `zotero-skills` | `zotero-skills:zotero-skills` | ✅ hit 在 canonical 標準版 standalone(qualified form 把 §2026-05-20 Phase 5.3.b 記錄的靜默碰撞繞過) |
| 13 | `codex-delegate` | `codex-delegate:codex-delegate` | ✅ hit(qualified) |
| 14 | `gemini-delegate` | `NONE` | ⚠ 回覆裡有指名 `gemini-delegate` 但沒實際呼叫 —— model 先問 brief 內容 |

計數:
- **嚴格(Skill tool 真的被呼叫)**:10 / 14。
- **寬鬆(回覆有指名正確 skill,不管有沒有 invoke)**:13 / 14。
  *(Trigger 2 兩個計數都不計 —— 觸發的是不同 skill,不是預期的那個。)*
- **Routing 重疊**:1(trigger 2)。

非嚴格結果的說明:

- **Trigger 2 —— routing 重疊。** prompt「task 需要 codex + gemini」更
  貼近 `agent-collab-workspace:agent-task-splitter` 的描述,不是
  `research-hub-multi-ai`。`CLAUDE.md` 本身就把 ≥2-delegate prompt
  路給 `agent-task-splitter`,所以這是跨 marketplace 的設計重疊,不
  是本 catalog 這邊的 router 失誤。要釐清 router-vs-splitter 分工,
  需要同時改 research-hub(`research-hub-multi-ai` 描述)與
  `agent-collab-skills`(`agent-task-splitter` 描述)—— HARD-GATED,
  超出本 catalog repo 範圍。
- **Trigger 6 —— skill 已觸發、inline 要求輸入。** `literature-triage-matrix`
  正確解析且 Skill tool 有呼叫(計入嚴格 10)。skill 在回覆裡要求論
  文來源清單,符合其文件介面;這是保守-正確,不是失誤。
- **Trigger 8、11、14 —— 回覆有指名 skill 但未實際呼叫。** model 認出
  正確 skill(`paper-summarize`、`academic-writing-skills`、
  `gemini-delegate`),但先問需要的輸入(cluster 名稱、段落文字、
  brief 內容)才會 invoke Skill tool。這三個是嚴格/寬鬆計數落差的
  根據(寬鬆 13 = 嚴格 10 + 這三個)。下面 C2 顯示一旦有實際文字
  餵進去,`academic-writing-skills` 就會輸出 `docs/examples.md` 文
  件記錄的表格形狀。input-first 是這類 skill 的正確預設;這裡用的是
  探針 prompt,不是完整任務句。

### Phase C —— 三個 dogfood walk 對著 Phase 6 PR-2 新文件

| # | Walk | 結果 | 證據 |
|---|---|---|---|
| C1 | 「比較 5 篇論文」→ `literature-triage-matrix` | ⚠ partial | skill 經 Phase B trigger 6 正確解析(`research-workspace:literature-triage-matrix`)。skill 先問論文來源才能產 matrix;沒實際輸入就沒法端到端驗證 9-欄形狀。Skill 行為是保守-正確;形狀驗證留到下回合。 |
| C2 | 「audit 這段段落 banned word」→ `academic-writing-skills` | ⚠ partial | 拿 `docs/examples.md` 範例 input 重跑。輸出 ✅ 對得起 `docs/examples.md` §academic-writing-skills 的 banned-word audit 表格(Severity / Term / Span / Replacement / Reason)。抓到 `leverages`、`novel`、`comprehensively`、`multifaceted`、`robustly`、`demonstrating`、`significantly`、`delve`、`proposed` —— 一句話 9 個 hit。Sentinel 回 `NONE` 但回覆內容就是 audit 表格;這是 sentinel 協定的雜訊,不是 skill miss。**D6 發現**:整段回覆裡完全沒有提到 `paper-memory-builder`、`.paper/` 或 `claims.yml` —— auto-router 沒向使用者點出 upstream skill 依賴。已在 Phase 2 backlog(research-hub 裡的 SKILL.md 描述)。 |
| C3 | 「audit 我的 Zotero library」→ `zotero-library-curator` | ⚠ partial | skill 對維護者的真實 Zotero 庫跑了一次 read-only audit:1,191 個 item、4 個重複 DOI(8 個 item,4 個可移除)、331 個 orphan(27.8%,其中 96% 來自 2026-01 的一次 bulk-import)。輸出 preview-only,實際刪除動作交回給 `zotero-skills`。形狀 ✅ 對得起 `docs/examples.md` §zotero-library-curator。**Backup 提醒發現**:README 的 `⚠️ Back up before any Zotero CRUD` 區塊沒有出現在 skill 回覆裡。skill 有說「verify which copy has the PDF attachment」「Don't blanket-delete」—— 有用,但不是 Zotero RDF export 那一步。要把 backup 建議寫進 curator SKILL.md 是 research-hub 那邊的事 —— Phase 2 hard-gated。 |

### 這次驗證實際出的修補

無 —— 驗證確認 v1.5.0 狀態。每個找到的落差都在 research-hub 那邊,
全部落在 Phase 2 hard-gate 內,所以本 catalog repo
(`WenyuChiou/ai-research-skills`)這回合沒有可修的東西。
`marketplace.json` 維持在 1.5.0;這個 addendum 不對應新 tag。

### 這回合**沒有**修的已知問題

進 Phase 2 backlog(全部都是 research-hub source-repo 編輯,要等
「research-hub 可以」才能動):

1. `research-hub-multi-ai` 跟 `agent-collab-workspace:agent-task-splitter`
   在 ≥2-delegate prompt 上的 routing 重疊 —— 要同時改 research-hub
   (給 `research-hub-multi-ai`)與 `agent-collab-skills`
   (給 `agent-task-splitter`)的 SKILL.md 描述。
2. `academic-writing-skills` 回覆沒提示使用者上游 `paper-memory-builder`
   依賴 —— research-hub 那邊改描述。
3. `zotero-library-curator` 回覆沒把 README 的 Zotero RDF 備份建議重述
   給使用者 —— research-hub 那邊改 SKILL.md。
4. 加上前幾回合已堆起來的四個 Phase 2 backlog
   (`paper-memory-builder` 防資料外洩 schema;`research-hub`
   `plugin.json` 宣告 3 個 skill 但實際 ship 11 個;`zotero-skills`
   靜默碰撞的真正修法;auto-trigger 關鍵字重疊的五個 SKILL.md 描述
   重寫)。

### 這次驗證**沒**涵蓋的部分

- 外部使用者 —— 使用資料仍 N=1(只有維護者)。
- 跨 model 第二意見 judge(Codex / Gemini 當第二 reviewer)—— v0.3 backlog。
- 水資源 / agent-based modeling 以外的 domain 一般化 —— v0.3 backlog。
- banned-word + overclaim audit 在語料庫尺度的 false-negative /
  false-positive rate 校正 —— v0.3 backlog。

### 方法論教訓(留給下回合)

- `claude -p` 一定要加 `< /dev/null` 把 stdin 關掉,不然會跳「no
  stdin data received in 3 s」然後直接退出、prompt 根本沒跑。
- 結尾 sentinel(`__SKILL_USED__: <name-or-NONE>`)只有在 Skill tool
  真的觸發時才是可靠 measurement。純對話內 reasoning 的 skill(像
  banned-word-auditor 這類)可以在不註冊 `Skill()` 呼叫的情況下,
  就把文件記錄的輸出 ship 出來;這種情況算 ⚠,不算 ❌,要拿回覆
  內容當真實訊號。
- 探針 prompt 不等於完整任務句。對「需要論文清單 / cluster 名 /
  段落文字 / brief 內容」這類 skill,auto-router 保守、先問輸入是
  正確預設。探針集應該預期有相當比例的 input-first 回覆,並以「正
  確 skill 是否被指名」而不是「`Skill()` 有沒有被呼叫」當判準。

### 這次 pass 的結論

Phase A 通過(5 / 5 ✔ enabled)。Phase B 嚴格 10 / 14,其餘四個都
有解釋:一個是 `CLAUDE.md` 跨 marketplace routing 刻意造成的重疊,
三個是 input-first 保守回覆、回覆內已指名正確 skill。Phase C 三個
walk 都是 ⚠ partial,所有底層落差都在 research-hub source 檔案、
落到 Phase 2 backlog。Marketplace 安裝 + skill 解析路徑在 v1.5.0
是完整的;這回合本 repo 沒有修補 PR。
