<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8 階段研究流程圖](docs/img/readme-hero.zh-TW.png)](docs/pipeline.zh-TW.md)

# AI Research Skills

**把你的 AI 助理變成懂學術規矩的研究搭檔——從找文獻、驗缺口、設計研究，一路到證據對齊寫作與審稿準備。**

[![Claude Code](docs/img/logos/claude-code.svg)](docs/install.zh-TW.md)
[![OpenAI Codex](docs/img/logos/codex.svg)](docs/install.zh-TW.md)
[![Google Gemini](docs/img/logos/gemini.svg)](docs/install.zh-TW.md)
[![Antigravity](docs/img/logos/antigravity.svg)](docs/install.zh-TW.md)
[![Cursor](docs/img/logos/cursor.svg)](docs/install.zh-TW.md)
<br/>
[![Zotero](docs/img/logos/zotero.svg)](docs/setup-guide.zh-TW.md)
[![Obsidian](docs/img/logos/obsidian.svg)](docs/setup-guide.zh-TW.md)
[![NotebookLM](docs/img/logos/notebooklm.svg)](docs/setup-guide.zh-TW.md)
[![License: MIT](docs/img/logos/mit-license.svg)](LICENSE)

[8 階段路線圖](docs/pipeline.zh-TW.md) · [17 個技能清單](docs/skill-directory.zh-TW.md) · [安裝指南](docs/install.zh-TW.md) · [範例產出](docs/examples.zh-TW.md)

</div>

---

## 1. 一鍵安裝

**方案 A** 30 秒部署 17 顆開放 [`SKILL.md`](docs/install.zh-TW.md)；**方案 B** 另含本機閱讀桌與 Zotero／Obsidian／NotebookLM 整合。

### 方案 A — 一鍵部署全部 17 個 Skills（自動偵測 AI 環境）

```bash
# macOS / Linux / Git Bash：自動檢測 Git、Python 與 AI 工具並一次部署 17 顆技能
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
bash ai-research-skills/scripts/deploy.sh --platform auto
```

```powershell
# Windows PowerShell：自動檢查環境就緒度並部署到已安裝的 AI 目錄
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
powershell -ExecutionPolicy Bypass -File .\ai-research-skills\scripts\deploy.ps1 -Platform auto
```

