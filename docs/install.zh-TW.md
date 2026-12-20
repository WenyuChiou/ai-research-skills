# 安裝指引

第一次 live model-backed 測試前，先做
[執行前確認](live-run-preflight.zh-TW.md)：顯示實際 provider/model、auth mode、
budget 與 data destination，沿用有效 explicit choices；重要選擇缺資料就先詢問，
不要先呼叫 model。這是 supervisor 契約，不是已安裝的 runtime enforcement hook。

這個 repo 是一份可攜的 `SKILL.md` catalog。Claude Code marketplace 是
最快的 packaged install path；Codex CLI、Cursor、Gemini CLI、Hermes、
OpenClaw、Windsurf 或通用 API client 也可以載入同一批 `SKILL.md`。
英文版：[install.md](install.md)。

使用技能需要能讀 Markdown 的 AI 助理。Claude Code
使用者可以透過 marketplace 安裝並保留自動觸發；其他 host 則需要明確
指定要載入哪一份 `SKILL.md`。

> **第一次來？** Claude Code / Python / Zotero 都還沒 work 的話，
> 先看 [**setup-guide.zh-TW.md**](setup-guide.zh-TW.md) —— 從 runtime
> 到 plugin 到 Zotero local API 整個 end-to-end 帶你跑，每步有驗證
> 指令。這頁假設你 prereq 都 work，專注在「哪個 plugin 對應哪個 workflow」。

完整 skill 列表跟連結：[skill-directory.zh-TW.md](skill-directory.zh-TW.md)。
可攜 `SKILL.md` 指令與可執行 runtime 需求的分界，請看
[runtime-contract.zh-TW.md](runtime-contract.zh-TW.md)。

