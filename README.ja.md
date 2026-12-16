<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8段階研究ワークフロー](docs/img/readme-hero.ja.png)](docs/pipeline.md)

# AI Research Skills

**AI を研究規範に沿う研究パートナーへ — 文献調査・ギャップ検証・研究設計から根拠に基づく執筆・査読対応まで支える 17 のオープン `SKILL.md` モジュール。**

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

[8 段階ロードマップ](docs/pipeline.md) · [全 17 スキル一覧](docs/skill-directory.md) · [導入ガイド](docs/install.md) · [出力サンプル](docs/examples.md)

</div>

---

## 1. ワンクリック導入

**ルート A** は 17 のオープン [`SKILL.md`](docs/install.md) を 30 秒で配備、**ルート B** はローカル UI と Zotero／Obsidian／NotebookLM 連携を含みます。

### Track A — 1 コマンドで全 17 スキルをデプロイ（環境自動検出）

```bash
# macOS / Linux / Git Bash: Git・Python・利用可能な AI 基盤を確認し 17 スキルを一括配置
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
bash ai-research-skills/scripts/deploy.sh --platform auto
```

```powershell
# Windows PowerShell: 環境診断のうえ検出された AI ディレクトリへ一括デプロイ
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
powershell -ExecutionPolicy Bypass -File .\ai-research-skills\scripts\deploy.ps1 -Platform auto
```

