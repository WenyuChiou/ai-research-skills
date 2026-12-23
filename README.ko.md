<div align="center">

[English](README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[![AI Research Skills — 8단계 연구 워크플로우](docs/img/readme-hero.ko.png)](docs/pipeline.md)

</div>

# AI Research Skills

**대학원생, 박사후연구원 및 연구 지원 인력을 위한 오픈 `SKILL.md` 모듈 18개입니다.**

8단계 연구 워크플로우를 안내합니다. 로컬 작업 공간은 [Research Hub 실제 화면(미리보기 버전, 영문)](https://github.com/WenyuChiou/research-hub/blob/df47cbf03df758ed07a28458164d17dfafbc418b/README.md#workspace-preview)에서 확인하세요.

**코딩 및 CLI 에이전트**

<img src="docs/img/chips/chip-claude-code.svg" alt="Claude Code" height="28"> <img src="docs/img/chips/chip-codex.svg" alt="Codex" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28"> <img src="docs/img/chips/chip-antigravity.svg" alt="Antigravity" height="28"> <img src="docs/img/chips/chip-cursor.svg" alt="Cursor" height="28"> <img src="docs/img/chips/chip-openclaw.svg" alt="OpenClaw" height="28">

**개인 에이전트**

<img src="docs/img/chips/chip-claude-duet.svg" alt="Claude Duet" height="28"> <img src="docs/img/chips/chip-muse.svg" alt="Muse" height="28"> <img src="docs/img/chips/chip-grok-bot.svg" alt="Grok Bot" height="28"> <img src="docs/img/chips/chip-dots.svg" alt="dots" height="28">

**채팅 및 웹 앱**

<img src="docs/img/chips/chip-claude.svg" alt="Claude" height="28"> <img src="docs/img/chips/chip-chatgpt.svg" alt="ChatGPT" height="28"> <img src="docs/img/chips/chip-gemini.svg" alt="Gemini" height="28">

**문헌 및 노트**

<img src="docs/img/chips/chip-zotero.svg" alt="Zotero" height="28"> <img src="docs/img/chips/chip-obsidian.svg" alt="Obsidian" height="28"> <img src="docs/img/chips/chip-notebooklm.svg" alt="NotebookLM" height="28">

**워크스테이션·집필·심사**

<img src="docs/img/chips/chip-research-hub.svg" alt="Research Hub" height="28"> <img src="docs/img/chips/chip-academic-writing.svg" alt="Academic Writing" height="28"> <img src="docs/img/chips/chip-paper-review.svg" alt="Paper Review" height="28"> · <sub>[선택적 커넥터](docs/optional-connectors.md)</sub>

## 빠른 시작

공개 논문 초록 두 편을 A·B로 구분해 AI에 붙여 넣으면 설치 없이 바로 시도할 수 있습니다.

> 이 두 초록만 근거로 어떤 결론을 뒷받침하는지, 결과가 서로 다르거나 불확실한 부분은 무엇인지, 다음에 어느 절을 읽어야 하는지 최대 3개 항목으로 알려 주세요. 각 결과에 출처 A 또는 B를 표시하고 전문 확인이 필요한 부분을 밝혀 주세요.

[가상 논문 6편 문헌 선별 양식(영문)](docs/example-literature-review-deliverable.md)

<details>
<summary>오프라인 예제 두 개로 Research Hub 체험하기</summary>

[Python 3.10+ 가상 환경을 활성화](docs/setup-guide.md#hub-venv)하고 `python -m pip install -U research-hub-pipeline`을 실행한 뒤, `research-hub open --help`에 `--demo`와 `--root`가 있는지 확인하고 새 폴더를 지정하세요.

```bash
research-hub open --demo --root ./research-hub-demo
```

**reading and review outline**으로 끝나는 프로젝트를 열고 **Evidence**에서 미검증 주장을 확인하세요. `Ctrl+C`로 종료합니다.

</details>

<details>
<summary>스킬 설치 및 연동 설정(선택)</summary>

| 선택 옵션 | 명령어 | 참고 문서 |
|---|---|---|
| **Claude Code 마켓플레이스** (13/18) | `claude plugin marketplace add WenyuChiou/ai-research-skills` · `claude plugin install research-workspace@ai-research-skills` | [설치 가이드](docs/install.md) |
| **외부 서비스 연동(선택)** | [Python 3.10+ 가상 환경](docs/setup-guide.md#hub-venv) → `python -m pip install -U research-hub-pipeline` → `research-hub setup` (**Zotero** · **Obsidian** · **NotebookLM**) | [설정 가이드](docs/setup-guide.md) |

또는 감지된 모든 호스트에 스킬 18개를 일괄 배포하세요(Codex만 설치할 경우 `auto`를 `codex`로 변경: `--platform codex` 또는 `-Platform codex`).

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

## 연구 워크플로우

`.research/`와 `.paper/`는 프로젝트에 보관하세요. 원문이 각 주장을 뒷받침하는지는 직접 판단해야 합니다.

[파일 3개 예시(영문)](docs/examples.md#hub-file-check) (Hub 미리보기 버전 **Evidence → Import research files** 또는 예시의 CLI 검사).

<details>
<summary>8단계 로드맵 도식 보기(Skills·MCP·연동 도구)</summary>

[![AI Research Skills — 8단계 연구 로드맵 및 Skills·MCP·도구 전체 맵](docs/img/pipeline-overview.ko.png)](docs/pipeline.md)

</details>

## 작업별 스킬 가이드

| 단계 및 작업 | 스킬 | 역할 및 주요 산출물 |
|---|---|---|
| **탐색 및 선별** | `research-hub` · `paper-summarize` · `literature-triage-matrix` · `notebooklm-brief-verifier` | 다중 트랙 검색([Stage 1 기본 경로](docs/pipeline.md#1-discover-literature)), 7/5부 요약, [비교 매트릭스](docs/example-literature-review-deliverable.md) 및 NotebookLM 브리핑 검증 |
| **Zotero 관리** | `zotero-library-curator` · `zotero-skills` | 읽기 전용 중복·태그 감사 계획 후 승인 기반 CRUD 및 PDF 첨부(쓰기 전 `zotero.sqlite` + `storage/` 백업) |
| **주제 및 설계** | `gap-to-topic` · `research-design-helper` | 3관문 갭 평가([주제 평가서 (.docx)](docs/example-topic-dossier.docx)) 및 연구 설계 대화([설계서 (.md)](docs/example-design-brief.md)) |
| **검증 및 근거 고정** | `research-analysis-verifier` · `paper-memory-builder` | Stage 4–6 누수·통계·그림 검사 및 [`claims.yml`](docs/example-paper-memory-claims.yml) / [`figures.yml`](docs/example-paper-memory-figures.yml) 기록 |
| **집필·심사·발표** | `academic-writing-skills` · `paper-review` · [`research-talk-coach`](https://github.com/WenyuChiou/research-talk-coach) · [`technical-visual-explainer`](https://github.com/WenyuChiou/technical-visual-explainer) | 확장 개요, AI 투 제거, 읽기 전용 심사 메모, 연계 슬라이드 대본 및 출판용 도식·그래프 |
| **맥락 유지 및 제어** | `research-context-compressor` · `research-project-orienter` · `research-workflow-orchestrator` · `research-hub-multi-ai` · `codex-delegate` · `antigravity-delegate` | `.research/` 매니페스트, 8단계 승인 게이트 및 Codex / Antigravity CLI 위임 |

## 문서

| 영역 | 링크 |
|---|---|
| **워크플로우 및 예시** | [Pipeline](docs/pipeline.md) · [Examples](docs/examples.md) · [Checklist](docs/researcher-workflow-checklist.md) |
| **스킬 목록 및 설치** | [Skill Directory](docs/skill-directory.md) · [Which Tool?](docs/skill-directory.md#which-tool-for-which-task) · [Install Guide](docs/install.md) · [Setup Guide](docs/setup-guide.md) |
| **아키텍처 및 안전** | [Builders Guide](docs/for-agent-harness-builders.md) · [Runtime Contract](docs/runtime-contract.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) |
| **검증 범위** | 5개 플러그인·18개 스킬 수록 — [Verification Report](docs/verification.md) |
