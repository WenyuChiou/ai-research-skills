# Diagram generation record (`image-generator` / Nano Banana + `diagram-design` v2.6.259)

Checked on: **2026-12-16**

This record covers:
- **11 README & Social Preview PNGs** (`readme-hero.{en,zh-TW,zh-CN,ja,ko}.png` @ `1672×941`, `pipeline-overview{,.zh-TW,.zh-CN,.ja,.ko}.png` @ `@2x` QHD `2560×1440`, `social-preview.png` @ `1280×640`) in the authentic warm off-white (`#FAFBF9`), Deep Navy (`#0B2742`), Signature Teal (`#0F766E`) 2D monoline style with `github.com/WenyuChiou/ai-research-skills` stamps and audited via GPT-6.3-Astra multimodal verification. `pipeline-overview*` and the classic 2-column `social-preview.png` are rendered via Playwright Chromium combining `4×` SDF-smoothed authentic Teal monoline illustrations with DirectWrite vector typography (zero stage-card grid or deploy banner clutter on `social-preview.png`).
- **9 Official Full-Color Vector SVG Logo Badges** under `docs/img/logos/` (`claude-code`, `codex`, `gemini`, `antigravity`, `cursor`, `zotero`, `obsidian`, `notebooklm`, `mit-license`).
- **4 Builder Architecture & HITL PNGs + SVGs** (`harness-architecture*`, `hitl-state-machine*`) generated deterministically from HTML + inline SVG masters using `cathrynlavery/diagram-design` (`v2.6.259`, `scripts/self_check.py --offline`, `scripts/export_svg.py --system-fonts`).

## Visual system

- `cathrynlavery/diagram-design` `v2.6.259` HTML + inline SVG masters (`--offline` / `--system-fonts`).
- Opaque off-white/soft-blue canvas (`#F8FAFC` / `#FFFFFF` / `#EFF6FF`), navy `#0B2742`, teal `#2DA89C` / `#0F766E` / `#E8F7F5`.
- Crisp vector-like lines, rounded cards, restrained shadows, high-contrast type.
- Shared icon language and spacing across pipeline, architecture, and HITL views.
- No warning palette, AI-brain imagery, watermark, or invented product claim.
- English and zh-TW pairs preserve the same composition, hierarchy, node count,
  and edge direction. Skill identifiers and schema names remain untranslated.

## Content and topology contracts

### Pipeline overview

The rendered 5-locale `@2x` QHD (`2560×1440`) workflow roadmaps (`pipeline-overview{,.zh-TW,.zh-CN,.ja,.ko}.png`) display all eight stages in a clean 4×2 horizontal card layout (`18 Core Skills`), with crisp monoline icons and DirectWrite typography:

- **Stage 1:** `research-hub`, `paper-summarize`
- **Stage 2:** 2 core chips (`literature-triage-matrix`, `gap-to-topic`)
- **Stage 3:** `research-design-helper`
- **Stage 4:** companion badge `technical-visual-explainer`
- **Stage 5:** `codex-delegate`, `antigravity-delegate`
- **Stage 6:** `research-analysis-verifier`, `research-hub open`
- **Stage 7:** `paper-memory-builder`, `academic-writing-skills`
- **Stage 8:** `paper-review`, companion badge `research-talk-coach`
- **Bottom bands:** full-width **All-Stage Backbone (Stages 1–8): Memory, Routing & Automation** (`research-context-compressor`, `research-project-orienter`, `research-workflow-orchestrator`, `research-hub-multi-ai`) and **MCP Protocol Bridge** (`research-hub-mcp`, `zotero-skills`, `zotero-library-curator`, Obsidian, `notebooklm-brief-verifier`, WebMCP) with the repo stamp `github.com/WenyuChiou/ai-research-skills`.

[`pipeline-overview-prompt.md`](pipeline-overview-prompt.md) is preserved alongside as the historical vertical Image 2.0 prompt reference.

### Harness architecture

The authoritative Mermaid topology remains:

```text
Researcher -> research-hub workflow runtime
  -> Role agents -> ResearchEvidencePacket -> Deterministic validator
  -> Human gate
Human gate -- accept -> Truth stores -> Release artifact
Human gate -- decline / revise -> research-hub workflow runtime
Private host adapter -> agent-collab policy + checkpoint -> runtime
```

The semantic nodes remain grouped as the semantic research layer. The private
host adapter and optional public policy layer stay visibly outside the
research-domain runtime.

### HITL state machine

The reviewed terminal semantics are:

```text
Awaiting decision -- cancel -> Cancelled
Awaiting decision -- decline -> Declined
Awaiting release -- decline -> Declined
Awaiting release -- accepted authorization -> Completed
Recovery -- retry exhausted -> Blocked
Recovery -- reconcile / resume -> Running
```

`Cancelled`, `Declined`, and `Blocked` never become success. `Completed` is only
reachable through accepted release authorization.

## H3 dogfood findings

The pipeline pair passed the initial operator check, but independent review later
found an orange count marker and a missing safety-bearing `only` / `只處理` in
the Antigravity captions. Those outputs were rejected and corrected before
shipping. The architecture pair passed its first reviewed generations.

The first two English HITL drafts incorrectly routed release authorization and
recovery edges. A topology-first regeneration fixed those edges but introduced
a separate `Awaiting release -- decline` destination error. Long-distance arrow
rerouting remained unreliable, so the final accepted edit used a semantically
equivalent terminal-card and edge-label swap while preserving the reviewed
geometry. The zh-TW asset was then localized from that accepted English image.