**Claude Code** のマーケットプレイスからも直接導入できます：

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
```

### Track B — ローカル UI と連携設定

```bash
pip install -U research-hub-pipeline
research-hub setup        # host・Zotero / Obsidian / NotebookLM
research-hub doctor       # Python・連携チェック
research-hub open --demo  # Reading Desk & マトリクス起動
```

<details>
<summary>📦 環境・MCP チェックリスト（クリックで展開）</summary>

| 項目 | 区分 | 役割 | 確認・案内 |
|---|---|---|---|
| **AI 基盤**（`Claude Code` · `Codex` · `Gemini` · `Antigravity` · `Cursor`） | 必須 | 17 の `SKILL.md` を実行 | `deploy.sh` / `deploy.ps1` で自動検出 |
| **Git · Python 3.10+** | Git / 任意 | スキル取得／`research-hub` CLI | `git --version` · `research-hub doctor` |
| **Zotero 7 · Obsidian · NotebookLM** | 任意 | 書誌・ノート・ブリーフ連携（**書込前に RDF バックアップ推奨**） | [setup-guide.md](docs/setup-guide.md) |
| **MCP（`research-hub-mcp` · `WebMCP`）** | 任意 | `install --mcp --platform <host>` でワークスペース連携 | [install.md](docs/install.md) |

</details>

**最初のプロンプト例：** *「これら 5 本の洪水エージェントモデル論文を手法・データ・主張・限界で比較し、研究ギャップを整理してください。」*

---

## 2. 研究ロードマップ

各ステージはプレーンテキストの YAML／Markdown で引き継がれ、端末や AI モデルを替えても文脈を失いません：

[![AI Research Skills — 8 ステージ研究ロードマップ＆Skills・MCP・ツール全体図](docs/img/pipeline-overview.ja.png)](docs/pipeline.md)

| 作業段階 | フェーズとスキル | 主な成果物 |
|---|---|---|
| **文献探索・比較** | **Phase 1 (1–2):** `research-hub` · `paper-summarize` · `literature-triage-matrix` · `gap-to-topic` | [Review (.docx)](docs/example-literature-review-deliverable.docx) · [Matrix (.md)](docs/example-literature-review-deliverable.md) · [Dossier (.docx)](docs/example-topic-dossier.docx) |
| **課題設定・文脈設計** | **Phase 2 (3a–3b):** `research-design-helper` · `research-context-compressor` · `research-project-orienter` | [Brief (.md)](docs/example-design-brief.md) · `.research/project_manifest.yml` |
| **構築・実験・可視化** | **Phase 3 (4–6):** `research-design-helper` · `codex-delegate` · `antigravity-delegate` | 実験計画と診断チャート |
| **執筆・根拠照合・査読** | **Phase 4 (7–8):** `paper-memory-builder` · `academic-writing-skills` · `paper-review` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |

---

## 3. 全 17 スキルと関連ツール

### 研究・執筆コア（11 スキル）

| タスク | スキル | 一言ガイド | 成果物例 |
|---|---|---|---|
| **文献探索と深掘り管理** | `research-hub` | マルチ検索（[Stage 1 原生手順](docs/pipeline.md#1-discover-literature)）・基礎と最新を分離 | [Review (.docx)](docs/example-literature-review-deliverable.docx) |
| **論文タイプ別精読** | `paper-summarize` | 実証（7 部）／理論（5 部）で構造要約 | 構造化ノート |
| **5〜30 論文の横断比較** | `literature-triage-matrix` | `手法 × データ × 主張 × 限界` 比較表を作成 | [Matrix (.md)](docs/example-literature-review-deliverable.md) |
| **NotebookLM ブリーフ検証** | `notebooklm-brief-verifier` | 原論文束と照合し見落とし・誤主張を検出 | 整合性レポート |
| **Zotero 監査（読取専用）** | `zotero-library-curator` | 重複 DOI やタグ欠落を変更なしで診断 | 整理計画案 |
| **Zotero 管理（読み書き）** | `zotero-skills` | 検索・一括タグ・重複統合・PDF 添付 | 更新済みライブラリ |
| **研究ギャップ妥当性評価** | `gap-to-topic` | 未解決性・新規性・実行可能性を 3 関門で査定 | [Dossier (.docx)](docs/example-topic-dossier.docx) · [`.gaps.yml`](docs/example-topic-dossier.gaps.yml) |
| **研究・実験設計対話** | `research-design-helper` | 実装前に RQ・機構・比較基準・リスクを整理 | [Brief (.md)](docs/example-design-brief.md) |
| **主張と図表根拠の固定** | `paper-memory-builder` | 根拠のない主張を `status: gap` に固定 | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |
| **執筆・推敲・査読返答** | `academic-writing-skills` | 構成案・用語一貫性・AI 臭除去・反論書 | 原稿・反論書 |
| **模擬ピアレビュー** | `paper-review` | 査読者視点の評価（SEM・LLM・水文学/洪水） | 査読メモ |

### 記憶・制御・マルチ AI（6 スキル）

| 用途 | スキル | 役割 |
|---|---|---|
| **プロジェクト記憶維持** | `research-context-compressor` | `.research/` マニフェスト生成で再走査を削減 |
| **新セッション即時把握** | `research-project-orienter` | `.research/` を読み込み現在地を簡潔に案内 |
| **8 段階の承認ゲート制御** | `research-workflow-orchestrator` | 読取工程を自動化し重要判断で停止 |
| **モデル適性別の役割分担** | `research-hub-multi-ai` | 推論と査読を主モデルに残し定型作業を配分 |
| **大規模実装・テスト生成** | `codex-delegate` | 複数ファイル実装・テストを Codex CLI へ委譲 |
| **境界明確な定型編集** | `antigravity-delegate` | 範囲限定の定型作業を Antigravity CLI へ委譲 |

### 関連プレゼン・図解・ワークステーション

| 用途 | ツール | 機能と導入 |
|---|---|---|
| **発表スライド＋原稿作成** | [**`research-talk-coach`**](https://github.com/WenyuChiou/research-talk-coach) | スライド設計・読み上げノート・Q&A 対策（独立リポ） |
| **機構・システム図解生成** | [**`technical-visual-explainer`**](https://github.com/WenyuChiou/technical-visual-explainer) | 全体から詳細までの因果技術図作成（独立リポ） |
| **ローカル文献ワークステーション** | [**`research-hub` Workstation**](https://github.com/WenyuChiou/research-hub) | SQLite ローカル UI（`pip install -U research-hub-pipeline`） |

---

## 4. 安全ゲート・ドキュメント

- **重要決定は研究者が承認：** Zotero 書込、ギャップ採択、主張確定、投稿確定は人間ゲートで停止（**書込前に Zotero RDF バックアップを推奨**）。

<details>
<summary>検証範囲とチェック境界（クリックで展開）</summary>

本カタログは 5 プラグイン・17 スキルを収録し、主に英語・中国語の水資源／ABM 研究ワークフローで実戦検証されています。静的スキーマ検査はライブホスト動作を保証せず、月次の読み取り専用チェックで人手検証日が自動更新されることもありません（[検証レポート](docs/verification.md)）。

</details>

| ドキュメント | リンク |
|---|---|
| ステージ入出力と実例 | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| スキル一覧と導入手順 | [Skill Directory](docs/skill-directory.md) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| アーキテクチャと検証報告 | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Verification Report](docs/verification.md) |

MIT License · 大学院生・ポスドク・研究支援スタッフ向けに公開。
