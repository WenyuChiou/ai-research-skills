<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[![AI Research Skills — 8段階研究ワークフロー](docs/img/readme-hero.ja.png)](docs/pipeline.md)

</div>

# AI Research Skills

**大学院生・ポスドク・研究支援スタッフ向けの 18 個のオープンな `SKILL.md` モジュールです。**

8 段階の研究ワークフローを整理しています。ローカル作業環境は [Research Hub のスクリーンショット（プレビュー版、英語）](https://github.com/WenyuChiou/research-hub/blob/df47cbf03df758ed07a28458164d17dfafbc418b/README.md#workspace-preview)を参照してください。

**コーディング＆CLI エージェント**

<img src="docs/img/chips/chip-claude-code.svg" alt="Claude Code" height="28"> <img src="docs/img/chips/chip-codex.svg" alt="Codex" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28"> <img src="docs/img/chips/chip-antigravity.svg" alt="Antigravity" height="28"> <img src="docs/img/chips/chip-cursor.svg" alt="Cursor" height="28"> <img src="docs/img/chips/chip-openclaw.svg" alt="OpenClaw" height="28">

**パーソナルエージェント**

<img src="docs/img/chips/chip-claude-duet.svg" alt="Claude Duet" height="28"> <img src="docs/img/chips/chip-muse.svg" alt="Muse" height="28"> <img src="docs/img/chips/chip-grok-bot.svg" alt="Grok Bot" height="28"> <img src="docs/img/chips/chip-dots.svg" alt="dots" height="28">

**チャット＆Web アプリ**

<img src="docs/img/chips/chip-claude.svg" alt="Claude" height="28"> <img src="docs/img/chips/chip-chatgpt.svg" alt="ChatGPT" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28">

**文献管理＆ノート**

<img src="docs/img/chips/chip-zotero.svg" alt="Zotero" height="28"> <img src="docs/img/chips/chip-obsidian.svg" alt="Obsidian" height="28"> <img src="docs/img/chips/chip-notebooklm.svg" alt="NotebookLM" height="28">

**ワークステーション・執筆・査読**

<img src="docs/img/chips/chip-research-hub.svg" alt="Research Hub" height="28"> <img src="docs/img/chips/chip-academic-writing.svg" alt="Academic Writing" height="28"> <img src="docs/img/chips/chip-paper-review.svg" alt="Paper Review" height="28"> · <sub>[オプション接続](docs/optional-connectors.md)</sub>

## クイックスタート

公開論文の抄録 2 件を A・B に分けて AI に貼り付ければ、インストール不要で試せます。

> この 2 件の抄録だけを読み、何が言えるか、見解の相違や不確かな点、次に読むべき節を 3 項目以内で示してください。各知見に出典 A または B を付け、本文の確認が必要な点を明記してください。

[架空の論文 6 本を使った文献選別テンプレート（英語）](docs/example-literature-review-deliverable.md)

<details>
<summary>2 件のオフライン例で Research Hub を試す</summary>

[Python 3.10+ 仮想環境を有効にして](docs/setup-guide.md#hub-venv) `python -m pip install -U research-hub-pipeline` を実行し、`research-hub open --help` に `--demo` と `--root` があることを確認してから新しいフォルダーを指定します。

```bash
research-hub open --demo --root ./research-hub-demo
```

末尾が **reading and review outline** のプロジェクトを開き、**Evidence** の未検証主張を確認してください。`Ctrl+C` で終了します。

</details>

<details>
<summary>スキルのインストールと連携設定（任意）</summary>

| 選択肢 | コマンド | 参照ガイド |
|---|---|---|
| **Claude Code マーケットプレイス** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [導入ガイド](docs/install.md) |
| **外部サービス連携（任意）** | [Python 3.10+ 仮想環境](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup`（**Zotero** · **Obsidian** · **NotebookLM**） | [セットアップガイド](docs/setup-guide.md) |

検出したすべての環境に 18 個のスキルを配置することもできます（Codex のみの場合は `auto` を `codex` に変更：`--platform codex` または `-Platform codex`）。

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

## 研究ワークフロー

`.research/` と `.paper/` はプロジェクト内に保存します。各主張を原文が裏付けているかは、ご自身で判断してください。

[3 ファイルの例（英語）](docs/examples.md#hub-file-check)（Hub プレビュー版で **Evidence → Import research files**、または例にある CLI 検査）。

<details>
<summary>8 段階ロードマップ図を表示（Skills・MCP・連携ツール）</summary>

[![AI Research Skills — 8 ステージ研究ロードマップ＆Skills・MCP・ツール全体図](docs/img/pipeline-overview.ja.png)](docs/pipeline.md)

</details>

## タスク別スキル一覧

| 段階とタスク | スキル | 役割と主な成果物 |
|---|---|---|
| **探索と選別** | `research-hub` · `paper-summarize` · `literature-triage-matrix` · `notebooklm-brief-verifier` | マルチ検索（[Stage 1 原生手順](docs/pipeline.md#1-discover-literature)）、7/5 部構成要約、[比較表](docs/example-literature-review-deliverable.md)、NotebookLM ブリーフ照合 |
| **Zotero 管理** | `zotero-library-curator` · `zotero-skills` | 読取専用の重複・タグ監査プラン提示後、承認済み CRUD と PDF 添付（書込前に `zotero.sqlite` + `storage/` をバックアップ） |
| **課題設定と設計** | `gap-to-topic` · `research-design-helper` | 3 関門ギャップ査定（[トピック評価書 (.docx)](docs/example-topic-dossier.docx)）＆研究設計対話（[設計書 (.md)](docs/example-design-brief.md)） |
| **検証と根拠固定** | `research-analysis-verifier` · `paper-memory-builder` | Stage 4–6 リーク／統計／図表検査＆[`claims.yml`](docs/example-paper-memory-claims.yml)／[`figures.yml`](docs/example-paper-memory-figures.yml) 台帳 |
| **執筆・査読・発表** | `academic-writing-skills` · `paper-review` · [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 構成展開、AI 臭除去、読取専用査読メモ、および連携スライド台本・投稿用図表 |
| **記憶維持と制御** | `research-context-compressor` · `research-project-orienter` · `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | `.research/` マニフェスト、8 段階承認ゲート、Codex / Antigravity CLI 委譲 |

## ドキュメント

| 分野 | リンク |
|---|---|
| **ワークフローと実例** | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **スキル一覧と導入** | [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **設計と安全ゲート** | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **検証範囲** | 全 5 プラグイン・18 スキルを収録 — [Verification Report](docs/verification.md) |
