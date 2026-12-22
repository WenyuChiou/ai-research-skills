# Optional Connectors & Zero-Lock-In Projection Architecture

Local core `ai-research-skills` workflows run offline with zero mandatory plugins, MCP servers, or cloud accounts (network access is only needed if you invoke optional online scholarly search such as OpenAlex/Crossref or cloud connectors). Optional host connectors accelerate discovery, structured extraction, interactive verification, and non-CLI collaboration through a **Capability Probe + One-Way Projection** pattern.

## Capability Probe States

Before invoking an optional connector, record one of `{available, untested, unavailable}` and fall back cleanly when absent:

| Abstract Capability | Optional Connector / Adapter | Stages | Zero-Lock-In Fallback |
|---|---|---|---|
| `deep_scholarly_search` | `undermind` MCP (`launch_deep_search`, `search_papers`, `lookup_references_by_metadata`, `ask_references`) | 1–2 | Host-native web/scholarly search or `research-hub` OpenAlex/Crossref |
| `structured_paper_decomp` | `scientific-literature`: `paper_processing` + `dataset_curator` + `curated_dataset_viewer` (standalone `uv run` CLI; viewer UI is Antigravity sidecar) | 2–4 | `pdf`/`xlsx` skills or `.research/literature_matrix.md` |
| `interactive_citation_ui` | `citations_viewer_mcp` (`load_audit` sidecar UI) **fed by `scripts/project_citation_audit_to_viewer.py`** | 7 | `.paper/citation_audit.md` or Hub UI |
| `shared_drive_sync` | `gdrive` CLI (`readonly` default; `mutate` requires `external_write` human gate) | 3, 8 | Local folder / Git / manual upload |
| `online_review_and_docs` | Official marketplace plugins: `Deep Review` (PDF margin comments/highlights) & `Google Docs` (`gdocs` snapshot export -> rebind) | 7–8 | Local `.docx` / `.tex` Track Changes |

## Strict Guardrails (No Lock-In, No Duplication)

1. **Single source of truth for citations:** Keep `research-hub context verify-citations` / `sync-citations` as the canonical citation engine across `.docx`/`.tex`/`.md`/`.bib`. Do **not** replace it with Antigravity-only `citation_checker` (which requires `ANTIGRAVITY_LS_ADDRESS` / `ANTIGRAVITY_CSRF_TOKEN`). Use `scripts/project_citation_audit_to_viewer.py` solely as a **one-way read-only projection** into `citations_viewer_mcp`.
2. **Sub-agent QA labeling:** Results from `undermind:ask_references` must be labeled `undermind_subagent_qa` and verified against primary passages before anchoring load-bearing claims.
3. **External-write gating:** Never run `gdrive mutate` or cloud uploads without explicit human gate approval (`external_write` / `release_authorization`).
4. **Skip low-ROI connections:** Do not wire generic frontend debugging plugins (`chrome-devtools-plugin`), narrow vertical biomedical endpoints (`openfda`, `clinical_trials`, `map_ncbi_taxonomy`, `map_uberon`), or `biorxiv` keyword sweeps into the default 18-skill router.