或用 **Claude Code** 外掛市集直接安裝：

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
```

### 方案 B — 視覺工作台與工具連接

```bash
pip install -U research-hub-pipeline
research-hub setup        # host 與 Zotero / Obsidian / NotebookLM
research-hub doctor       # 檢查 Python 與連線環境
research-hub open --demo  # 開啟本機 Reading Desk 與矩陣
```

<details>
<summary>📦 環境與 MCP 前置需求（點開查看）</summary>

| 項目 | 狀態 | 用途 | 檢查 / 文件 |
|---|---|---|---|
| **AI 平台**（`Claude Code` · `Codex` · `Gemini` · `Antigravity` · `Cursor`） | 必備 | 讀取並執行 17 顆 `SKILL.md` | `deploy.sh` / `deploy.ps1` 自動偵測 |
| **Git · Python 3.10+** | Git / 選配 | 拉取技能／執行 `research-hub` CLI | `git --version` · `research-hub doctor` |
| **Zotero 7 · Obsidian · NotebookLM** | 選配 | 書目、筆記庫與簡報同步（**寫入前先匯出 RDF 備份**） | [設定教學](docs/setup-guide.zh-TW.md) |
| **MCP（`research-hub-mcp` · `WebMCP`）** | 選配 | 用 `install --mcp --platform <host>` 綁定工作區工具 | [安裝指南](docs/install.zh-TW.md) |

</details>

**第一句提示詞：** *「幫我按方法、資料、主張與限制比較這 5 篇洪水代理人論文，保留矛盾結論並列出研究缺口。」*

---

## 2. 研究生命週期路線圖

每個階段皆以純文字 YAML／Markdown 接棒，跨視窗或換 AI 模型也不丟失脈絡：

[![AI Research Skills — 8 階段研究路線圖與 Skills・MCP・工具全景圖](docs/img/pipeline-overview.zh-TW.png)](docs/pipeline.zh-TW.md)

| 目前進度 | 階段與核心 Skills | 產出範例 |
|---|---|---|
| **找方向、整理大量文獻** | **Phase 1（1–2）：** `research-hub` · `paper-summarize` · `literature-triage-matrix` · `gap-to-topic` | [綜述 (.docx)](docs/example-literature-review-deliverable.zh-TW.docx) · [矩陣 (.md)](docs/example-literature-review-deliverable.zh-TW.md) · [選題 (.docx)](docs/example-topic-dossier.zh-TW.docx) |
| **收斂 RQ 與專案脈絡** | **Phase 2（3a–3b）：** `research-design-helper` · `research-context-compressor` · `research-project-orienter` | [設計書 (.md)](docs/example-design-brief.md) · `.research/project_manifest.yml` |
| **建模、跑實驗與製圖** | **Phase 3（4–6）：** `research-design-helper` · `codex-delegate` · `antigravity-delegate` | 實驗矩陣與診斷圖表 |
| **寫作、核對與模擬審稿** | **Phase 4（7–8）：** `paper-memory-builder` · `academic-writing-skills` · `paper-review` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |

---

## 3. 核心 Skills 與工具一覽

### 核心研究與寫作（11 顆）

| 任務 | Skill 名稱 | 核心用途 | 範例 |
|---|---|---|---|
| **檢索與分流文獻** | `research-hub` | 多軌搜尋（[Stage 1 原生文獻路線](docs/pipeline.zh-TW.md#1-找文獻)），記錄精讀深度 | [綜述 (.docx)](docs/example-literature-review-deliverable.zh-TW.docx) |
| **依類型精讀論文** | `paper-summarize` | 實證（7 段式）／理論（5 段式）結構化摘要 | 結構化筆記 |
| **比較 5–30 篇論文** | `literature-triage-matrix` | 產出 `方法 × 資料 × 主張 × 限制` 決策矩陣 | [矩陣 (.md)](docs/example-literature-review-deliverable.zh-TW.md) |
| **查核 NotebookLM** | `notebooklm-brief-verifier` | 比對 AI 簡報與原始文獻包，抓出漏讀與錯引 | 查核報告 |
| **書目庫健檢（唯讀）** | `zotero-library-curator` | 掃描重複 DOI 與缺漏標籤，僅出預覽建議 | 唯讀計畫 |
| **書目庫維護（讀寫）** | `zotero-skills` | 搜尋、批次標記、合併重複並安全掛載 PDF | 更新後書目 |
| **評估題目與研究缺口** | `gap-to-topic` | 三關卡檢驗：缺口開否、實質貢獻、資源可行性 | [選題 (.docx)](docs/example-topic-dossier.zh-TW.docx) · [`.gaps.yml`](docs/example-topic-dossier.gaps.yml) |
| **實驗與方法設計對話** | `research-design-helper` | 寫程式前釐清 RQ → 機制 → 基準 → 風險 | [設計書 (.md)](docs/example-design-brief.md) |
| **鎖定論文主張與圖表** | `paper-memory-builder` | 抽出主張與圖數值；無證據標記 `status: gap` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |
| **撰寫、去 AI 味與回覆審稿** | `academic-writing-skills` | 擴展大綱、術語審查、去 AI 腔與回覆信 | 手稿與回覆信 |
| **模擬審稿與領域檢核** | `paper-review` | 審稿人批判（SEM、AI/LLM、水資源／洪水模組） | 審查備忘錄 |

### 跨視窗記憶與分工（6 顆）

| 需求 | Skill 名稱 | 一句話角色 |
|---|---|---|
| **專案記憶不中斷** | `research-context-compressor` | 產生 `.research/` 專案清單省去重複掃描 |
| **新視窗快速接手** | `research-project-orienter` | 讀取 `.research/` 記憶檔產出精簡導覽 |
| **8 階段可控自動化** | `research-workflow-orchestrator` | 唯讀探索自動跑，關鍵決策一律暫停 |
| **依強項跨模型分工** | `research-hub-multi-ai` | 主模型留推理與審查，子任務派給外部 CLI |
| **高負載多檔與測試** | `codex-delegate` | 大量程式骨架與測試委派 Codex CLI |
| **小範圍機械式編輯** | `antigravity-delegate` | 邊界明確的機械式編輯交給 Antigravity CLI |

### 延伸簡報、圖解與工作台

| 需求 | 工具 / 專案 | 一句話功能與取得方式 |
|---|---|---|
| **論文轉簡報＋講稿** | [**`research-talk-coach`**](https://github.com/WenyuChiou/research-talk-coach) | 投影片架構、逐字講稿與 Q&A 準備（獨立倉） |
| **系統與機制解說圖** | [**`technical-visual-explainer`**](https://github.com/WenyuChiou/technical-visual-explainer) | 從總覽到細節的因果技術圖解（獨立倉） |
| **本機視覺化工作台** | [**`research-hub` Workstation**](https://github.com/WenyuChiou/research-hub) | SQLite 閱讀桌與盲點雷達（`pip install -U research-hub-pipeline`） |

---

## 4. 安全把關與文件

- **關鍵決策永遠由你拍板：** 寫入 Zotero、鎖定主張與最終投稿皆需人工確認（**寫入前請先匯出 Zotero RDF 備份**）。

<details>
<summary>驗證範圍與自動化檢查邊界（點開查看）</summary>

本目錄目前共收錄 17 個 skills（橫跨 5 個外掛包），主要針對英語與中文之水資源與代理人模擬研究實戰驗證；靜態結構與契約測試不代表 live host 行為已驗證，且每月 report-only health／drift 檢查僅稽核來源狀態且不會更新人工驗證日期，未解決的發現仍需人工審查（詳見 [驗證報告](docs/verification.zh-TW.md)）。

</details>

| 文件 | 連結 |
|---|---|
| 階段細節與範例 | [流程說明](docs/pipeline.zh-TW.md) · [範例展示](docs/examples.zh-TW.md) · [檢核表](docs/researcher-workflow-checklist.zh-TW.md) |
| 技能目錄與安裝 | [Skills 詳細目錄](docs/skill-directory.zh-TW.md) · [安裝指南](docs/install.zh-TW.md) · [環境教學](docs/setup-guide.zh-TW.md) |
| 架構與驗證報告 | [建構者指南](docs/for-agent-harness-builders.zh-TW.md) · [Runtime Contract](docs/runtime-contract.zh-TW.md) · [驗證報告](docs/verification.zh-TW.md) |

MIT License · 專為研究生、博士後與研究支援人員打造。
