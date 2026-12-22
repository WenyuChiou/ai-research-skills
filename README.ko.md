<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![AI Research Skills — 8단계 연구 워크플로우](docs/img/readme-hero.ko.png)](docs/pipeline.md)

# AI Research Skills

**대학원생, 박사후연구원 및 연구 지원 인력을 위한 오픈 `SKILL.md` 모듈 18개를 모은 카탈로그입니다.**

이 페이지의 그림은 연구 절차를 보여 줍니다. 별도로 설치하는 로컬 작업 공간은 [Research Hub 실제 화면(미리보기 버전, 영문)](https://github.com/WenyuChiou/research-hub/blob/d07b9a4f97cac0e708be366bcc1711df716443bb/README.md#workspace-preview)에서 확인하세요.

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

## 빠른 시작

공개 논문 초록 두 편을 A와 B로 구분해 AI 도우미에 붙여 넣으세요. 설치 없이 바로 시도할 수 있습니다.

> 이 두 초록만 근거로 어떤 결론을 뒷받침하는지, 결과가 서로 다르거나 불확실한 부분은 무엇인지, 다음에 어느 절을 읽어야 하는지 최대 3개 항목으로 알려 주세요. 각 결과에 출처 A 또는 B를 표시하고 전문 확인이 필요한 부분을 밝혀 주세요.

[가상 논문 6편으로 만든 문헌 선별 양식 보기(영문)](docs/example-literature-review-deliverable.md)

<details>
<summary>오프라인 예제 두 개로 Research Hub 체험하기</summary>

[Python 3.10 이상의 가상 환경을 활성화](docs/setup-guide.md#hub-venv)한 뒤 `python -m pip install -U research-hub-pipeline`을 실행하세요. `research-hub open --help`에 `--demo`와 `--root`가 있는지 확인하고 예제를 저장할 새 폴더를 지정하세요.

```bash
research-hub open --demo --root ./research-hub-demo
```

브라우저에서 제목이 **reading and review outline**으로 끝나는 프로젝트를 선택하세요. **Evidence**에서 출처가 두 개 연결되어 있지만 아직 검증되지 않은 주장을 찾아보세요. 외부 서비스 연동은 필요 없습니다. 터미널에서 `Ctrl+C`를 누르면 종료됩니다.

</details>

<details>
<summary>스킬 설치 및 연동 설정(선택)</summary>

설치 방법은 하나만 선택하세요. 아래 명령은 **감지된 모든 호스트**에 스킬 18개를 설치합니다. 호스트가 감지되지 않거나 Codex에만 설치하려면 `auto`를 `codex`로 바꾸세요(`--platform codex` 또는 `-Platform codex`).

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

| 선택 옵션 | 명령어 | 참고 문서 |
|---|---|---|
| **Claude Code 마켓플레이스** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [설치 가이드](docs/install.md) |
| **외부 서비스 연동(선택)** | [Python 3.10 이상 가상 환경 활성화](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup` (**Zotero** · **Obsidian** · **NotebookLM**) | [설정 가이드](docs/setup-guide.md) |

</details>

## 연구 워크플로우

`.research/`와 `.paper/`는 프로젝트에 보관하세요. 원문이 각 주장을 뒷받침하는지는 직접 판단해야 합니다.

[파일 3개를 사용한 예시(영문)](docs/examples.md#hub-file-check)로 연습해 보세요. Hub 미리보기 버전에서는 새 프로젝트에서 **Evidence → Import research files**를 선택하세요. 설치한 버전에 이 항목이 없으면 예시의 명령어를 사용하세요. 두 방법 모두 파일과 링크만 확인합니다.

[![AI Research Skills — 8단계 연구 로드맵 및 Skills·MCP·도구 전체 맵](docs/img/pipeline-overview.ko.png)](docs/pipeline.md)

## 작업별 스킬 가이드

| 연구 작업 | 스킬 | 주요 산출물 및 역할 |
|---|---|---|
| **문헌 탐색 및 선별** | `research-hub` · `paper-summarize` · `literature-triage-matrix` | 다중 트랙 검색([Stage 1 기본 경로](docs/pipeline.md#1-discover-literature)), 7/5부 구조화 요약 및 [비교 매트릭스](docs/example-literature-review-deliverable.md) |
| **AI 브리핑 팩트체크** | `notebooklm-brief-verifier` | NotebookLM 브리핑과 원본 PDF 번들을 대조해 누락 출처·근거 없는 주장 탐지 |
| **Zotero 감사 및 관리** | `zotero-library-curator` · `zotero-skills` | 읽기 전용 중복 DOI·태그 진단 계획 수립 후 승인 기반 CRUD 및 PDF 첨부 (쓰기 전 `zotero.sqlite` + `storage/` 백업 필수) |
| **논문·주제 갭 타당성 평가** | `gap-to-topic` | 미개척 여부·기여도·실현 가능성 3관문 검증 → [주제 평가서 (.docx)](docs/example-topic-dossier.docx) |
| **연구·실험 설계 대화** | `research-design-helper` | 구현 전 RQ → 메커니즘 → 검증 기준 → 리스크 점검 → [연구 설계서 (.md)](docs/example-design-brief.md) |
| **데이터·통계·그림 검증** | `research-analysis-verifier` | 집필 전 Stage 4–6 결정론적 게이트로 분할 누수·통계 범위·실행 이력·그림 수치 정합성 검사 |
| **주장 및 그림·수치 고정** | `paper-memory-builder` | [`claims.yml`](docs/example-paper-memory-claims.yml)과 [`figures.yml`](docs/example-paper-memory-figures.yml)에 근거를 기록하세요. 예시에서 C1은 제목만을 바탕으로 한 초안이고 C2–C5는 근거가 부족합니다. |
| **집필·윤문·리뷰 답변** | `academic-writing-skills` · `paper-review` | 확장 개요, 용어 일관성·AI 투 제거, 리뷰어 답변서 및 분야별 모의 심사 메모 |
| **세션 맥락 보존 및 재개** | `research-context-compressor` · `research-project-orienter` | `.research/` 매니페스트 작성으로 새 대화에서도 재스캔 없이 즉시 맥락 복원 |
| **공정 제어 및 멀티 AI 위임** | `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | 읽기 작업 자동화·승인 게이트 정지 및 Codex / Antigravity CLI로의 범위 제한 작업 위임 |
| **발표 슬라이드·도식·논문 그림** *(연계)* | [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 논문을 발표 슬라이드·대본, 4단계 하이브리드 아키텍처 도식(`SVG`/`PDF`/`.drawio`) 및 분야별 정량 그래프·표로 변환 |

## 문서 및 거버넌스

| 영역 | 요약 및 링크 |
|---|---|
| **워크플로우 및 예시** | 8단계 산출물 규격, 실전 예시 및 체크리스트 — [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **스킬 목록 및 설치** | 전체 스킬 디렉터리, 도구 선택 가이드, CLI 옵션 및 Zotero/Obsidian/NotebookLM 설정 — [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **아키텍처 및 안전 게이트** | Zotero 쓰기, 주장 확정 및 투고 전 인간 승인 필수 — [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **검증 범위 및 한계** | 5개 플러그인·18개 스킬 수록. 정적 스키마 검사는 라이브 호스트 동작을 증명하지 않으며, 월간 읽기 전용 점검은 인적 검증 날짜를 자동 갱신하지 않습니다. 미해결 항목은 사람 검토가 필요합니다 — [Verification Report](docs/verification.md) |
