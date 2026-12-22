from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_layer1_contracts_and_routing as layer1  # noqa: E402
import project_citation_audit_to_viewer as projector  # noqa: E402


def test_layer1_contracts_and_60_prompt_routing():
    report = layer1.run_layer1(ROOT)
    assert report["contract_findings"] == [], report["contract_findings"]
    assert report["routing"]["total"] >= 60
    assert report["routing"]["top1_accuracy"] >= 0.90, report["routing"]["misses"]
    assert report["routing"]["external_write_misfires"] == 0, report["routing"]["misses"]


def test_project_citation_audit_to_viewer(tmp_path: Path):
    audit_p = tmp_path / "citation_audit.json"
    audit_p.write_text(json.dumps({
        "manuscript": "draft.md",
        "references": [{"key": "smith2020", "title": "Study", "doi": "10.1/x", "status": "verified"}],
        "claims": [{"claim_id": "C1", "ref_key": "smith2020", "verdict": "supported", "quote": "q"}],
    }), encoding="utf-8")
    out_dir = tmp_path / "out"
    assert projector.main(["--input", str(audit_p), "--out-dir", str(out_dir)]) == 0
    for name in ("extraction.json", "verification.json", "fact_check.json"):
        doc = json.loads((out_dir / name).read_text(encoding="utf-8"))
        assert doc["source"] == "research-hub"