原生文獻搜尋與閱讀可使用 host 實際提供且已授權的工具，不需安裝或設定
Research Hub；請記錄存取情況與實際閱讀證據。若選擇 Hub pipeline，才需
確認所選操作的 Hub runtime 與相關整合。詳見[原生文獻路線](pipeline.zh-TW.md#1-找文獻)，
包括可選閱讀頁工具的前提與文字 fallback。

## 試用 Research Hub 離線工作台

只想看工作台，可以跳過技能安裝與帳號設定。先[啟用 Python 3.10 以上的虛擬環境](setup-guide.zh-TW.md#hub-venv)，
再執行 `python -m pip install -U research-hub-pipeline`。下載套件需要網路。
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

## 先選安裝路徑

| 使用情境 | 建議路徑 | 驗證方式 |
|---|---|---|
| Claude Code | `claude plugin marketplace add` + `claude plugin install` | `claude plugin list` |
| Claude Code 加 literature pipeline 自動化 | Marketplace install 加 [虛擬環境](setup-guide.zh-TW.md#hub-venv) → `python -m pip install research-hub-pipeline` 與 `research-hub setup` | `claude plugin list` 加 `research-hub doctor` |
| Codex CLI / Cursor / Windsurf | Clone canonical skill repo，將 `SKILL.md` 放入 host 的 skills / rules 目錄，或 inline 到 prompt | Host 自己的 discovery 檢查，或明確 prompt smoke test |
| Gemini CLI / 通用 API client | 把 `SKILL.md` inline 成 prompt 或 system context | Prompt smoke test |
| Hermes | `hermes skills install <raw-SKILL.md-url>` | `hermes skills list`；本 repo 目前只有 `literature-triage-matrix` 在 Hermes 0.13.0 驗證 |
| OpenClaw | 在 OpenClaw 支援時，使用 `~/.openclaw/skills/<skill>/SKILL.md` 這類 directory 形狀 | 手動檢查 host discovery；本 repo 尚未 release-grade verified |

## 路徑 A — Claude Code marketplace（推薦）

主 README 跟 [README.zh-TW.md](../README.zh-TW.md) 已經把通用分流講完。
Claude Code 最短路徑是：

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
claude plugin list
```

### Windows cmd.exe

如果把多行指令一次貼到 `cmd.exe`，有時只會執行第一行。請逐行執行，
或使用下面這個單行版：

```cmd
claude plugin marketplace add WenyuChiou/ai-research-skills && claude plugin marketplace update ai-research-skills && claude plugin install research-workspace@ai-research-skills --scope user && claude plugin list
```

`claude plugin list` 只驗證 Claude Code marketplace 狀態；它不能代表
Codex、Cursor、Hermes、OpenClaw 或通用 API client 已經載入 `SKILL.md`。

### 不改動狀態的全 plugin 安裝預覽

```bash
bash scripts/install-all.sh --dry-run --scope project
```

PowerShell：`pwsh scripts/install-all.ps1 -DryRun -Scope project`。
Plan 不需要 Claude binary、不寫檔，重跑輸出一致；不代表 actual host 安裝
idempotence 已驗證。實際安裝在第一個 CLI failure 停止；scope 可為 user/project/local。

### 跨平台一鍵部署（`deploy.sh` / `deploy.ps1`）

`auto` 會選取所有在 PATH 中有執行指令或已有設定目錄的平台。若偵測不到平台，腳本會在下載或安裝前停止。可以用 `--platform codex` 或 `-Platform codex` 指定單一平台。只有需要五個平台時才選 `all`。

唯讀檢查中的 `installed` 表示找到安裝紀錄或來源標記，尚未比對來源。使用 `--source-root` 或 `-SourceRoot` 指定本機來源後，`up-to-date` 表示本機來源提供的檔案相符，包括參考資料、腳本與 Zotero 輔助程式。`update-available` 也可能是因為缺少檔案或內容不同。檢查無法確認上游最新版或平台是否已載入技能。

若需同時在 **Claude Code**、**Codex**、**Gemini CLI**、**Antigravity** 與 **Cursor** 之間部署全數 18 顆技能，`deploy.sh`／`deploy.ps1` 會先檢查本機環境（`git`、`python`、已安裝 AI 平台、可選 `:23119` Zotero 埠），再連同 `zotero-skills` 輔助腳本與 `config.example.json` 一併安全複製就位：

```bash
# 先以 --check / --dry-run 預覽環境、保護狀態與目標路徑，不寫入任何檔案
bash scripts/deploy.sh --platform auto --scope user --check
bash scripts/deploy.sh --platform auto --scope user --dry-run

# 指定部署至目前專案目錄（project scope），或加上延伸套件／工作台檢查
bash scripts/deploy.sh --platform codex --scope project
bash scripts/deploy.sh --platform auto --with-companions --with-workstation
```

```powershell
# Windows PowerShell 對應指令
powershell -ExecutionPolicy Bypass -File .\scripts\deploy.ps1 -Platform auto -Check
powershell -ExecutionPolicy Bypass -File .\scripts\deploy.ps1 -Platform codex -Scope project -WithCompanions
```

- **支援參數：** `--platform auto|claude-code|codex|gemini|antigravity|cursor|all`、`--scope user|project|local`、`--source-root <dir>`（離線本地來源）、`--check`（唯讀狀態表）、`--with-companions`（含 `research-talk-coach` 與 `technical-visual-explainer`）、`--with-workstation`（安裝 `research-hub-pipeline` 並執行 `research-hub doctor`）、`--force`，以及 `--dry-run`。
- **安全保護與備份置換：** 除非明確指定 `--force`，否則遇到 `.git` clone、`.personal-override` 標記、額外 `references/` 檔案或被修改過的已追蹤檔案會自動略過保護。其餘目標會先在 `.staging-*` 暫存區驗證並寫入 `.ai-research-skills-receipt.json`，舊版資料夾先保存至 `<dest>/.backups/<timestamp>-<pid>/` 再安全置換。

## 路徑 B — research-hub Python CLI（要 literature pipeline 自動化時加）

安裝 CLI 前，請先[啟用 Python 3.10 以上的虛擬環境](setup-guide.zh-TW.md#hub-venv)。

```bash
python -m pip install research-hub-pipeline
research-hub setup --persona researcher
research-hub doctor
```

`setup` 是一個互動式指令，會問你要連哪些 service（Zotero default
collection、NotebookLM login 等），順便裝範例資料。是
**idempotent** ——隨時重跑，更新 skill 或換 persona。

Persona 速查表（互動式 setup 會問你；要事先指定也可以
`--persona <X>`）：

| Persona | Stack | 適用情況 |
|---|---|---|
| `researcher` | Zotero + Obsidian + NotebookLM | 想要全套 workflow |
| `analyst` | Obsidian + NotebookLM only（無 Zotero）| 不用 Zotero |
| `humanities` | Zotero + 質性預設 | 做 interpretive / archival 研究、不寫 code repo |
| `internal` | 純 catalog 閱讀、不裝 | 推薦給別人用、自己不安裝 |

**其他 AI host：** `setup` 會自動偵測 Claude Code；用 Cursor / Codex
/ Gemini / Antigravity 的話，若你安裝的 `research-hub-pipeline` 版本支援這些
platform adapter，安裝完之後再指定平台（`antigravity` 會把 skills 寫入
`~/.agents/skills`）：

```bash
research-hub install --platform cursor
research-hub install --platform codex
research-hub install --platform gemini
research-hub install --platform antigravity
```

**內建 MCP 自動設定（`install --mcp`）與工作區綁定 MCP：**
將 `research-hub` STDIO server 寫入支援的 host 設定檔，不覆寫既有其他
MCP server（遇到格式錯誤或 symlink 設定檔會 fail-closed，支援 `--dry-run`
與 `--mcp-target PATH`）：

```bash
research-hub install --mcp --platform claude-desktop --dry-run
research-hub install --mcp --platform claude-code   # ~/.claude.json
research-hub install --mcp --platform cursor        # ~/.cursor/mcp.json
research-hub install --mcp --platform antigravity   # ~/.gemini/antigravity/mcp_config.json
research-hub install --mcp --platform codex         # ~/.codex/config.toml
```

若要直接為單一工作區啟動 STDIO MCP session（驗證既有非 symlink 目錄並設定
`RESEARCH_HUB_WORKSPACE_ROOT`），可執行：

```bash
research-hub-mcp --root /path/to/workspace
```

OpenClaw 與 generic API client 目前請使用
[在 Claude Code 之外用這些 skills](#在-claude-code-之外用這些-skills)
的 raw `SKILL.md` 路徑；本 repo 尚未加入 release-grade OpenClaw 驗證。

在 Claude Code 預設路徑下，裝完之後 13 個 skill 出現在
`~/.claude/skills/` 底下：`research-hub`、`research-design-helper`、
`research-context-compressor`、`research-project-orienter`、
`research-hub-multi-ai`、`literature-triage-matrix`、
`paper-memory-builder`、`paper-summarize`、`notebooklm-brief-verifier`、
`zotero-library-curator`、`gap-to-topic`、`research-workflow-orchestrator`、
`research-analysis-verifier`。

*註*: 這條 Python-CLI 路徑(`research-hub setup`)**會**把 skill 展到
`~/.claude/skills/` 底下。Claude Code marketplace 路徑(`claude plugin
install …@ai-research-skills`)**不會** —— 那些 skill 住在
`~/.claude/plugins/cache/…` 底下。兩條路徑都能用,只是 SKILL.md 落點不同。
端到端紀錄看 [verification.md](verification.md) §2026-05-20。

NotebookLM 的瀏覽器自動化（如果 setup 時答 yes 就會幫你裝；跳過的話
個別在這裡裝）：

```bash
pip install "research-hub-pipeline[playwright]"
research-hub notebooklm login --auto-detect
```

**獨立的 live smoke（非安裝步驟）**

`research-hub doctor` 完成後即可停止。若要試跑一次真實檢索，
請先閱讀[執行前確認](live-run-preflight.zh-TW.md)，確認資料、費用與寫入授權。
`--no-nlm` 只停用 NotebookLM，不會停用其他網路呼叫、模型或寫入。

```bash
research-hub auto "agent-based modeling" --max-papers 3 --no-nlm
```

### 之前只跑了 `install` 沒跑 `setup`？

```bash
# 舊指令：research-hub install --platform claude-code
# 還能跑，但只寫 SKILL.md 檔案（不會做 persona、Zotero default、
# NotebookLM login）。任何時間重跑 setup 補完整 onboarding：
research-hub setup
```

### 從 research-hub-pipeline ≤ 0.45 升級

舊版本會裝一個叫 `knowledge-base/` 的 skill。canonical 名字從 v0.46
開始就是 `research-hub/`(同樣的 workflow)。新裝不會再寫
`knowledge-base/`,但之前裝的可能還留著舊目錄。

如果 `~/.claude/skills/knowledge-base/` 跟 `~/.claude/skills/research-hub/`
同時存在,舊 alias 可能讓 skill router 重複觸發。
`get_bundled_skill_path("knowledge-base")` 這個 alias 在 `v0.45–0.69`
會印 `DeprecationWarning`、`v0.70+` 已經拿掉 alias。安全移除舊目錄:

```bash
rm -rf ~/.claude/skills/knowledge-base
```

## 各 plugin 直接安裝指令（不想跑 helper script 的話）

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills        # 13/18
claude plugin install academic-writing-skills@ai-research-skills   # 15/18
claude plugin install zotero-skills@ai-research-skills             # 16/18
claude plugin install codex-delegate@ai-research-skills            # 17/18
claude plugin install antigravity-delegate@ai-research-skills      # 18/18
```

## 建議最小組合

大部分研究者：

```text
research-workspace
academic-writing-skills
```

如果有大量 Zotero library 要管，再加 `zotero-skills`。如果跟 Codex
或 Antigravity 配合處理有邊界的機械性工作，再加 delegation skill。

---

## 在 Claude Code 之外用這些 skills

`claude plugin install` 那條路徑只有 Claude Code 認得。可攜層是每個
skill 的 `SKILL.md`，加上它引用的 `references/`、`scripts/` 與 workflow
contracts。非 Claude host 通常沒有 Claude Code 的 auto-trigger，所以要在
prompt 裡明確說要用哪個 skill，或放進該 host 自己的 skills / rules 目錄。

### 1. 拿原始檔

```bash
git clone https://github.com/WenyuChiou/research-hub
git clone https://github.com/WenyuChiou/academic-writing-skills
git clone https://github.com/WenyuChiou/zotero-skills
git clone https://github.com/WenyuChiou/codex-delegate
git clone https://github.com/WenyuChiou/antigravity-delegate
```

手動安裝時，請複製整個 `skills/<skill-name>/` 資料夾，保留 `SKILL.md` 用到的參考資料與委派腳本。
若有引用同層的其他技能，也要一併複製並維持相對路徑。例如，`gap-to-topic` 需要同層的 `skills/research-hub/`，
才能讀取 `../research-hub/references/research-protocol.md` 與 `../research-hub/references/source-claim-audit.md`。

安裝 `zotero-skills` 時，還要把儲存庫根目錄的 `scripts/` 與 `config.example.json` 複製到該技能資料夾內。
使用前確認其中有 `scripts/zotero_client.py`。

目錄的 18 個技能包含 13 個 Hub 技能和兩個核心寫作技能。
寫作儲存庫另附四個繁簡中文版本。若要用 Hub 查核手稿，
請依照[執行環境說明](runtime-contract.zh-TW.md#本機視覺工作區)設定完整且可信任的寫作套件。

### 2. 各 host 載入方式

| Host | 怎麼載入 `SKILL.md` | 本 repo 狀態 |
|---|---|---|
| **Codex CLI** | 如果你的 Codex 版本支援 skills directory，就放進 Codex skills 目錄；否則把 `SKILL.md` inline 到 `codex exec` 或 task prompt。 | 結構上可攜；不是 marketplace install。 |
| **Cursor / Windsurf** | 把 `SKILL.md` 放進 `.cursor/rules/`、`~/.cursor/skills/`，或目前 editor 支援的 rules / skills 位置。 | 結構上可攜；用 editor discovery 驗證。 |
| **Gemini CLI** | 把 `SKILL.md` inline 進 prompt，例如 `gemini -p`。 | 結構上可攜；沒有 auto-trigger。 |
| **Antigravity** | 把 `SKILL.md` 放進 `~/.agents/skills/<skill>/SKILL.md`（或搭配 `research-hub-pipeline` 執行 `research-hub install --platform antigravity`）。 | 結構上可攜；`research-hub-pipeline` 支援寫入 `~/.agents/skills`。 |
| **Hermes Agent** | `hermes skills install <github-raw-url-to-SKILL.md>`。 | `literature-triage-matrix` 已在 Hermes 0.13.0 skill-load 驗證；inference loop 尚未測。 |
| **OpenClaw** | 在你的 OpenClaw 安裝支援 `SKILL.md` skills 時，用 `~/.openclaw/skills/<skill>/SKILL.md` 這類目錄。 | 結構上相容；本 repo 尚未 release-grade verified。 |
| **通用 API client** | 把 `SKILL.md` 當 system / developer prompt context，需要時附上引用的 `references/`。 | 可攜 prompt contract。 |

### 3. 實際呼叫範例

`<repo>` 換成你 clone 下來的絕對路徑。

**Codex CLI** —— 對 5 篇 paper 跑 `literature-triage-matrix`：

```bash
codex exec --sandbox workspace-write -C "$(pwd)" \
  "$(cat <repo>/skills/literature-triage-matrix/SKILL.md)

  現在對 ./papers/ 5 篇做 9 欄比較表，輸出寫到
  .research/literature_matrix.md。"
```

**Gemini CLI** —— 對一段草稿跑 `academic-writing-skills` banned-word audit：

```bash
gemini -p "$(cat <repo>/skills/academic-writing-skills/SKILL.md)

audit 這段有沒有 banned word 跟 overclaim:
$(cat draft_paragraph.md)"
```

**Cursor / Windsurf** —— 把 skill 放進專案 rules：

```bash
mkdir -p .cursor/rules
cp <repo>/skills/literature-triage-matrix/SKILL.md \
   .cursor/rules/literature-triage-matrix.md
```

**OpenClaw** —— 手動 directory 形狀，等待 release-grade verification：

```bash
mkdir -p ~/.openclaw/skills/literature-triage-matrix
cp <repo>/skills/literature-triage-matrix/SKILL.md \
   ~/.openclaw/skills/literature-triage-matrix/SKILL.md
```

### 4. 哪些 skill 在 Claude Code 之外比較合理

- 純 workflow skill 最適合跨 AI 使用，例如 `literature-triage-matrix`、
  `gap-to-topic`、`research-design-helper`、`research-context-compressor`、
  `research-project-orienter`、`paper-memory-builder`。它們定義的是
  instructions 與 output contract，不依賴 Claude 特定機制。
- `academic-writing-skills` 只要 host 能讀 manuscript 與 `.paper/`
  context 就能用。
- `notebooklm-brief-verifier` 的 manual fallback 模式任何 host 都能跑。
- `zotero-skills` 需要 AI host 能呼叫 Zotero local 或 Web API；
  `SKILL.md` 本身只是 routing contract。
- `research-hub` 僅在所選操作會呼叫 `research-hub` 指令時，才需要
  PATH 上的 `research-hub-pipeline` Python CLI。使用 Codex 或 Claude Code
  原生工具搜尋與閱讀文獻，不需要 Hub CLI 或建立 Hub 專案；仍須使用
  host 可用且已授權的工具，遵守共同研究與來源審核規範。
- `research-hub-multi-ai` 只有計畫會呼叫 `research-hub` 時，才需要 Hub CLI
  能力與 `research-hub doctor`。缺少 Hub 時不要產生 Hub 命令；健康的
  delegate-only 計畫不需 Hub 即可繼續。仍須確認每個指定的 leaf skill 與
  wrapper 可用、執行其文件規定的 preflight，並在 delegation 前保留適用的
  資料、費用與寫入授權檢查。
- `codex-delegate` / `antigravity-delegate` 主要適合 Claude Code 對外
  delegation，處理有邊界的機械性工作；如果你已經在 Codex 或 Antigravity 裡，
  通常直接用目標 skill 即可。
- 一般 Claude Code-to-Codex 整合，在 runtime 適用時優先使用
  [官方 plugin](https://github.com/openai/codex-plugin-cc)。已接受的 codex-delegate
  0.1.5 保留給既有 on-disk brief、result/sentinel 與 Bash/PowerShell 的同步 adapter。
  不另造 broker，也不代表 coding quality 或 total model cost 較好；
  [同條件比較的界線](system-assessment.zh-TW.md#同條件比較與限制) 說明驗證範圍。
