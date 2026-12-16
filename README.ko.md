<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8단계 연구 워크플로우](docs/img/readme-hero.ko.png)](docs/pipeline.md)

# AI Research Skills

**AI 어시스턴트를 학술 규범에 맞는 연구 파트너로 전환하세요 — 문헌 탐색과 갭 검증부터 근거 기반 집필·심사 대응까지 돕는 17개의 오픈 `SKILL.md` 모듈.**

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

[8단계 로드맵](docs/pipeline.md) · [전체 17개 스킬](docs/skill-directory.md) · [설치 가이드](docs/install.md) · [예시 산출물](docs/examples.md)

</div>

---

## 1. 원클릭 설치

**Track A**는 17개 오픈 [`SKILL.md`](docs/install.md)를 30초 만에 배포하며, **Track B**는 로컬 UI와 Zotero·Obsidian·NotebookLM 연동을 제공합니다.

### Track A — 단 한 줄로 전체 17개 스킬 배포 (환경 자동 감지)

```bash
# macOS / Linux / Git Bash: Git·Python·설치된 AI 도구를 점검하고 17개 스킬을 일괄 배포
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
bash ai-research-skills/scripts/deploy.sh --platform auto
```

```powershell
# Windows PowerShell: 환경 준비 상태를 점검하고 감지된 AI 디렉터리에 일괄 배포
git clone --depth 1 https://github.com/WenyuChiou/ai-research-skills.git
powershell -ExecutionPolicy Bypass -File .\ai-research-skills\scripts\deploy.ps1 -Platform auto
```

**Claude Code** 마켓플레이스로도 바로 설치할 수 있습니다:

```bash
claude plugin marketplace add WenyuChiou/ai-research-skills
claude plugin install research-workspace@ai-research-skills
```

### Track B — 로컬 워크스테이션 & 연동

```bash
pip install -U research-hub-pipeline
research-hub setup        # host + Zotero / Obsidian / NotebookLM
research-hub doctor       # Python 및 연동 점검
research-hub open --demo  # Reading Desk & 매트릭스 실행
```

<details>
<summary>📦 환경 및 MCP 체크리스트 (펼쳐 보기)</summary>

| 구성 요소 | 구분 | 역할 | 점검 / 안내 |
|---|---|---|---|
| **AI 플랫폼** (`Claude Code` · `Codex` · `Gemini` · `Antigravity` · `Cursor`) | 필수 | 17개 오픈 `SKILL.md` 실행 | `deploy.sh` / `deploy.ps1` 자동 감지 |
| **Git · Python 3.10+** | Git / 선택 | 스킬 클론 / `research-hub` CLI | `git --version` · `research-hub doctor` |
| **Zotero 7 · Obsidian · NotebookLM** | 선택 | 서지·볼트·브리핑 연동 (**쓰기 전 RDF 백업 필수**) | [setup-guide.md](docs/setup-guide.md) |
| **MCP (`research-hub-mcp` · `WebMCP`)** | 선택 | `install --mcp --platform <host>`로 워크스페이스 바인딩 | [install.md](docs/install.md) |

</details>

**첫 프롬프트 예시:** *"홍수 에이전트 모델링 논문 5편을 방법론·데이터·주장·한계 기준으로 비교하고, 미해결 연구 갭을 정리해 줘."*

---

## 2. 연구 수명주기 로드맵

각 단계는 일반 텍스트 YAML/Markdown 핸드오프를 남겨 세션이나 AI 모델을 바꿔도 맥락이 유지됩니다:

[![AI Research Skills — 8단계 연구 로드맵 및 Skills·MCP·도구 전체 맵](docs/img/pipeline-overview.ko.png)](docs/pipeline.md)

| 현재 단계 | 단계 및 핵심 스킬 | 대표 산출물 |
|---|---|---|
| **문헌 탐색 및 비교** | **Phase 1 (1–2):** `research-hub` · `paper-summarize` · `literature-triage-matrix` · `gap-to-topic` | [Review (.docx)](docs/example-literature-review-deliverable.docx) · [Matrix (.md)](docs/example-literature-review-deliverable.md) · [Dossier (.docx)](docs/example-topic-dossier.docx) |
| **연구 질문·맥락 정리** | **Phase 2 (3a–3b):** `research-design-helper` · `research-context-compressor` · `research-project-orienter` | [Brief (.md)](docs/example-design-brief.md) · `.research/project_manifest.yml` |
| **모델링·실험·차트** | **Phase 3 (4–6):** `research-design-helper` · `codex-delegate` · `antigravity-delegate` | 실험 매트릭스 및 진단 차트 |
| **집필·근거 대조·리뷰** | **Phase 4 (7–8):** `paper-memory-builder` · `academic-writing-skills` · `paper-review` | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |

---

## 3. 전체 17개 스킬 & 도구

### 핵심 연구·집필 (11개)

