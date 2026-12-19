# 安裝指引 — 從零到可以用

語言：[English](setup-guide.md) | [繁中](setup-guide.zh-TW.md)

安裝前先選路線。這份文件涵蓋原生 Stage 1 研究，以及可選的
Claude Code/plugin 或 Research Hub CLI 安裝。
已經選用 Claude Code 安裝路線的使用者，可直接看
[install.zh-TW.md](install.zh-TW.md)（含外掛與工作台安裝方式）。

## 安裝前先選路線

- **原生 AI Skills 研究：** 依照 [Stage 1 — 發現文獻](pipeline.zh-TW.md#1-找文獻)，
  使用 host 實際可用且已授權的搜尋／閱讀工具。
  Research Hub 本身是可選的；這條原生路線不要求安裝 Claude Code、Python 或 Git。
  完成文獻發現交接後，可以不使用 Zotero 或任何儲存目的地，直接停在此處。
  原生路線使用者跳過下方 Phase A–F；缺少選用整合不會阻擋這條路線。
- **可選的安裝路線：** 下方 Phase A–F 適用於 Claude Code plugins，
  以及你選擇的 Hub CLI／整合。Phase C 是 Zotero；Phase D 加入 Hub CLI，
  不以 Phase C 為前提。只在需要相關動作時安裝所選元件。

**可選安裝路線的時間預算：**

- Phase A + B 單獨跑（~20 分鐘）→ 裝好 18 支裡的 13 支；research-workspace plugin 裡的 prompt-only 與 workspace-file skills 立刻能用，不需要 Zotero。
- Phase A + B + C（~40 分鐘）→ 16 支 wired with Zotero 連接（B-extra 加 academic-writing-skills，Phase C 加 zotero-skills）。
- Phase A + B + C + D（~60 分鐘）→ research-workspace skills 接上 research-hub Python pipeline；codex / antigravity delegate 等 Phase E3。

任何一個 phase 收手都可以、用裝好的就行。

**約定**：每個步驟結尾有 `# verify` 區塊，跑那行命令確認沒爆才往下走。
跑失敗的話看 [Phase F — 故障排除](#phase-f--故障排除)。

---

## 試用 Research Hub 離線工作台

只想看工作台，可以跳過技能安裝與帳號設定。先用 Python 3.10 以上版本執行
`pip install -U research-hub-pipeline`。下載套件需要網路。
執行 `research-hub open --help`，若未列出 `--demo` 與 `--root`，
請確認終端機使用的是剛更新的 Python 環境。第一次請在可寫入的目錄下，
選一個全新的資料夾存放範例。

```bash
research-hub open --demo --root ./research-hub-demo
```

在瀏覽器選取標題結尾為 **reading and review outline** 的專案，
到「證據」頁查看連結了兩筆來源的主張。
範例只有書目資料，仍需要閱讀原文才能判斷證據是否支持主張。
在終端機按 `Ctrl+C` 停止服務。下次在相同目錄執行 `research-hub open --root ./research-hub-demo` 即可重開。

到這裡就能結束試用。需要設定技能或串接 Zotero、Obsidian 或 NotebookLM 時，才執行 `research-hub setup`。

---

## Phase A — Foundation（裝 runtime）

只有選用 Claude Code/plugin 與 Hub CLI 路線時，才需要下列
**Claude Code**、**Python 3.10+**、**Git** 工具；它們不是原生 Stage 1 研究的必要前提。
如果你 terminal 裡打 `python` 跟 `git` 已經有反應，A2 / A3 可以跳過。

### A1. 安裝 Claude Code

1. 瀏覽器打開 https://claude.ai/code
2. 下載對應作業系統的安裝檔（Windows `.msi` / macOS `.dmg` / Linux 看頁面）。
3. 預設選項裝起來。
4. **開新的** terminal 視窗（舊的看不到新 PATH）。

```bash
# verify
claude --version
# 預期：claude-code/<version>（任何版本字串都可以）
```

如果 `claude: command not found`，看 [F1](#f1-claude-command-not-found)。

### A2. 安裝 Python 3.10 以上

1. 瀏覽器打開 https://www.python.org/downloads/
2. 下載最新 Python 3.x。
3. **Windows 限定**：安裝第一個畫面要勾 **"Add python.exe to PATH"** 再按 Install。
   這個 checkbox 是 #1 安裝失敗原因。
4. macOS / Linux：預設即可。

```bash
# verify
python --version
# 預期：Python 3.10.x 或更新（3.10、3.11、3.12 都行）

pip --version
# 預期：pip 23.x 或更新
```

macOS / Linux 上指令可能是 `python3` 跟 `pip3`，兩種都行，下面其餘步驟相應替換。

### A3. 安裝 Git

1. 瀏覽器打開 https://git-scm.com/downloads
2. 預設選項裝起來。
3. Windows 上的安裝檔叫 **Git for Windows**，會順便裝 git-bash（Claude Code 在 Windows 內部會用）。

```bash
# verify
git --version
# 預期：git version 2.40.x 或更新
```

### Phase A checkpoint

3 個指令都印得出版本 → 可以進 Phase B。

---

## Phase B — 第一批 plugin（裝完馬上能用）

裝起來會給你 6 支純 reasoning skill，不需要 Zotero、不需要 Python pipeline、不需要 API key。
手動丟一份 paper list 給 Claude 做 triage、寫 outline、驗證 NotebookLM brief 都已經能做。

### B1. 加 marketplace

開 terminal（**不要**在 Claude 對話裡用 `/plugin` UI — 那會 fallback 到 SSH 容易爆）：

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
```

```bash
# verify
claude plugin marketplace list
# 預期：列表裡看得到 "ai-research-skills"
```

### B2. 安裝 research-workspace plugin

```bash
claude plugin install research-workspace@ai-research-skills
```

```bash
# verify
claude plugin list
# 預期：research-workspace@ai-research-skills 出現、標 ✔ enabled。
# （marketplace plugin 不會展到 ~/.claude/skills/;它們住在
#  ~/.claude/plugins/cache/ai-research-skills/research-workspace/
#  <version>/skills/<name>/ 底下。這個 plugin 帶 13 個 skill:
#  literature-triage-matrix、research-hub、research-design-helper、
#  paper-memory-builder、paper-summarize、notebooklm-brief-verifier、
#  research-context-compressor、research-project-orienter、
#  research-hub-multi-ai、zotero-library-curator、gap-to-topic、
#  research-workflow-orchestrator、research-analysis-verifier。)
```

### B3. Smoke test：3 篇 paper 出表

打開 Claude Code 在任何資料夾、貼這段：

```
幫我把下面 3 篇 paper 做一個 literature triage matrix:
- "Memory enables ToM-like behaviour in LLM poker agents", arXiv:2604.04157
- "Multi-agent LLM social learning", arXiv:2604.02677
- "Triadic Loop alignment framework", arXiv:2604.18850
```

```bash
# verify（在 Git Bash on Windows、或 macOS / Linux 的 zsh / bash 跑）
ls .research/
# 預期：有一個 literature_matrix.md
cat .research/literature_matrix.md | head
# 預期：9 欄 markdown 表格（Citation / Question / Method / 等等）

# Windows PowerShell 改用：
#   Get-Content .research/literature_matrix.md -TotalCount 10
```

Claude 回「我沒有這個 skill」或沒生表 → 看 [F2](#f2-claude-沒-trigger-skill)。

### Phase B checkpoint

18 支裡的 13 支裝好（research-workspace plugin），有 working literature matrix，
不需要 Zotero 或其他外部整合。
原生 Stage 1 發現文獻不需要 Phase C / D / E；依照
[原生文獻發現路線](pipeline.zh-TW.md#1-找文獻)，交接符合需求就可停下。
選定的 runtime-backed 動作只需要對應設定：Phase C 用於 Zotero CRUD／apply，
Phase D 用於 Hub CLI 動作，Phase E 用於所選 add-on。
要寫／修稿才接 Phase B-extra；只有需要 Zotero library 動作才接 Phase C；
否則停在這裡，或直接選擇 Phase D。

### B-extra. academic-writing-skills（選擇性，~1 分鐘）

要寫 / 修 manuscript 的話加這支：

```bash
claude plugin install academic-writing-skills@ai-research-skills
```

```bash
# verify
claude plugin list
# 預期:academic-writing-skills@ai-research-skills 出現、標 ✔ enabled。
# (marketplace plugin 不展到 ~/.claude/skills/ —— 看 README 它們實際住哪。)
```

裝完後進到 15/18 — banned-word audit、claim-evidence check、journal format、reviewer response，並包含 `paper-review`。
只要做 lit triage / lit review 就跳過。

---

## Phase C — Zotero 連接（選擇性）

加完之後 Zotero CRUD 跟 audit cleanup 都會 work。沒做 Phase C 的話，
`zotero-library-curator` 只能做 preview（可以**提議**清理但不能**執行**）。

### C1. 安裝 Zotero 桌面版

1. 瀏覽器打開 https://www.zotero.org/download/
2. 下載 **Zotero**（不是 Zotero Connector — 那是瀏覽器擴充、不一樣的東西）。預設選項裝起來。
3. 啟動 Zotero、登入（免費帳號也可）。Sync 會在背景跑、不用等。

### C2. 開 Local API

Zotero 桌面版裡：

1. **Edit → Settings**（Windows / Linux）或 **Zotero → Settings**（macOS）。
2. 左側 sidebar 點 **Advanced**。
3. 勾 **"Allow other applications on this computer to communicate with Zotero"**。
4. 關掉 Settings 視窗（**不用**重啟 Zotero）。

```bash
# verify（Zotero 必須開著）
curl http://localhost:23119/api/users/0
# 預期：一個 JSON、有 "userID" 欄位

# Windows PowerShell 上 `curl` 是 Invoke-WebRequest 的 alias、會包一層回應。
# 想要原始 JSON 改用 `curl.exe`（Git for Windows 帶的真 curl）：
#   curl.exe http://localhost:23119/api/users/0
```

`Connection refused` → 看 [F3](#f3-zotero-local-api-port-23119-連不到)。

**替代方案：Web API key。** 跑不了 Zotero 桌面版（無頭 server、共用實驗室機器）的話，
可以改用 Zotero web API — 看 [zotero-skills README](https://github.com/WenyuChiou/zotero-skills#readme) 的 API key 路徑。
這份文件其餘部分假設用 local API。

### C3. 安裝 zotero-skills plugin

```bash
claude plugin install zotero-skills@ai-research-skills
```

```bash
# verify
claude plugin list
# 預期:zotero-skills@ai-research-skills 出現、標 ✔ enabled。
```

### C4. 測 Zotero 連接

Claude Code 裡問：

```
列出我 Zotero library 最近的 5 個 item。
```

Claude 應該呼叫 Zotero local API、回真的 title。
如果回「我不能存取 Zotero」或空結果 → 看 [F4](#f4-zotero-skill-找不到-item)。

### Phase C checkpoint

18 支裡 16 支 wired up（research-workspace 13 支 + Phase B-extra 的 2 支 academic-writing-skills + zotero-skills），
zotero-library-curator 從 preview-only 升級成 apply-capable。剩下 2 支（`codex-delegate`、`antigravity-delegate`）
等 Phase E3 裝完對應的 CLI binary 後加進來。Phase D 為所選 pipeline 動作加入可選的 Hub CLI 路線。
原生文獻發現與 paper search 不需要 Zotero 或 Hub CLI；不用完成 Phase C 也可選擇 Phase D。

---

## Phase D — research-hub Python CLI（完整 pipeline）

這是可選的 Hub CLI 路線；只走原生路線的使用者跳過本階段。
加完之後有 Hub-backed paper discovery（arxiv / semantic scholar / pubmed 搜尋）、
Obsidian / NotebookLM 整合、cluster 管理、curator skill 會 defer 給它的 backfill / dedup operation。

### D1. 安裝 package

```bash
pip install research-hub-pipeline
```

出現 `Permission denied` 或想 isolation → 看 [F5](#f5-pip-install-permission-或-isolation)。

```bash
# verify
research-hub --version
# 預期:0.45.0 或更新(docs/verification.md 涵蓋的版本起點)。
# PyPI 上最新版可能更新;0.45 以前不支援。
```

### D2. 互動式 setup

```bash
research-hub setup --persona researcher
```

Wizard 問 3-4 個問題：

- **Zotero default collection name**：挑一個（例如 `to-read`）。只用 root library 就跳過。
- **NotebookLM login**：先回 `n`（之後 Phase E2 再加）。
- **Install sample data**：建議 `y`、給你東西 smoke test。

`setup` 指令是 **idempotent** — 隨時重跑換 persona / refresh。

Persona 速查表：

| Persona | 何時挑這個 |
|---|---|
| `researcher` | Zotero + Obsidian + NotebookLM workflow（最常見） |
| `analyst` | 只用 Obsidian + NotebookLM、不用 Zotero |
| `humanities` | Zotero + 質性 / archival research、不寫 code repo |
| `internal` | 純讀 catalog、不裝 |

### D3. 驗證安裝健康

```bash
research-hub doctor
```

預期 output：checklist、Python 版本、Zotero local API 連接（Phase C 有做的話）、skill 目錄存在都打勾。
你沒做的 optional integration 顯示黃色 warning 沒關係。

### D4. Runtime smoke test

只走原生路線的使用者跳過此步驟。選擇 Hub CLI 路線時，執行 `auto` 前，
先完成[首次 live-run preflight](live-run-preflight.zh-TW.md)。
沿用仍有效的已授權選擇，只補問真正缺少的模型、驗證模式、預算與資料範圍選項。

`--no-nlm` 只停用 NotebookLM；不會停用其他網路請求、模型呼叫或本機／外部寫入。
這是 live integration smoke test，不是唯讀或離線測試。
只有所選動作已在既有授權內，才執行：

```bash
research-hub describe --json
research-hub doctor
research-hub auto "agent-based flood modeling" --max-papers 3 --no-nlm
```

記錄實際的 capability／health 結果，以及模型、匯入或寫入的結果。
缺少設定時保留 blocker；命令範例或離線 fixture 通過，不代表 live workflow 已執行。
NotebookLM 只在另外選擇且授權後加入。

### Phase D checkpoint

完成 Phase B-extra 與 Phase C 時，共 16/18 支 skill wired up。
不使用 Zotero 時，只執行選定的 Hub 動作；未選用的整合不是原生研究的必要前提。
Phase E3 再加兩個選用 delegation skills。

---

## Phase E — 選擇性 add-on

每個都獨立 — 自己會用到的再裝。

### E1. Obsidian（paper notes + cluster dashboard）

1. https://obsidian.md 下載安裝。
2. 開一個 vault（任何你要拿來放研究 note 的資料夾）。
3. 告訴 research-hub 你的 vault 路徑：

```bash
research-hub config set obsidian.vault_path /path/to/your/vault
```

```bash
# verify
research-hub config get obsidian.vault_path
# 預期：印出你剛設的路徑
```

### E2. NotebookLM browser automation

1. 裝 playwright extras：
   ```bash
   pip install "research-hub-pipeline[playwright]"
   ```
2. 跑一次 browser login：
   ```bash
   research-hub notebooklm login --auto-detect
   ```
   瀏覽器會打開、用有 NotebookLM access 的 Google 帳號登入。
   登入完畢跳轉之後關掉瀏覽器。

```bash
# verify
research-hub notebooklm status
# 預期：印出 "logged in" + 你的 Google 帳號
```

### E3. Codex CLI / Antigravity CLI（多 AI delegation）

**前置**: Node.js 18+ — 兩個 CLI 都靠 `npm` 裝。`node --version` 驗證;
缺的話從 [nodejs.org](https://nodejs.org) 裝。(如果 npm 裝完不在 PATH,重開 shell。)

從 upstream 官方來源裝 CLI binary:

- [Codex CLI (OpenAI 官方)](https://github.com/openai/codex) →
  `npm install -g @openai/codex`
- Antigravity CLI (`agy`) → 依
  [antigravity-delegate](https://github.com/WenyuChiou/antigravity-delegate)
  source repo 的最新說明安裝。

把工作 delegate 給這些 CLI 的 skill wrapper 住在
[`WenyuChiou/codex-delegate`](https://github.com/WenyuChiou/codex-delegate)
跟
[`WenyuChiou/antigravity-delegate`](https://github.com/WenyuChiou/antigravity-delegate)
—— 跟 CLI binary 本身是兩件事。

然後裝 delegate plugin：

```bash
claude plugin install codex-delegate@ai-research-skills
claude plugin install antigravity-delegate@ai-research-skills
```

```bash
# verify
codex --version
agy --version
# 預期：兩個都印出版本字串
```

---

## Phase F — 故障排除

### F1. `claude: command not found`

Windows 上最常見：你在**安裝 Claude Code 之前就開好的** terminal 跑 `claude --version`。
Installer 更新 PATH、但只有新 terminal 看得到。

- **Windows**：關掉所有 PowerShell / Command Prompt 視窗、開新的。
- **macOS / Linux**：`source ~/.zshrc`（或 `~/.bashrc`）、或開新 terminal 視窗。

新 terminal 還是找不到：

- 確認安裝位置：
  - macOS / Linux：`ls "$HOME/.claude/bin/"`
  - Windows PowerShell：`Get-ChildItem "$env:USERPROFILE\.claude\bin"`
  - Windows cmd.exe：`dir "%USERPROFILE%\.claude\bin"`
- 重跑 installer、讓它更新 PATH。

### F2. Claude 沒 trigger skill

你用的 trigger phrase 沒有 match 任何 skill 的 `description` 欄位。
每個 skill 的 trigger phrase 都在 `SKILL.md` 的 frontmatter `description:` 裡。

修法：

- 用 skill description 裡**完全一樣**的 trigger phrase，例如「**make a literature matrix** for these papers」。
- 或直接點名 skill：「用 `literature-triage-matrix` skill 把這幾篇 paper 整理一下。」

Trigger phrase 看 `~/.claude/skills/<skill-name>/SKILL.md`（找 "Trigger phrases" 段落）。

### F3. Zotero local API port 23119 連不到

```bash
# 診斷
curl -v http://localhost:23119/api/users/0
```

- **`Connection refused`**：Zotero 桌面版沒開，或 Phase C2 的 "Allow other applications..." checkbox 沒勾。
- **別的 process 在用這個 port**：rare、Zotero 通常是唯一用 23119 的。停掉那個 process。
- **防火牆**：Windows Defender 或公司防火牆可能擋 localhost-to-localhost。
  加一條 inbound rule 開 port 23119（TCP）、scope 限 `127.0.0.1`。

### F4. Zotero skill 找不到 item

- 確認 Zotero 開著、F3 的 `curl` 有回 JSON。
- 確認 library 不是空的 — Zotero 桌面版裡至少加一筆 item。
- 用 Zotero Web API 替代 local API → 確認 API key 有設好，看 [zotero-skills README](https://github.com/WenyuChiou/zotero-skills#readme)。

### F5. `pip install` permission 或 isolation

`pip install research-hub-pipeline` 出現 **`Permission denied`** 或 **`error: externally-managed-environment`**：

**最好**（isolation、不需要 system pip）：

```bash
pip install --user pipx
python -m pipx ensurepath   # 把 pipx 的 bin 加到 PATH；裝完開新 terminal
python -m pipx install research-hub-pipeline
```

`python -m pipx`（不是直接 `pipx`）規避剛 `pip install --user` 完
user-scripts 資料夾還沒進 PATH 的情況。

**替代**（venv）：

```bash
python -m venv ~/.venvs/research-hub
source ~/.venvs/research-hub/bin/activate   # macOS / Linux
# 或 Windows：
~/.venvs/research-hub/Scripts/Activate.ps1
pip install research-hub-pipeline
```

裝完 `research-hub --version` 應該 work。用 venv 的話、每個要用 research-hub 的新 terminal 都要先 activate
（或把 venv 的 `bin/` 永久加到 PATH）。

### F6. `research-hub doctor` 顯示紅色錯誤

紅色標記上面那行就是失敗的 check：

- `Zotero local API: unreachable` → 看 F3。
- `Python version: too old` → 照 A2 重裝 Python 3.10+。
- `Skills directory not found` → 重跑 `claude plugin install research-workspace@ai-research-skills`（B2）。

### F7. 非 Claude Code host 上的 skill 安裝

要在 Codex CLI / Gemini CLI / Cursor / Hermes 等 agentskills.io 相容 host 上用這些 skill，
看 [Runtime Contract → Host 相容性](runtime-contract.zh-TW.md#host-相容性)
跟 [Hermes 相容性審計](../.research/hermes-compatibility-audit.md) 了解什麼經過驗證、什麼是 host-specific。

---

## 下一步

- Skill-by-skill 安裝參考：[install.zh-TW.md](install.zh-TW.md)
- Workflow-by-workflow 指南：[researcher-workflow-checklist.zh-TW.md](researcher-workflow-checklist.zh-TW.md)
- 18 支 skill 完整 catalog：[skill-directory.zh-TW.md](skill-directory.zh-TW.md)
