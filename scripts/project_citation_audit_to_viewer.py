#!/usr/bin/env python3
"""Project research-hub citation_audit.{json,yml} to citations_viewer_mcp format.

Pure stdlib (with optional PyYAML only for .yml inputs). Read-only one-way
projection so `research-hub context verify-citations` remains the single source
of truth while Antigravity users can browse results in `citations_viewer_mcp`.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def _load_audit(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in {".yml", ".yaml"}:
        import yaml  # optional only for YAML input

        data = yaml.safe_load(text)
    else:
        data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("citation audit root must be a JSON/YAML object")
    return data


def project_audit(audit: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    """Convert citation_audit dict -> (extraction, verification, fact_check)."""
    manuscript = str(audit.get("manuscript") or audit.get("manuscript_path") or "")
    refs_in = audit.get("references") or audit.get("entries") or []
    claims_in = audit.get("claims") or audit.get("assessments") or []

    extraction = {
        "schema_version": "projected_extraction.v1",
        "source": "research-hub",
        "manuscriptPath": manuscript,
        "references": [
            {
                "id": str(r.get("key") or r.get("ref_key") or r.get("id") or f"ref_{i+1}"),
                "title": r.get("title") or "",
                "doi": r.get("doi") or "",
                "year": r.get("year"),
                "category": r.get("category") or r.get("role") or "unspecified",
                "cited_aspect": r.get("cited_aspect") or "",
            }
            for i, r in enumerate(refs_in)
            if isinstance(r, dict)
        ],
    }
    verification = {
        "schema_version": "projected_verification.v1",
        "source": "research-hub",
        "results": [
            {
                "id": str(r.get("key") or r.get("ref_key") or r.get("id") or f"ref_{i+1}"),
                "status": str(r.get("status") or r.get("verification_status") or "unknown"),
                "doi": r.get("doi") or "",
                "notes": r.get("notes") or "",
            }
            for i, r in enumerate(refs_in)
            if isinstance(r, dict)
        ],
    }
    fact_check = {
        "schema_version": "projected_fact_check.v1",
        "source": "research-hub",
        "claims": [
            {
                "claim_id": str(c.get("claim_id") or f"claim_{i+1}"),
                "ref_key": str(c.get("ref_key") or c.get("key") or ""),
                "verdict": str(c.get("verdict") or c.get("status") or "unverified"),
                "quote": str(c.get("quote") or ""),
                "section": str(c.get("manuscript_section") or c.get("section") or ""),
            }
            for i, c in enumerate(claims_in)
            if isinstance(c, dict)
        ],
    }
    return extraction, verification, fact_check


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", required=True, type=Path, help="Path to citation_audit.json or citation_audit.yml")
    ap.add_argument("--out-dir", required=True, type=Path, help="Output directory for viewer JSON files")
    args = ap.parse_args(argv)

    audit = _load_audit(args.input)
    extraction, verification, fact_check = project_audit(audit)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, payload in (
        ("extraction.json", extraction),
        ("verification.json", verification),
        ("fact_check.json", fact_check),
    ):
        (args.out_dir / name).write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "OK",
        "out_dir": str(args.out_dir),
        "references": len(extraction["references"]),
        "claims": len(fact_check["claims"]),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