| 작업 | 스킬명 | 한 줄 요약 | 예시 |
|---|---|---|---|
| **문헌 탐색 및 깊이 추적** | `research-hub` | 다중 트랙 검색([Stage 1 기본 경로](docs/pipeline.md#1-discover-literature))·고전과 최신 분리 | [Review (.docx)](docs/example-literature-review-deliverable.docx) |
| **논문 유형별 정독 요약** | `paper-summarize` | 실증(7부)/이론(5부) 맞춤형 구조화 요약 | 구조화 노트 |
| **5–30편 논문 비교** | `literature-triage-matrix` | `방법 × 데이터 × 주장 × 한계` 매트릭스 생성 | [Matrix (.md)](docs/example-literature-review-deliverable.md) |
| **NotebookLM 팩트체크** | `notebooklm-brief-verifier` | AI 브리핑과 원본 번들 대조 및 누락 출처 탐지 | 검증 리포트 |
| **Zotero 감사 (읽기 전용)** | `zotero-library-curator` | 중복 DOI·누락 태그 진단(수정 없이 계획만 출력) | 읽기 전용 계획 |
| **Zotero 관리 (읽기/쓰기)** | `zotero-skills` | 검색·일괄 태그·중복 병합·안전한 PDF 첨부 | 정리된 라이브러리 |
| **논문·주제 갭 검증** | `gap-to-topic` | 열린 갭·실질 기여·수행 가능성 3관문 평가 | [Dossier (.docx)](docs/example-topic-dossier.docx) · [`.gaps.yml`](docs/example-topic-dossier.gaps.yml) |
| **연구 설계 및 방법론 대화** | `research-design-helper` | 코딩 전 반증 가능한 RQ·메커니즘·리스크 점검 | [Brief (.md)](docs/example-design-brief.md) |
| **주장과 그림·수치 연결** | `paper-memory-builder` | 근거 없는 주장은 `status: gap`으로 표시 | [`claims.yml`](docs/example-paper-memory-claims.yml) · [`figures.yml`](docs/example-paper-memory-figures.yml) |
| **집필·AI 투 제거·답변서** | `academic-writing-skills` | 확장 개요·용어 점검·자연스러운 윤문·리뷰 답변 | 원고·답변서 |
| **모의 피어 리뷰** | `paper-review` | 분야별 심사자 비평 (SEM·AI/LLM·수자원/홍수) | 리뷰 메모 |

### 기억·제어·멀티 AI (6개)

| 목적 | 스킬명 | 역할 |
|---|---|---|
| **세션 간 기억 유지** | `research-context-compressor` | `.research/` 매니페스트 작성으로 재스캔 방지 |
| **새 창 즉시 파악** | `research-project-orienter` | `.research/` 파일을 읽어 현재 진행 상태 요약 |
| **8단계 승인 게이트 제어** | `research-workflow-orchestrator` | 읽기 작업 자동화·중요 승인 게이트에서 정지 |
| **모델 강점별 라우팅** | `research-hub-multi-ai` | 고차원 추론·심사는 주 모델, 단순 작업은 CLI 배분 |
| **대규모 코드·테스트 작성** | `codex-delegate` | 다중 파일 구현·테스트를 Codex CLI에 위임 |
| **범위 제한 기계적 편집** | `antigravity-delegate` | 경계가 명확한 단순 편집을 Antigravity CLI에 위임 |

### 연관 발표·도식화·워크스테이션

| 요구 | 도구 | 기능 및 설치 |
|---|---|---|
| **발표 슬라이드 + 대본** | [**`research-talk-coach`**](https://github.com/WenyuChiou/research-talk-coach) | 슬라이드 구조, 발표 대본 노트 & Q&A 대비 (독립 저장소) |
| **시스템·메커니즘 도식화** | [**`technical-visual-explainer`**](https://github.com/WenyuChiou/technical-visual-explainer) | 개요부터 세부까지 고해상도 인과 다이어그램 제작 (독립 저장소) |
| **로컬 문헌 워크스테이션** | [**`research-hub` Workstation**](https://github.com/WenyuChiou/research-hub) | SQLite 로컬 뷰·근거 레이더 (`pip install -U research-hub-pipeline`) |

---

## 4. 안전 게이트 & 문서

- **중요 결정은 사용자가 승인:** Zotero 쓰기, 갭 채택, 주장 및 투고 확정은 인간 승인 게이트에서 정지 (**쓰기 전 Zotero RDF 백업 필수**).

<details>
<summary>검증 범위 및 자동화 점검 한계 (펼쳐 보기)</summary>

본 카탈로그는 5개 플러그인·17개 스킬을 수록하며 주로 영문·중문 수자원 및 ABM 연구 워크플로우에서 검증되었습니다. 정적 스키마·계약 검사는 라이브 호스트 동작을 증명하지 않으며, 월간 읽기 전용 상태 점검은 인적 검증 날짜를 자동 갱신하지 않습니다([검증 보고서](docs/verification.md)).

</details>

| 문서 | 링크 |
|---|---|
| 단계별 산출물과 예시 | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| 스킬 사전 및 설치 안내 | [Skill Directory](docs/skill-directory.md) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| 아키텍처 및 검증 보고 | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Verification Report](docs/verification.md) |

MIT License · 대학원생, 박사후연구원 및 연구 지원 인력을 위해 공개.
