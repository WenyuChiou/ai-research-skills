<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[![AI Research Skills — 8 階段研究流程圖](docs/img/readme-hero.zh-TW.png)](docs/pipeline.zh-TW.md)

</div>

# AI Research Skills

**收錄 18 個開放 `SKILL.md` 模組，供研究生、博士後與研究支援人員使用。**

圖解對應 8 階段研究流程；獨立本機工作臺見 [Research Hub 實際畫面（預覽版）](https://github.com/WenyuChiou/research-hub/blob/df47cbf03df758ed07a28458164d17dfafbc418b/README.zh-TW.md#workspace-preview)。

**程式與命令列助手**

<img src="docs/img/chips/chip-claude-code.svg" alt="Claude Code" height="28"> <img src="docs/img/chips/chip-codex.svg" alt="Codex" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28"> <img src="docs/img/chips/chip-antigravity.svg" alt="Antigravity" height="28"> <img src="docs/img/chips/chip-cursor.svg" alt="Cursor" height="28"> <img src="docs/img/chips/chip-openclaw.svg" alt="OpenClaw" height="28">

**個人助手**

<img src="docs/img/chips/chip-claude-duet.svg" alt="Claude Duet" height="28"> <img src="docs/img/chips/chip-muse.svg" alt="Muse" height="28"> <img src="docs/img/chips/chip-grok-bot.svg" alt="Grok Bot" height="28"> <img src="docs/img/chips/chip-dots.svg" alt="dots" height="28">

**網頁對話助手**

<img src="docs/img/chips/chip-claude.svg" alt="Claude" height="28"> <img src="docs/img/chips/chip-chatgpt.svg" alt="ChatGPT" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28">

**文獻與筆記**

<img src="docs/img/chips/chip-zotero.svg" alt="Zotero" height="28"> <img src="docs/img/chips/chip-obsidian.svg" alt="Obsidian" height="28"> <img src="docs/img/chips/chip-notebooklm.svg" alt="NotebookLM" height="28">

**工作站、寫作與審查**

<img src="docs/img/chips/chip-research-hub.svg" alt="Research Hub" height="28"> <img src="docs/img/chips/chip-academic-writing.svg" alt="Academic Writing" height="28"> <img src="docs/img/chips/chip-paper-review.svg" alt="Paper Review" height="28"> · <sub>[選配連接器](docs/optional-connectors.md)</sub>

## 快速開始

把兩篇公開摘要標為 A、B 貼給 AI 助理即可試用，免安裝任何工具：

> 只根據這兩篇摘要，用最多 3 點說明證據支持什麼、哪裡有分歧或仍不確定，以及下一步最該讀哪個章節。每項發現都標出來源 A 或 B，需要查全文的地方請註明。

[查看六篇虛構論文的文獻初篩範本](docs/example-literature-review-deliverable.zh-TW.md)

<details>
<summary>用兩個離線範例試用 Research Hub</summary>

先[啟用 Python 3.10+ 虛擬環境](docs/setup-guide.zh-TW.md#hub-venv)，執行 `python -m pip install -U research-hub-pipeline`，確認 `research-hub open --help` 列出 `--demo` 與 `--root`，再指定新資料夾：

```bash
research-hub open --demo --root ./research-hub-demo
```

開啟結尾為 **reading and review outline** 的專案，在「證據」頁檢視未驗證主張。終端機按 `Ctrl+C` 停止。

</details>

<details>
<summary>選用功能與安裝方式</summary>

| 選項 | 指令 | 參考文件 |
|---|---|---|
| **Claude Code 外掛市集** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [安裝指南](docs/install.zh-TW.md) |
| **選用整合** | [Python 3.10+ 虛擬環境](docs/setup-guide.zh-TW.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup`（串接 **Zotero** · **Obsidian** · **NotebookLM**） | [環境教學](docs/setup-guide.zh-TW.md) |

或一次部署全部 18 個技能至偵測到的平台（只需 Codex 時，將 `auto` 改為 `codex`，即 `--platform codex` 或 `-Platform codex`）：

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

## 研究流程架構

將 `.research/` 和 `.paper/` 保存在專案裡；每項主張是否有原文支持，仍由你判讀。

試試[三個檔案的範例](docs/examples.zh-TW.md#hub-file-check)（Hub 預覽版選「證據 → 匯入研究檔案」，或執行範例中的 CLI 檢查）。

<details>
<summary>展開 8 階段路線圖（Skills・MCP・工具全景圖）</summary>

[![AI Research Skills — 8 階段研究路線圖與 Skills・MCP・工具全景圖](docs/img/pipeline-overview.zh-TW.png)](docs/pipeline.zh-TW.md)

</details>

## 依任務選技能

| 階段與任務 | Skills | 產出與核心角色 |
|---|---|---|
| **檢索與分流文獻** | `research-hub` · `paper-summarize` · `literature-triage-matrix` · `notebooklm-brief-verifier` | 多軌搜尋（[Stage 1 原生文獻路線](docs/pipeline.zh-TW.md#1-找文獻)）、7/5 段式精讀、[比較矩陣](docs/example-literature-review-deliverable.zh-TW.md)與 NotebookLM 簡報查核 |
| **書目庫健檢與維護** | `zotero-library-curator` · `zotero-skills` | 唯讀重複 DOI／標籤健檢計畫，確認後執行 CRUD 與掛載 PDF（寫入前先備份 `zotero.sqlite` + `storage/`） |
| **評估題目與研究缺口、實驗與方法設計對話** | `gap-to-topic` · `research-design-helper` | 三關卡檢驗（[選題評估書 (.docx)](docs/example-topic-dossier.zh-TW.docx)）與寫程式前蘇格拉底式設計對話（[研究設計書 (.md)](docs/example-design-brief.md)） |
| **驗證與鎖定證據** | `research-analysis-verifier` · `paper-memory-builder` | Stage 4–6 資料洩漏／統計／圖表閘門與 [`claims.yml`](docs/example-paper-memory-claims.yml)／[`figures.yml`](docs/example-paper-memory-figures.yml) 帳本 |
| **撰寫、去 AI 味與回覆審稿** | `academic-writing-skills` · `paper-review` · [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 擴展大綱、去 AI 腔、唯讀審查備忘錄，搭配簡報講稿與發表級圖表伴隨技能 |
| **跨視窗保存與流程控管** | `research-context-compressor` · `research-project-orienter` · `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | `.research/` 記憶清單、8 階段人工閘門與 Codex / Antigravity CLI 邊界委派 |

## 文件與治理規範

| 主題 | 連結 |
|---|---|
| **流程與範例產出** | [流程說明](docs/pipeline.zh-TW.md) · [範例展示](docs/examples.zh-TW.md) · [工作流檢核表](docs/researcher-workflow-checklist.zh-TW.md) |
| **技能目錄與安裝** | [Skills 詳細目錄](docs/skill-directory.zh-TW.md) · [做研究用哪個？](docs/skill-directory.zh-TW.md#做研究到底用哪個) · [安裝指南](docs/install.zh-TW.md) · [環境教學](docs/setup-guide.zh-TW.md) |
| **架構與人工把關** | [建構者指南](docs/for-agent-harness-builders.zh-TW.md) · [Runtime Contract](docs/runtime-contract.zh-TW.md) · [更新日誌](CHANGELOG.md) · [MIT License](LICENSE) |
| **驗證範圍與邊界** | 本目錄共收錄 18 個 skills（橫跨 5 個外掛包）— [驗證報告](docs/verification.zh-TW.md) |
