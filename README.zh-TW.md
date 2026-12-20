<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8 階段研究流程圖](docs/img/readme-hero.zh-TW.png)](docs/pipeline.zh-TW.md)

# AI Research Skills

**這份目錄收錄 18 個開放的 `SKILL.md` 模組，供研究生、博士後與研究支援人員使用。**

本頁的圖解說明研究流程。另行安裝的本機工作臺可參考 [Research Hub 實際畫面（預覽版）](https://github.com/WenyuChiou/research-hub/blob/009c280394965ef9655b4abbf09c7b2d2febecf3/README.zh-TW.md#workspace-preview)。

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

</div>

## 快速開始

把兩篇公開摘要貼到 AI 助理中，標為 A、B。第一次試用不用安裝任何工具。

> 只根據這兩篇摘要，用最多 3 點說明證據支持什麼、哪裡有分歧或仍不確定，以及下一步最該讀哪個章節。每項發現都標出來源 A 或 B，需要查全文的地方請註明。

[查看以六篇虛構論文示範的文獻初篩範本](docs/example-literature-review-deliverable.zh-TW.md)

<details>
<summary>用兩個離線範例試用 Research Hub</summary>

先[啟用 Python 3.10 以上的虛擬環境](docs/setup-guide.zh-TW.md#hub-venv)，再執行 `python -m pip install -U research-hub-pipeline`。確認 `research-hub open --help` 列出 `--demo` 和 `--root`。請用新資料夾存放範例。

```bash
research-hub open --demo --root ./research-hub-demo
```

在瀏覽器選取標題結尾為 **reading and review outline** 的專案。到「證據」頁找出那項連結了兩筆來源、仍待驗證的主張。試用時不必串接外部服務。在終端機按 `Ctrl+C` 即可停止。

</details>

<details>
<summary>選用功能與安裝方式</summary>

安裝方式擇一即可。以下指令會在**所有偵測到的平台**安裝 18 個技能。若偵測不到平台，或只想安裝在 Codex，請把 `auto` 改成 `codex`（`--platform codex` 或 `-Platform codex`）。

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

| 選項 | 指令 | 參考文件 |
|---|---|---|
| **Claude Code 外掛市集** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [安裝指南](docs/install.zh-TW.md) |
| **選用整合** | [啟用 Python 3.10+ 虛擬環境](docs/setup-guide.zh-TW.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup`（串接 **Zotero** · **Obsidian** · **NotebookLM**） | [環境教學](docs/setup-guide.zh-TW.md) |

</details>

## 研究流程架構

將 `.research/` 和 `.paper/` 保存在專案裡。每項主張是否有原文支持，仍由你判讀。

試試[三個檔案的範例](docs/examples.zh-TW.md#hub-file-check)。Hub 預覽版可在新專案中選「證據 → 匯入研究檔案」。若安裝的版本沒有此選項，請改用範例中的指令。兩種方式都只核對檔案與連結。

[![AI Research Skills — 8 階段研究路線圖與 Skills・MCP・工具全景圖](docs/img/pipeline-overview.zh-TW.png)](docs/pipeline.zh-TW.md)

## 依任務選技能

| 研究任務 | Skills | 產出與核心角色 |
|---|---|---|
| **檢索與分流文獻** | `research-hub` · `paper-summarize` · `literature-triage-matrix` | 多軌搜尋（[Stage 1 原生文獻路線](docs/pipeline.zh-TW.md#1-找文獻)）、7/5 段式精讀筆記與[比較矩陣](docs/example-literature-review-deliverable.zh-TW.md) |
| **查核 AI 簡報** | `notebooklm-brief-verifier` | 比對 NotebookLM 簡報與原始文獻包，抓出漏讀來源與無根據推論 |
| **書目庫健檢與維護** | `zotero-library-curator` · `zotero-skills` | 先出唯讀重複 DOI／標籤健檢計畫，確認後再執行批次寫入與掛載 PDF（寫入前先備份 `zotero.sqlite` + `storage/`） |
| **評估題目與研究缺口** | `gap-to-topic` | 三關卡檢驗（缺口開否、實質貢獻、資源可行性）→ [選題評估書 (.docx)](docs/example-topic-dossier.zh-TW.docx) |
| **實驗與方法設計對話** | `research-design-helper` | 寫程式前釐清 RQ → 機制 → 驗證基準 → 風險清單 → [研究設計書 (.md)](docs/example-design-brief.md) |
| **資料、統計與圖表驗證** | `research-analysis-verifier` | 寫稿前執行 Stage 4–6 決定性閘門檢查資料洩漏、統計上下界、實驗紀錄與圖表數值一致性 |
| **鎖定論文主張與圖表** | `paper-memory-builder` | 用 [`claims.yml`](docs/example-paper-memory-claims.yml) 與 [`figures.yml`](docs/example-paper-memory-figures.yml) 記錄依據。範例的 C1 只根據篇名，仍是草稿，C2–C5 則缺少證據。 |
| **撰寫、去 AI 味與回覆審稿** | `academic-writing-skills` · `paper-review` | 擴展大綱、術語一致性、去 AI 腔修訂、審稿回覆信與多領域模擬審稿備忘錄 |
| **跨視窗保存與接手脈絡** | `research-context-compressor` · `research-project-orienter` | 寫入 `.research/` 專案記憶清單，新視窗免重掃專案即可快速接手 |
| **流程控管與跨模型分工** | `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | 唯讀步驟自動推進、關鍵閘門暫停確認，並將明確程式碼／機械編輯委派 Codex 或 Antigravity CLI |
| **簡報、系統圖解與論文圖表** *(延伸)* | [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 將論文轉為投影片講稿、4 步混合式系統架構圖（`SVG`/`PDF`/`.drawio`）與分領域定量數據圖表 |

## 文件與治理規範

| 主題 | 說明與連結 |
|---|---|
| **流程與範例產出** | 8 階段交接規格、實戰範例與檢核表 — [流程說明](docs/pipeline.zh-TW.md) · [範例展示](docs/examples.zh-TW.md) · [工作流檢核表](docs/researcher-workflow-checklist.zh-TW.md) |
| **技能目錄與安裝** | 完整技能索引、工具分工表、部署參數與 Zotero／Obsidian／NotebookLM 設定 — [Skills 詳細目錄](docs/skill-directory.zh-TW.md) · [做研究用哪個？](docs/skill-directory.zh-TW.md#做研究到底用哪個) · [安裝指南](docs/install.zh-TW.md) · [環境教學](docs/setup-guide.zh-TW.md) |
| **架構與人工把關** | Zotero 寫入、鎖定主張與投稿皆須研究者拍板 — [建構者指南](docs/for-agent-harness-builders.zh-TW.md) · [Runtime Contract](docs/runtime-contract.zh-TW.md) · [更新日誌](CHANGELOG.md) · [MIT License](LICENSE) |
| **驗證範圍與邊界** | 本目錄共收錄 18 個 skills（橫跨 5 個外掛包）；靜態結構檢查不代表 live host 行為已驗證，每月 report-only health／drift 檢查不會更新人工驗證日期，未解決的發現仍需人工審查 — [驗證報告](docs/verification.zh-TW.md) |
