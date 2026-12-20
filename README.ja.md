<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8段階研究ワークフロー](docs/img/readme-hero.ja.png)](docs/pipeline.md)

# AI Research Skills

**大学院生・ポスドク・研究支援スタッフ向けに、18 のオープンな `SKILL.md` モジュールをまとめたカタログです。**

このページの図は研究の流れを示しています。別途インストールするローカル作業環境の画面は [Research Hub のスクリーンショット（プレビュー版、英語）](https://github.com/WenyuChiou/research-hub/blob/009c280394965ef9655b4abbf09c7b2d2febecf3/README.md#workspace-preview)で確認できます。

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

## クイックスタート

公開されている論文の抄録を 2 件、A と B に分けて AI アシスタントに貼り付けます。インストールせずに試せます。

> この 2 件の抄録だけを読み、何が言えるか、見解の相違や不確かな点、次に読むべき節を 3 項目以内で示してください。各知見に出典 A または B を付け、本文の確認が必要な点を明記してください。

[架空の論文 6 本を使った文献選別のテンプレートを見る（英語）](docs/example-literature-review-deliverable.md)

<details>
<summary>2 件のオフライン例で Research Hub を試す</summary>

[Python 3.10 以上の仮想環境を有効にして](docs/setup-guide.md#hub-venv)から、 `python -m pip install -U research-hub-pipeline` を実行します。`research-hub open --help` に `--demo` と `--root` があることを確認し、例を保存する新しいフォルダーを指定します。

```bash
research-hub open --demo --root ./research-hub-demo
```

ブラウザでタイトルの末尾が **reading and review outline** のプロジェクトを選びます。**Evidence** で、出典が 2 件ありながら未検証の主張を探してください。外部サービスとの連携は不要です。ターミナルで `Ctrl+C` を押すと終了します。

</details>

<details>
<summary>スキルのインストールと連携設定（任意）</summary>

インストール方法は 1 つだけ選んでください。以下のコマンドは**検出したすべての環境**に 18 個のスキルを配置します。環境が検出されない場合や Codex だけに導入する場合は、`auto` を `codex` に変更します（`--platform codex` または `-Platform codex`）。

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

| 選択肢 | コマンド | 参照ガイド |
|---|---|---|
| **Claude Code マーケットプレイス** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [導入ガイド](docs/install.md) |
| **外部サービスとの連携（任意）** | [Python 3.10 以上の仮想環境を有効化](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup`（**Zotero** · **Obsidian** · **NotebookLM**） | [セットアップガイド](docs/setup-guide.md) |

</details>

## 研究ワークフロー

`.research/` と `.paper/` はプロジェクト内に保存します。各主張を原文が裏付けているかは、ご自身で判断してください。

[3 ファイルの例（英語）](docs/examples.md#hub-file-check)で試せます。Hub のプレビュー版では、新規プロジェクトで **Evidence → Import research files** を選びます。インストール済みの版に項目がなければ、例にあるコマンドを使ってください。どちらもファイルとリンクのみを確認します。

[![AI Research Skills — 8 ステージ研究ロードマップ＆Skills・MCP・ツール全体図](docs/img/pipeline-overview.ja.png)](docs/pipeline.md)

## タスク別スキル一覧

| 研究タスク | スキル | 主な成果物と役割 |
|---|---|---|
| **文献探索・選別** | `research-hub` · `paper-summarize` · `literature-triage-matrix` | マルチ検索（[Stage 1 原生手順](docs/pipeline.md#1-discover-literature)）、7/5 部構造要約ノート＆[比較表](docs/example-literature-review-deliverable.md) |
| **AI ブリーフの照合検証** | `notebooklm-brief-verifier` | NotebookLM 要約と原論文束を照合し、見落とし出典や根拠不足を検出 |
| **Zotero 監査と管理** | `zotero-library-curator` · `zotero-skills` | 読取専用の重複 DOI・タグ診断プラン提示後、承認済み CRUD と PDF 添付（書込前に `zotero.sqlite` + `storage/` をバックアップ推奨） |
| **研究ギャップの妥当性査定** | `gap-to-topic` | 未解決性・貢献・実行可能性の 3 関門審査 → [トピック評価書 (.docx)](docs/example-topic-dossier.docx) |
| **研究・実験設計対話** | `research-design-helper` | 実装前に RQ → 機構 → 検証基準 → リスクを整理 → [設計書 (.md)](docs/example-design-brief.md) |
| **データ・統計・図表の検証** | `research-analysis-verifier` | 執筆前に Stage 4–6 の決定的ゲートで分割リーク・統計値範囲・実行履歴・図表数値の整合性を検査 |
| **主張と図表根拠の固定** | `paper-memory-builder` | [`claims.yml`](docs/example-paper-memory-claims.yml) と [`figures.yml`](docs/example-paper-memory-figures.yml) に根拠を記録します。例の C1 は題名に基づく草稿で、C2–C5 は根拠が不足しています。 |
| **執筆・推敲・査読返答** | `academic-writing-skills` · `paper-review` | 構成案展開、用語一貫性・AI 臭除去、査読反論書＆分野別模擬査読メモ |
| **セッション記憶維持と再開** | `research-context-compressor` · `research-project-orienter` | `.research/` マニフェスト生成で新セッションでも再走査なしに即時把握 |
| **工程制御とマルチ AI 委譲** | `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | 読取工程の自動化・承認ゲート停止と、Codex / Antigravity CLI への境界明確な実装委譲 |
| **発表スライド・図解・論文図表** *(連携)* | [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 論文からの発表スライド＋台本生成、4段階ハイブリッド構成図（`SVG`/`PDF`/`.drawio`）および分野別定量図表の作成 |

## ドキュメント・ガバナンス

| 分野 | 概要とリンク |
|---|---|
| **ワークフローと実例** | 8 段階の入出力仕様・実例・チェックリスト — [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **スキル一覧と導入手順** | 全スキル詳細・ツール使い分け・CLI オプション・Zotero/Obsidian/NotebookLM 設定 — [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **設計思想と安全ゲート** | Zotero 書込・主張確定・投稿前は研究者が承認 — [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **検証範囲と限界** | 全 5 プラグイン・18 スキルを収録。静的検査はライブホスト動作を保証せず、月次の読み取り専用チェックで人手検証日は更新されません。未解決事項は人手確認が必要です — [Verification Report](docs/verification.md) |
