<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8 阶段科研流程图](docs/img/readme-hero.zh-CN.png)](docs/pipeline.md)

# AI Research Skills

**本目录收录 18 个开放的 `SKILL.md` 模块，供研究生、博士后和科研支持人员使用。**

本页的图解说明研究流程。另行安装的本地工作台可参考 [Research Hub 实际界面（预览版，英文）](https://github.com/WenyuChiou/research-hub/blob/8ca7099cd84c934c7e5512d0fde9a4fe80308ddf/README.md#workspace-preview)。

[![Claude Code](docs/img/logos/claude-code.svg)](docs/install.md)
[![OpenAI Codex](docs/img/logos/codex.svg)](docs/install.md)
[![Google Gemini](docs/img/logos/gemini.svg)](docs/install.md)
[![Antigravity](docs/img/logos/antigravity.svg)](docs/install.md)
[![Cursor](docs/img/logos/cursor.svg)](docs/install.md)
<br/>
[![Zotero](docs/img/logos/zotero.svg)](docs/setup-guide.md)
[![Obsidian](docs/img/logos/obsidian.svg)](docs/setup-guide.md)
[![NotebookLM](docs/img/logos/notebooklm.svg)](docs/setup-guide.md)
[![License: MIT](docs/img/logos/mit-license.svg)](LICENSE)

</div>

## 快速开始

把两篇公开摘要粘贴到 AI 助手中，标为 A、B。首次试用无需安装任何工具。

> 仅根据这两篇摘要，用最多 3 点说明证据支持什么、哪里有分歧或仍不确定，以及下一步最该读哪个章节。每项发现都标明来源 A 或 B，需要查全文的地方请注明。

[查看用六篇虚构论文演示的文献初筛模板（英文）](docs/example-literature-review-deliverable.md)

<details>
<summary>用两个离线示例试用 Research Hub</summary>

先[激活 Python 3.10 或更高版本的虚拟环境](docs/setup-guide.md#hub-venv)，再运行 `python -m pip install -U research-hub-pipeline`。确认 `research-hub open --help` 列出 `--demo` 和 `--root`。请用新文件夹存放示例。

```bash
research-hub open --demo --root ./research-hub-demo
```

在浏览器中选择标题以 **reading and review outline** 结尾的项目。在「证据」页找出那项关联了两条来源、仍待验证的主张。试用时无需连接外部服务。在终端按 `Ctrl+C` 即可停止。

</details>

<details>
<summary>可选功能和安装方式</summary>

选择一种安装方式即可。以下命令会在**所有检测到的平台**安装 18 个技能。如果检测不到平台，或只想安装到 Codex，请把 `auto` 改为 `codex`（`--platform codex` 或 `-Platform codex`）。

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

| 选项 | 命令 | 参考文档 |
|---|---|---|
| **Claude Code 插件市场** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [安装指南](docs/install.md) |
| **可选集成** | [激活 Python 3.10+ 虚拟环境](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup`（连接 **Zotero** · **Obsidian** · **NotebookLM**） | [配置指南](docs/setup-guide.md) |

</details>

## 科研工作流架构

把 `.research/` 和 `.paper/` 保存在项目中。每项主张是否有原文支持，仍需你判断。

试试[三个文件的示例（英文）](docs/examples.md#hub-file-check)。Hub 预览版可在新项目中选择“证据 → 导入研究文件”。若安装的版本没有此选项，请改用示例中的命令。两种方式都只核对文件和链接。

[![AI Research Skills — 8 阶段科研路线图与 Skills・MCP・工具全景图](docs/img/pipeline-overview.zh-CN.png)](docs/pipeline.md)

## 按任务选技能

| 科研任务 | Skills | 产出与核心角色 |
|---|---|---|
| **检索与筛选文献** | `research-hub` · `paper-summarize` · `literature-triage-matrix` | 多路检索（[Stage 1 原生文献路线](docs/pipeline.md#1-discover-literature)）、7/5 段式精读笔记与[对比矩阵](docs/example-literature-review-deliverable.md) |
| **核查 AI 简报** | `notebooklm-brief-verifier` | 对照原论文包核查 NotebookLM 简报漏读来源与无依据结论 |
| **Zotero 体检与维护** | `zotero-library-curator` · `zotero-skills` | 先出只读查重／标签巡检计划，确认后再执行批量写入与挂接 PDF（写入前先备份 `zotero.sqlite` + `storage/`） |
| **验证选题与缺口** | `gap-to-topic` | 三关检验（缺口真开放？有贡献？能落地？）→ [选题评估书 (.docx)](docs/example-topic-dossier.docx) |
| **研究设计与实验对话** | `research-design-helper` | 编码前厘清 RQ → 机制 → 验证基线 → 风险清单 → [研究设计书 (.md)](docs/example-design-brief.md) |
| **数据、统计与图表核验** | `research-analysis-verifier` | 写稿前运行 Stage 4–6 确定性闸门检查数据泄漏、统计上下界、实验记录与图表数值一致性 |
| **锁定主张与图表账本** | `paper-memory-builder` | 用 [`claims.yml`](docs/example-paper-memory-claims.yml) 和 [`figures.yml`](docs/example-paper-memory-figures.yml) 记录依据。示例的 C1 只根据标题，仍是草稿，C2–C5 则缺少证据。 |
| **起草、去 AI 味与返修** | `academic-writing-skills` · `paper-review` | 扩写提纲、术语审查、去 AI 腔、审稿回复信与多领域模拟同行评审备忘录 |
| **跨会话保存与接手脉络** | `research-context-compressor` · `research-project-orienter` | 写入 `.research/` 项目清单，新对话免重扫仓库即可快速接手 |
| **流程编排与跨模型分工** | `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | 只读步骤自动推进、关键闸门暂停审批，并将受控代码或编辑任务委派 Codex / Antigravity CLI |
| **汇报、系统图解与论文图表** *(配套)* | [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 将论文转化为 PPT 讲稿、4 步混合式系统架构图（`SVG`/`PDF`/`.drawio`）与分领域定量数据图表 |

## 文档与治理规范

| 主题 | 说明与链接 |
|---|---|
| **流程与示例产出** | 8 阶段交接规范、实测交付物与核对清单 — [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **技能目录与安装** | 全技能索引、工具分工表、部署参数与 Zotero／Obsidian／NotebookLM 配置 — [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **架构与安全把关** | Zotero 写入、锁定主张与投稿封版均需人工确认 — [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **验证范围与边界** | 本目录收录 18 个 skills（分属 5 个模块）；静态结构检查不代表 live host 运行行为，每月只读健康/漂移检查不会自动续期人工验证日期，未解决的发现仍需人工审查 — [Verification Report](docs/verification.md) |