This is the practical failure-mode lesson from H3: generated diagrams require a
deterministic topology contract and human semantic review; visual polish alone
is not acceptance evidence.

## Reviewed assets

| Asset | Dimensions | SHA-256 |
|---|---:|---|
| `pipeline-overview.png` | 2560×1440 | `cbe417cf707e44af4142fa85ca69bf42d4c6f06d097bf6aea740efd8c5608731` |
| `pipeline-overview.zh-TW.png` | 2560×1440 | `b8f06a06a461fdb95cef2cce549adbdd7765a6ee1f478c9bde997c34d863d85b` |
| `harness-architecture.png` | 1840×2120 | `8324c2cd48d86edb0acd0ca53c3bb78dcc22d0e638a315d131b10a21859e02d0` |
| `harness-architecture.zh-TW.png` | 1840×2120 | `be448bcffcdc9bd72701d31aca0c0aaa7db9114183980fa054cb69d29c01cb85` |
| `hitl-state-machine.png` | 2560×1720 | `1034bb4a670357808cac677378bcb0ebb27af2a9a3427b5c6ad75e5ec25d8f24` |
| `hitl-state-machine.zh-TW.png` | 2560×1720 | `ee9075da7f5b39c79ab1531120603fc9ccc42ba10fa61c860e6b9a67316c5903` |
| `social-preview.png` | 1280×640 | `9dd1ebed9366c4d757f1b013a25919dae09fe839adbec353b95f025dbfc8d61f` |
| `readme-hero.en.png` | 1672×941 | `4d6b0bc8c5dc4dfdf5bead260cc9652b7af90b1f055babcb1456c6118cc072f8` |
| `readme-hero.zh-TW.png` | 1672×941 | `a4cc84d74133afa5443c71b28b0ccc4e014cabc802fb920f7f975f40ffd1a0eb` |
| `readme-hero.zh-CN.png` | 1672×941 | `1136eb1b777917a04e8fd10a67f32f83805d98ca8d4098448083f1bc87cee590` |
| `readme-hero.ja.png` | 1672×941 | `884b9ec2ecedf53e997ccee4e325cbcb22009fff84fa711614645b216ab00ceb` |
| `readme-hero.ko.png` | 1672×941 | `6a31b691a7cb5279bf8db43e2d92fbc5201c82c9e2fb3846dac4dd00884e8c8c` |
| `pipeline-overview.zh-CN.png` | 2560×1440 | `60feed92cf976af2925e544348983e268c6717bdb9345b47ef97eafdf831fa2f` |
| `pipeline-overview.ja.png` | 2560×1440 | `5b4ccd019310a104a1ab2d7dc73ad449087ed8b2375b9c31b17967c581c3fbb5` |
| `pipeline-overview.ko.png` | 2560×1440 | `4313a556eefba75ae78e9f88adef6ababa0e0a459959b1ce2283071a25bac9ec` |

The machine-readable CI copy for all 15 reviewed PNGs (5 localized QHD roadmaps, 4 builder diagrams, `social-preview.png`, and 5 localized README hero posters) is [`image-2-assets.sha256`](image-2-assets.sha256).

## Source HTML masters and reproduction commands

All 4 builder HTML + inline SVG source masters live under [`masters/`](masters/) (`harness-architecture*`, `hitl-state-machine*`). The 5 Nano Banana Hero assets (`readme-hero.*.png`), 5 Playwright `@2x` QHD `pipeline-overview*` assets, and classic 2-column `social-preview.png` were validated directly via `read_file` and GPT-6.3-Astra multimodal critique.

To validate, export standalone SVGs, and rasterize PNGs from these committed masters:

```bash
# 1. Verify all 4 builder HTML + inline SVG masters (requires cathrynlavery/diagram-design v2.6.259)
python ~/.agents/skills/diagram-design/scripts/self_check.py --offline docs/img/masters/*.html

# 2. Export standalone builder SVGs
for stem in harness-architecture harness-architecture.zh-TW hitl-state-machine hitl-state-machine.zh-TW; do
  python ~/.agents/skills/diagram-design/scripts/export_svg.py \
    "docs/img/masters/${stem}.html" "docs/img/${stem}.svg" --system-fonts
done

# 3. Rasterize the root <svg> of each builder master with Playwright Chromium
#    (@2x device_scale_factor for the 4 builder PNGs)
python -c "
from pathlib import Path
from playwright.sync_api import sync_playwright
masters = Path('docs/img/masters')
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, scale in [('harness-architecture',2),('harness-architecture.zh-TW',2),('hitl-state-machine',2),('hitl-state-machine.zh-TW',2)]:
        page = b.new_page(viewport={'width':1440,'height':1800}, device_scale_factor=scale)
        page.goto((masters / f'{name}.html').resolve().as_uri(), wait_until='load')
        page.evaluate('document.fonts.ready')
        page.locator('svg').first.screenshot(path=f'docs/img/{name}.png', omit_background=True)
        page.close()
    b.close()
"
```

## Regeneration checklist

1. Revalidate the 18-skill catalog and stage mappings.
2. Edit the corresponding HTML master(s) under `docs/img/masters/` while preserving the Mermaid `.mmd` / prompt contracts.
3. Run `self_check.py --offline` and reject any width-budget overflow, missing label, node, count, or edge.
4. Confirm Simplified Chinese absence (`软件`/`网络`/`数据`) and EN/zh-TW composition parity.
5. Re-export SVGs (`--system-fonts`) and rasterize PNGs, then inspect all outputs via image viewer.
6. Run `pytest tests/test_harness_contract.py` (and full `pytest -q`).
7. Update `image-2-assets.sha256` after visual review.
