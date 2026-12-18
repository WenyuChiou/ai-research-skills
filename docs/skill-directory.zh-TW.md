# Skill 目錄

實用 index——從你已經在用的工具組合開始，再裝對應的 skill。
英文版：[skill-directory.md](skill-directory.md)。

按工具組合 / 寫稿 / AI assistant 找對應 skill 的 checklist：
[researcher-workflow-checklist.zh-TW.md](researcher-workflow-checklist.zh-TW.md)。
哪些 skill 只需要 Markdown 指令、哪些需要 `research-hub-pipeline`，
請看 [runtime-contract.zh-TW.md](runtime-contract.zh-TW.md)。

## 按你的工具組合挑

| 你用 | 從這個開始 | 安裝 |
|---|---|---|
| Zotero + Obsidian | `research-hub` | `claude plugin install research-workspace@ai-research-skills`，然後 `pip install research-hub-pipeline` + `research-hub setup` |
| Obsidian + NotebookLM | `research-hub` | 同上，setup 時選 `analyst` persona |
| Zotero + NotebookLM | `research-hub` | 同上，setup 時選 `researcher` persona |
| 人文 / 質性研究（Zotero、不寫 code） | `research-hub` | 同上，setup 時選 `humanities` persona |
| 寫論文 | `academic-writing-skills` | `claude plugin install academic-writing-skills@ai-research-skills` |
| 大型 Zotero library 整理 | `zotero-skills` | `claude plugin install zotero-skills@ai-research-skills` |
| Code-heavy AI handoff | `codex-delegate` | `claude plugin install codex-delegate@ai-research-skills` |
| 有邊界的機械性 AI handoff | `antigravity-delegate` | `claude plugin install antigravity-delegate@ai-research-skills` |

## 完整 skill 清單

### research-hub plugin（research-workspace）

