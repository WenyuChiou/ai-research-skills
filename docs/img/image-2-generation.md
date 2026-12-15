# Diagram generation record (`diagram-design` v2.6.259)

Checked on: **2026-12-14**

This record covers the six README flowcharts and four builder SVGs (plus
`social-preview.png`) regenerated deterministically from HTML + inline SVG
masters using `cathrynlavery/diagram-design` (`v2.6.259`,
`scripts/self_check.py --offline`, `scripts/export_svg.py --system-fonts`,
and `@2x` Playwright Chromium rasterization), superseding the historical
2026-08-31 OpenAI Image 2.0 renders. It does not authorize unrelated API
experiments, scholarly live dogfood, or writes to Zotero, Obsidian, or
NotebookLM.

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
| `pipeline-overview.png` | 2160×2772 | `5e0be3951db99b614d0478aea274b05178dbf05accbca75f647606081c99f978` |
| `pipeline-overview.zh-TW.png` | 2160×2772 | `812af9631f554311a58b90b4975617b382f0f93b41c1d5dd7c633388805fcd8e` |
| `harness-architecture.png` | 1840×2120 | `8324c2cd48d86edb0acd0ca53c3bb78dcc22d0e638a315d131b10a21859e02d0` |
| `harness-architecture.zh-TW.png` | 1840×2120 | `be448bcffcdc9bd72701d31aca0c0aaa7db9114183980fa054cb69d29c01cb85` |
| `hitl-state-machine.png` | 2560×1720 | `1034bb4a670357808cac677378bcb0ebb27af2a9a3427b5c6ad75e5ec25d8f24` |
| `hitl-state-machine.zh-TW.png` | 2560×1720 | `ee9075da7f5b39c79ab1531120603fc9ccc42ba10fa61c860e6b9a67316c5903` |
| `social-preview.png` | 1280×640 | `b02f9b2f264f292215d2375073c47a35eefa6de93661b7205e4d7e03dffcbcb1` |

The machine-readable copy is [`image-2-assets.sha256`](image-2-assets.sha256).

## Source HTML masters and reproduction commands

All seven offline HTML + inline SVG source masters live under [`masters/`](masters/):

- `docs/img/masters/pipeline-overview.html`, `docs/img/masters/pipeline-overview.zh-TW.html`
- `docs/img/masters/harness-architecture.html`, `docs/img/masters/harness-architecture.zh-TW.html`
- `docs/img/masters/hitl-state-machine.html`, `docs/img/masters/hitl-state-machine.zh-TW.html`
- `docs/img/masters/social-preview.html`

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
