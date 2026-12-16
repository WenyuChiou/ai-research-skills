# Diagram generation record (`image-generator` / Nano Banana + `diagram-design` v2.6.259)

Checked on: **2026-12-15**

This record covers:
- **11 README & Social Preview PNGs** (`readme-hero.{en,zh-TW,zh-CN,ja,ko}.png` @ `1672×941`, `pipeline-overview{,.zh-TW,.zh-CN,.ja,.ko}.png` @ `@2x` QHD `2560×1440`, `social-preview.png` @ `1280×640`) in the authentic warm off-white (`#FAFBF9`), Deep Navy (`#0B2742`), Signature Teal (`#0F766E`) 2D monoline style with `github.com/WenyuChiou/ai-research-skills` stamps and audited via GPT-6.3-Astra multimodal verification. `pipeline-overview*` is rendered via Playwright Chromium at `device_scale_factor=2` (`2560×1440`) combining `4×` SDF-smoothed authentic Teal monoline illustrations with `@2x` vector typography, a unified Stages `1–8` + fused Cross-Stage Backbone frame, single central `↑↓` connector, and `MCP Protocol Bridge ⇄ Zotero | Obsidian · NotebookLM` layer.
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

The previous reviewed pipeline image and
[`pipeline-overview-prompt.md`](pipeline-overview-prompt.md) were supplied as the
content contract. The generated output had to preserve all eight stages, every
skill chip, the four cross-cutting tools, the `17 / 12 / 4` counts, and the repo
URL. Stage 2 retained five chips and Stage 7 retained `paper-review`.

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
| `pipeline-overview.png` | 2560×1440 | `f7932aefe838bf0450081fdd7c0f19ef936ae92be9dc4fae928ef5917cd899f1` |
| `pipeline-overview.zh-TW.png` | 2560×1440 | `bb4a7d7ff7598690493098c7c3821d5a0ada64e43801199381fa9c348611162c` |
| `harness-architecture.png` | 1840×2120 | `8324c2cd48d86edb0acd0ca53c3bb78dcc22d0e638a315d131b10a21859e02d0` |
| `harness-architecture.zh-TW.png` | 1840×2120 | `be448bcffcdc9bd72701d31aca0c0aaa7db9114183980fa054cb69d29c01cb85` |
| `hitl-state-machine.png` | 2560×1720 | `1034bb4a670357808cac677378bcb0ebb27af2a9a3427b5c6ad75e5ec25d8f24` |
| `hitl-state-machine.zh-TW.png` | 2560×1720 | `ee9075da7f5b39c79ab1531120603fc9ccc42ba10fa61c860e6b9a67316c5903` |
| `social-preview.png` | 1280×640 | `97d8a7222ee68a697e3cce9f344f01ffbf4b92f473ea901203e270c63fb9bbd0` |
| `readme-hero.en.png` | 1672×941 | `4d6b0bc8c5dc4dfdf5bead260cc9652b7af90b1f055babcb1456c6118cc072f8` |
| `readme-hero.zh-TW.png` | 1672×941 | `a4cc84d74133afa5443c71b28b0ccc4e014cabc802fb920f7f975f40ffd1a0eb` |
| `readme-hero.zh-CN.png` | 1672×941 | `1136eb1b777917a04e8fd10a67f32f83805d98ca8d4098448083f1bc87cee590` |
| `readme-hero.ja.png` | 1672×941 | `884b9ec2ecedf53e997ccee4e325cbcb22009fff84fa711614645b216ab00ceb` |
| `readme-hero.ko.png` | 1672×941 | `6a31b691a7cb5279bf8db43e2d92fbc5201c82c9e2fb3846dac4dd00884e8c8c` |
| `pipeline-overview.zh-CN.png` | 2560×1440 | `02e9b16491c310790c845166c223cf962a82d21090edb25605d1cd49c5d6aae9` |
| `pipeline-overview.ja.png` | 2560×1440 | `7253130899cee5f812767e9b60eabaf396e0f378edaaf61b8553e69cb23160c1` |
| `pipeline-overview.ko.png` | 2560×1440 | `99a04e72932e7a983f767d4c21d4215e62b304b2b5425c03df6b4f2345a49a3e` |

The machine-readable CI copy for the six tracked core PNGs is [`image-2-assets.sha256`](image-2-assets.sha256).

## Source HTML masters and reproduction commands

All 4 builder HTML + inline SVG source masters live under [`masters/`](masters/) (`harness-architecture*`, `hitl-state-machine*`). The 11 Nano Banana README & Social assets were validated directly via `read_file` and GPT-6.3-Astra multimodal critique.

To validate, export standalone SVGs, and rasterize PNGs from these committed masters:

```bash
# 1. Verify all 7 offline HTML + inline SVG masters (requires cathrynlavery/diagram-design v2.6.259)
python ~/.agents/skills/diagram-design/scripts/self_check.py --offline docs/img/masters/*.html

# 2. Export standalone builder SVGs
for stem in harness-architecture harness-architecture.zh-TW hitl-state-machine hitl-state-machine.zh-TW; do
  python ~/.agents/skills/diagram-design/scripts/export_svg.py \
    "docs/img/masters/${stem}.html" "docs/img/${stem}.svg" --system-fonts
done

# 3. Rasterize the root <svg> of each master with Playwright Chromium
#    (@2x device_scale_factor for the 6 README PNGs; @1x for 1280x640 social-preview.png)
python -c "
from pathlib import Path
from playwright.sync_api import sync_playwright
masters = Path('docs/img/masters')
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, scale in [('pipeline-overview',2),('pipeline-overview.zh-TW',2),('harness-architecture',2),('harness-architecture.zh-TW',2),('hitl-state-machine',2),('hitl-state-machine.zh-TW',2),('social-preview',1)]:
        page = b.new_page(viewport={'width':1440,'height':1800}, device_scale_factor=scale)
        page.goto((masters / f'{name}.html').resolve().as_uri(), wait_until='load')
        page.evaluate('document.fonts.ready')
        page.locator('svg').first.screenshot(path=f'docs/img/{name}.png', omit_background=True)
        page.close()
    b.close()
"
```

## Regeneration checklist

1. Revalidate the 17-skill catalog and stage mappings.
2. Edit the corresponding HTML master(s) under `docs/img/masters/` while preserving the Mermaid `.mmd` / prompt contracts.
3. Run `self_check.py --offline` and reject any width-budget overflow, missing label, node, count, or edge.
4. Confirm Simplified Chinese absence (`软件`/`网络`/`数据`) and EN/zh-TW composition parity.
5. Re-export SVGs (`--system-fonts`) and rasterize PNGs, then inspect all outputs via image viewer.
6. Run `pytest tests/test_harness_contract.py` (and full `pytest -q`).
7. Update `image-2-assets.sha256` after visual review.