Repo：[research-hub](https://github.com/WenyuChiou/research-hub)

安裝：

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
# 想要 CLI（pipeline 自動化）：
pip install research-hub-pipeline
research-hub setup
```

`setup` 是互動式——自動偵測 Claude Code、會問你 Zotero default
collection（`analyst` 略過）、會問你要不要登入 NotebookLM。

選用的 NotebookLM 自動化（也可以在 setup 時答 yes）：

```bash
pip install "research-hub-pipeline[playwright]"
research-hub notebooklm login --auto-detect
```

| Skill | 何時用 | SKILL.md |
|---|---|---|
| `research-hub` | 想讓 AI 找論文、ingest source、操作 Zotero/Obsidian/NotebookLM、開 dashboard、維護 vault。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-hub/SKILL.md) |
| `research-hub-multi-ai` | 想讓 primary model、Codex、Antigravity 分擔有邊界的機械性 research-hub 工作（cross-cutting routing）。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-hub-multi-ai/SKILL.md) |
| `research-design-helper` | 想用 5 段 Socratic 對話 sharpen 研究問題（RQ → mechanism → identifiability → validation → risks），產出 `.research/design_brief.md`。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-design-helper/SKILL.md) |
| `research-context-compressor` | 想產出 `.research/` manifest，未來 AI session 就不必重掃整個 repo。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-context-compressor/SKILL.md) |
| `research-project-orienter` | repo 已經有 `.research/` manifest，想快速產 orientation 摘要。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-project-orienter/SKILL.md) |
| `literature-triage-matrix` | 想對 Zotero collection、Obsidian cluster 或手動論文清單做緊湊比較表。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/literature-triage-matrix/SKILL.md) |
| `paper-memory-builder` | 想在寫稿 / 修稿前產出 `.paper/claims.yml` 跟 `.paper/figures.yml`。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/paper-memory-builder/SKILL.md) |
| `paper-summarize` | 預設由 AI 主機依研究類型分流精讀論文並產出全文摘要（實證七段契約 vs 理論／概念／形式／歷史五部契約，選用 Hub SQLite 交接時可決定性對應七欄；免裝 Hub 或額外 LLM CLI）；亦支援既有 abstract-only CLI 更新已授權的 Obsidian 與 Zotero 筆記（非全文閱讀或驗證；多目的地寫入非分散式交易，未確認遠端寫入保持 unknown，僅提供受保護的 best-effort 本機補償，不自動重試未知結果）。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/paper-summarize/SKILL.md) |
| `notebooklm-brief-verifier` | 下載了 NotebookLM brief，想 verify source 涵蓋、未根據的 claim、矛盾敘述。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/notebooklm-brief-verifier/SKILL.md) |
| `zotero-library-curator` | 想 audit Zotero library——找重複 DOI、orphan item、提整理計畫。Read-only；寫操作丟給 `zotero-skills`。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/zotero-library-curator/SKILL.md) |
| `gap-to-topic` | 在選論文或 proposal 題目,需要 go/no-go 判斷——產出決策卷宗,讓候選題目過三閘:缺口開著嗎、算貢獻嗎、做得到嗎。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/gap-to-topic/SKILL.md) |
| `research-workflow-orchestrator` | 需要可恢復的 controller，協調 orient、scope、discover、synthesize、design、execute、write、release；read-only / 可逆步驟自動前進，human gates 暫停。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-workflow-orchestrator/SKILL.md) |
| `research-analysis-verifier` | 寫稿前想執行 Stage 4–6 決定性檢查：資料與切分洩漏、不合理統計值、實驗紀錄溯源，以及圖表數值一致性。 | [SKILL.md](https://github.com/WenyuChiou/research-hub/blob/master/skills/research-analysis-verifier/SKILL.md) |

### academic-writing-skills

Repo：[academic-writing-skills](https://github.com/WenyuChiou/academic-writing-skills)

安裝：

```bash
claude plugin install academic-writing-skills@ai-research-skills
```

| Skill | 何時用 | SKILL.md |
|---|---|---|
| `academic-writing-skills` | 需要 extended outline、逐段或逐節撰寫、術語與流暢度檢查、revision、evidence alignment、跨檔案檢查或 release readiness。 | [SKILL.md](https://github.com/WenyuChiou/academic-writing-skills/blob/main/skills/academic-writing-skills/SKILL.md) |
| `paper-review` | 需要 review-only 科學審查，並依稿件按需選用 psychometrics／SEM、AI／LLM、水資源／CNHS、洪水／hydrodynamic、round 或明確指定的 reviewer modules。 | [SKILL.md](https://github.com/WenyuChiou/academic-writing-skills/blob/main/skills/paper-review/SKILL.md) |

### zotero-skills

Repo：[zotero-skills](https://github.com/WenyuChiou/zotero-skills)

安裝：

```bash
claude plugin install zotero-skills@ai-research-skills
```

| Skill | 何時用 | SKILL.md |
|---|---|---|
| `zotero-skills` | 需要對 Zotero 做完整 CRUD：search、add、update、delete、collection、tag、note、PDF attachment。 | [SKILL.md](https://github.com/WenyuChiou/zotero-skills/blob/master/skills/zotero-skills/SKILL.md) |

### AI delegation skills

Repo：[codex-delegate](https://github.com/WenyuChiou/codex-delegate)、
[antigravity-delegate](https://github.com/WenyuChiou/antigravity-delegate)

安裝：

```bash
claude plugin install codex-delegate@ai-research-skills
claude plugin install antigravity-delegate@ai-research-skills
```

| Skill | 何時用 | SKILL.md |
|---|---|---|
| `codex-delegate` | Coding 工作 token 重、機械性、跨多檔案，Claude 督導、Codex 實際執行。 | [SKILL.md](https://github.com/WenyuChiou/codex-delegate/blob/master/skills/codex-delegate/SKILL.md) |
| `antigravity-delegate` | 工作有明確邊界、機械性、非誠實性關鍵，Claude 督導、Antigravity 實際執行。 | [SKILL.md](https://github.com/WenyuChiou/antigravity-delegate/blob/master/skills/antigravity-delegate/SKILL.md) |

### 伴隨技能（選配）

Repo：[research-talk-coach](https://github.com/WenyuChiou/research-talk-coach)（`v1.0.0`）、
[technical-visual-explainer](https://github.com/WenyuChiou/technical-visual-explainer)（`v1.1.1`）

使用 `scripts/deploy.sh --with-companions` 或 `scripts/deploy.ps1 -WithCompanions` 一併部署（詳見 [install.zh-TW.md](install.zh-TW.md)）：

| Skill | 何時用 | SKILL.md |
|---|---|---|
| `research-talk-coach` | 需要將研究論文轉為適合跨領域聽眾的簡報、完整逐字講稿與試講／Q&A 教練。 | [SKILL.md](https://github.com/WenyuChiou/research-talk-coach/blob/main/skills/research-talk-coach/SKILL.md) |
| `technical-visual-explainer` | 需要 4 步混合式系統架構圖（`SVG`／`.drawio`）、漸進式簡報圖組，或依期刊領域分流的定量數據圖與表格。 | [SKILL.md](https://github.com/WenyuChiou/technical-visual-explainer/blob/main/skills/technical-visual-explainer/SKILL.md) |

## 快速建議

- 新研究 workspace：先裝 `research-hub`（research-workspace plugin）。
- 寫論文：裝 `academic-writing-skills`。
- 整理 Zotero：裝 `zotero-skills`。
- 多 AI CLI 處理有邊界的機械性工作：裝 `codex-delegate` 跟 / 或 `antigravity-delegate`。
- 想推給合作者：先送他這份目錄，再指出他需要哪個 skill。
