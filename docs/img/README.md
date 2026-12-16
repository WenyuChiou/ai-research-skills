# Image assets

Visual assets for the multilingual catalog READMEs, harness builder docs, and GitHub social preview.

## Files

| Filename | Used by | Notes |
|---|---|---|
| `readme-hero.{en,zh-TW,zh-CN,ja,ko}.png` | Top of each localized `README` | 8-stage monoline workflow hero + GitHub Octocat stamp (`1672×941`). |
| `pipeline-overview.png` (+ `.zh-TW`, `.zh-CN`, `.ja`, `.ko`) | Research Workflow section of each localized `README` | `@2x` QHD (`2560×1440`) unified Stages `1–8` + fused Cross-Stage Backbone + `MCP Bridge ⇄ Zotero \| Obsidian · NotebookLM` map covering all 18 core skills & 2 companion skills. |
| `logos/*.svg` | Header of all 5 localized `README` files | 9 official full-color HD vector SVG pill badges (`claude-code`, `codex`, `gemini`, `antigravity`, `cursor`, `zotero`, `obsidian`, `notebooklm`, `mit-license`). |
| `social-preview.png` | GitHub repo Settings → Social preview | Horizontal `1280×640` flagship banner in Deep Navy + Teal monoline style. Upload manually via GitHub Settings → General → Social preview. |
| `harness-architecture*.mmd/.svg/.png`, `hitl-state-machine*.mmd/.svg/.png` | [`for-agent-harness-builders.md`](../for-agent-harness-builders.md) + `.zh-TW.md` | Authoritative `.mmd` topology + standalone `.svg` + `@2x` `.png` renders. |
| `masters/*.html` | Builder diagram sources | Self-contained offline HTML + inline SVG masters (`diagram-design v2.6.259`) checked with `self_check.py --offline`. |
| `diagram-sources.sha256` | Diagram CI | Source hashes for Mermaid architecture and HITL state machine sources. |
| `image-2-assets.sha256` | Diagram CI | Hashes of all 15 reviewed CI-tracked PNG diagram and hero assets. |
| `image-2-generation.md` | Maintainers | Regeneration records, masters inventory, and SHA-256 verification ledger. |

## Style guide

- Warm off-white background (`#FAFBF9` / `#F8FAFC`), Deep Academic Navy (`#0B2742`), soft ice-blue (`#EFF6FF`), and Signature Research Teal (`#0F766E` / `#2DA89C`) monoline icons. Strictly zero rainbow/warning tones or AI clichés.
- Skill identifiers rendered cleanly with real catalog names (`research-hub`, `academic-writing-skills`, etc.).
- Every regenerated HTML+SVG master is validated via `self_check.py --offline`, visually inspected via rendered PNG, and recorded in [`image-2-assets.sha256`](image-2-assets.sha256).
