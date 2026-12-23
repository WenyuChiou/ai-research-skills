<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[![AI Research Skills — 8 阶段科研流程图](docs/img/readme-hero.zh-CN.png)](docs/pipeline.md)

</div>

# AI Research Skills

**收录 18 个开放 `SKILL.md` 模块，供研究生、博士后和科研支持人员使用。**

图解对应 8 阶段研究流程；独立本地工作台见 [Research Hub 实际界面（预览版，英文）](https://github.com/WenyuChiou/research-hub/blob/df47cbf03df758ed07a28458164d17dfafbc418b/README.md#workspace-preview)。

**编程与命令行助手**

<img src="docs/img/chips/chip-claude-code.svg" alt="Claude Code" height="28"> <img src="docs/img/chips/chip-codex.svg" alt="Codex" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28"> <img src="docs/img/chips/chip-antigravity.svg" alt="Antigravity" height="28"> <img src="docs/img/chips/chip-cursor.svg" alt="Cursor" height="28"> <img src="docs/img/chips/chip-openclaw.svg" alt="OpenClaw" height="28">

**个人助手**

<img src="docs/img/chips/chip-claude-duet.svg" alt="Claude Duet" height="28"> <img src="docs/img/chips/chip-muse.svg" alt="Muse" height="28"> <img src="docs/img/chips/chip-grok-bot.svg" alt="Grok Bot" height="28"> <img src="docs/img/chips/chip-dots.svg" alt="dots" height="28">

**网页对话助手**

<img src="docs/img/chips/chip-claude.svg" alt="Claude" height="28"> <img src="docs/img/chips/chip-chatgpt.svg" alt="ChatGPT" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28">

**文献与笔记**

<img src="docs/img/chips/chip-zotero.svg" alt="Zotero" height="28"> <img src="docs/img/chips/chip-obsidian.svg" alt="Obsidian" height="28"> <img src="docs/img/chips/chip-notebooklm.svg" alt="NotebookLM" height="28">

**工作站、写作与审查**

<img src="docs/img/chips/chip-research-hub.svg" alt="Research Hub" height="28"> <img src="docs/img/chips/chip-academic-writing.svg" alt="Academic Writing" height="28"> <img src="docs/img/chips/chip-paper-review.svg" alt="Paper Review" height="28"> · <sub>[可选连接器](docs/optional-connectors.md)</sub>

## 快速开始

把两篇公开摘要标为 A、B 粘贴给 AI 助手即可试用，无需安装任何工具：

> 仅根据这两篇摘要，用最多 3 点说明证据支持什么、哪里有分歧或仍不确定，以及下一步最该读哪个章节。每项发现都标明来源 A 或 B，需要查全文的地方请注明。

[查看六篇虚构论文的文献初筛模板（英文）](docs/example-literature-review-deliverable.md)

<details>
<summary>用两个离线示例试用 Research Hub</summary>

先[激活 Python 3.10+ 虚拟环境](docs/setup-guide.md#hub-venv)，运行 `python -m pip install -U research-hub-pipeline`，确认 `research-hub open --help` 列出 `--demo` 与 `--root`，再指定新文件夹：

```bash
research-hub open --demo --root ./research-hub-demo
```

打开结尾为 **reading and review outline** 的项目，在「证据」页查看未验证主张。终端按 `Ctrl+C` 停止。

</details>

<details>
<summary>可选功能和安装方式</summary>

| 选项 | 命令 | 参考文档 |
|---|---|---|
| **Claude Code 插件市场** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [安装指南](docs/install.md) |
| **可选集成** | [Python 3.10+ 虚拟环境](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup`（连接 **Zotero** · **Obsidian** · **NotebookLM**） | [配置指南](docs/setup-guide.md) |

或一次部署全部 18 个技能到已检测平台（只需 Codex 时，将 `auto` 改为 `codex`，即 `--platform codex` 或 `-Platform codex`）：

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

## 科研工作流架构

把 `.research/` 和 `.paper/` 保存在项目中；每项主张是否有原文支持，仍需你判断。

试试[三个文件的示例（英文）](docs/examples.md#hub-file-check)（Hub 预览版选“证据 → 导入研究文件”，或运行示例中的 CLI 检查）。

<details>
<summary>展开 8 阶段路线图（Skills・MCP・工具全景图）</summary>

[![AI Research Skills — 8 阶段科研路线图与 Skills・MCP・工具全景图](docs/img/pipeline-overview.zh-CN.png)](docs/pipeline.md)

</details>

## 按任务选技能

| 阶段与任务 | Skills | 产出与核心角色 |
|---|---|---|
| **检索与筛选文献** | `research-hub` · `paper-summarize` · `literature-triage-matrix` · `notebooklm-brief-verifier` | 多路检索（[Stage 1 原生文献路线](docs/pipeline.md#1-discover-literature)）、7/5 段式精读、[对比矩阵](docs/example-literature-review-deliverable.md)与 NotebookLM 简报核查 |
| **Zotero 体检与维护** | `zotero-library-curator` · `zotero-skills` | 只读查重／标签巡检计划，确认后执行 CRUD 与挂接 PDF（写入前先备份 `zotero.sqlite` + `storage/`） |
| **选题与实验设计** | `gap-to-topic` · `research-design-helper` | 三关检验（[选题评估书 (.docx)](docs/example-topic-dossier.docx)）与编码前研究设计对话（[研究设计书 (.md)](docs/example-design-brief.md)） |
| **验证与锁定证据** | `research-analysis-verifier` · `paper-memory-builder` | Stage 4–6 数据泄漏／统计／图表闸门与 [`claims.yml`](docs/example-paper-memory-claims.yml)／[`figures.yml`](docs/example-paper-memory-figures.yml) 账本 |
| **写作、审查与汇报** | `academic-writing-skills` · `paper-review` · [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 扩写提纲、去 AI 腔、只读评审备忘录，配套汇报讲稿与出版级图表技能 |
| **跨会话保存与编排** | `research-context-compressor` · `research-project-orienter` · `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | `.research/` 清单、8 阶段人工闸门与 Codex / Antigravity CLI 边界委派 |

## 文档与治理规范

| 主题 | 链接 |
|---|---|
| **流程与示例产出** | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **技能目录与安装** | [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **架构与安全把关** | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **验证范围与边界** | 本目录收录 18 个 skills（分属 5 个模块）— [Verification Report](docs/verification.md) |
