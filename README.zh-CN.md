<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8 阶段科研流程图](docs/img/readme-hero.zh-CN.png)](docs/pipeline.md)

# AI Research Skills

**把你的 AI 助手变成懂学术规范的科研搭档——从文献检索、缺口验证、研究设计，一路到有证据支撑的论文写作与审稿准备。**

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

[8 阶段流程](docs/pipeline.md) · [17 个技能目录](docs/skill-directory.md) · [安装指南](docs/install.md) · [示例输出](docs/examples.md)

</div>

---

## 1. 一键安装

**方案 A** 30 秒部署 17 个开放 [`SKILL.md`](docs/install.md)；**方案 B** 另含本地工作台与 Zotero／Obsidian／NotebookLM 联动。

### 方案 A — 一键部署全部 17 个 Skills（自动检测环境）

```bash
# macOS / Linux / Git Bash：检测 Git、Python 与 AI 平台后一键部署全部 17 个技能
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
bash ai-research-skills/scripts/deploy.sh --platform auto
```

```powershell
# Windows PowerShell：检测本机环境就绪度并部署到已安装的 AI 目录
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
powershell -ExecutionPolicy Bypass -File .\ai-research-skills\scripts\deploy.ps1 -Platform auto
```

也可通过 **Claude Code** 插件市场安装：

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
```

### 方案 B — 本地工作台与集成

```bash
pip install -U research-hub-pipeline
research-hub setup        # 交互式配置 AI 与 Zotero / Obsidian / NotebookLM
research-hub doctor       # 一键体检环境与连接
research-hub open --demo  # 打开本地 Reading Desk 与矩阵
```

<details>
<summary>📦 环境与 MCP 前置检查表（点击展开）</summary>

| 组件 | 状态 | 用途 | 检查 / 指南 |
|---|---|---|---|
| **AI 平台**（`Claude Code` · `Codex` · `Gemini` · `Antigravity` · `Cursor`） | 必选 | 运行 17 个开放 `SKILL.md` | `deploy.sh` / `deploy.ps1` 自动检测 |
| **Git · Python 3.10+** | Git / 可选 | 拉取技能／运行 `research-hub` CLI | `git --version` · `research-hub doctor` |
| **Zotero 7 · Obsidian · NotebookLM** | 可选 | 文献库、笔记与简报同步（**写入前先导出 RDF 备份**） | [配置指南](docs/setup-guide.md) |
| **MCP（`research-hub-mcp` · `WebMCP`）** | 可选 | 执行 `install --mcp --platform <host>` 绑定工作区工具 | [安装指南](docs/install.md) |

</details>

**第一句提示词：** *“按方法、数据、主张与局限对比这 5 篇洪水智能体论文，保留矛盾结论并指出研究缺口。”*

---

## 2. 科研生命周期路线图

每阶段均以纯文本 YAML／Markdown 接力，跨对话窗口或切换模型都不会丢失上下文：

[![AI Research Skills — 8 阶段科研路线图与 Skills・MCP・工具全景图](docs/img/pipeline-overview.zh-CN.png)](docs/pipeline.md)

| 当前卡点 | 阶段与核心 Skills | 典型产出 |
|---|---|---|
| **检索筛选多篇文献** | **Phase 1（1–2）：** `research-hub` · `paper-summarize` · `literature-triage-matrix` · `gap-to-topic` | [综述 (.docx)](docs/example-literature-review-deliverable.docx) · [矩阵 (.md)](docs/example-literature-review-deliverable.md) · [选题 (.docx)](docs/example-topic-dossier.docx) |
| **收敛 RQ 与项目脉络** | **Phase 2（3a–3b）：** `research-design-helper` · `research-context-compressor` · `research-project-orienter` | [设计书 (.md)](docs/example-design-brief.md) · `.research/project_manifest.yml` |
| **建模、实验与绘图** | **Phase 3（4–6）：** `research-design-helper` · `codex-delegate` · `antigravity-delegate` | 实验矩阵与诊断图表 |
| **写作、对账与模拟审稿** | **Phase 4（7–8）：** `paper-memory-builder` · `academic-writing-skills` · `paper-review` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |

---

## 3. 核心 Skills 与配套工具

### 核心科研与写作（11 项）

| 任务 | Skill | 一句话用途 | 示例 |
|---|---|---|---|
| **检索与筛选文献** | `research-hub` | 多路检索（[Stage 1 原生文献路线](docs/pipeline.md#1-discover-literature)），记录精读深度 | [综述 (.docx)](docs/example-literature-review-deliverable.docx) |
| **按论文类型精读** | `paper-summarize` | 实证（7 段式）／理论（5 段式）结构化摘要 | 结构化笔记 |
| **横向对比 5–30 篇** | `literature-triage-matrix` | 生成 `方法 × 数据 × 主张 × 局限` 矩阵 | [矩阵 (.md)](docs/example-literature-review-deliverable.md) |
| **核查 NotebookLM** | `notebooklm-brief-verifier` | 对照原论文包核查 AI 简报漏读与幻觉 | 核查报告 |
| **Zotero 体检（只读）** | `zotero-library-curator` | 排查重复 DOI 与缺漏标签，仅出预览计划 | 只读方案 |
| **Zotero 维护（读写）** | `zotero-skills` | 检索、批量打标、去重并安全挂载 PDF | 更新后库 |
| **验证选题与缺口** | `gap-to-topic` | 三关检验：缺口真开放？有贡献？能落地？ | [选题 (.docx)](docs/example-topic-dossier.docx) · [`.gaps.yml`](docs/example-topic-dossier.gaps.yml) |
| **研究设计与实验对话** | `research-design-helper` | 编码前厘清 RQ → 机制 → 基线 → 风险 | [设计书 (.md)](docs/example-design-brief.md) |
| **锁定主张与图表账本** | `paper-memory-builder` | 提取主张与数值；无依据强制标 `status: gap` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |
| **起草、去 AI 味与返修** | `academic-writing-skills` | 扩写提纲、术语审查、去 AI 腔与审稿回复信 | 正文与回复信 |
| **模拟同行评审** | `paper-review` | 审稿人视角的分野检查（SEM、AI/LLM、水文） | 审稿备忘录 |

### 记忆与多模型协作（6 项）

| 需求 | Skill | 一句话角色 |
|---|---|---|
| **跨会话保留上下文** | `research-context-compressor` | 生成 `.research/` 清单，免去重复扫描 |
| **新窗口快速接手** | `research-project-orienter` | 读取 `.research/` 快速还原问题与进度 |
| **8 阶段可控工作流** | `research-workflow-orchestrator` | 只读步骤自动推进，遇关键闸门暂停审批 |
| **按特长跨模型分工** | `research-hub-multi-ai` | 推理与评审留主模型，机械任务派外部 CLI |
| **批量代码与单元测试** | `codex-delegate` | 多文件样板与批量重构交给 Codex CLI |
| **受控机械式编辑** | `antigravity-delegate` | 边界清晰的无判定编辑交给 Antigravity CLI |

### 配套汇报、图解与工作台

| 需求 | 工具 | 核心能力与获取 |
|---|---|---|
| **论文转 PPT＋讲稿** | [**`research-talk-coach`**](https://github.com/WenyuChiou/research-talk-coach) | 页面结构、逐字讲稿与 Q&A 准备（独立仓库） |
| **机制与系统图解** | [**`technical-visual-explainer`**](https://github.com/WenyuChiou/technical-visual-explainer) | 从全景到局部的因果技术图解（独立仓库） |
| **本地文献工作台** | [**`research-hub` Workstation**](https://github.com/WenyuChiou/research-hub) | 本地 SQLite 阅读台与雷达（`pip install -U research-hub-pipeline`） |

---

## 4. 安全闸门与文档

- **关键决定由你拍板：** Zotero 写入、缺口采纳与投稿封版均需人工确认（**写入前请务必先导出 Zotero RDF 备份**）。

<details>
<summary>验证边界与自动化检查说明（点击展开）</summary>

本目录收录 17 个 skills（分属 5 个可安装模块），主要在英文与中文水资源及智能体模拟科研流程中经过实测。静态结构与契约检查不代表 live host 运行行为，每月只读健康/漂移检查也不会自动续期人工验证日期（详见 [验证报告](docs/verification.md)）。

</details>

| 文档 | 链接 |
|---|---|
| 阶段交接物与示例 | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| 技能目录与安装 | [Skill Directory](docs/skill-directory.md) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| 架构与验证报告 | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Verification Report](docs/verification.md) |

MIT License · 面向研究生、博士后与科研支持人员开源。
