#!/usr/bin/env python3
"""Cross-repo closed-loop contract smoke checker (<10s).

Modes:
  default       Offline checks: shared unsafe path vectors, marketplace <-> manifest
                observation SHA-1 bindings, and catalog companion metadata.
  --installed   Live isolated temp-dir probe across installed `research-hub`,
                deployed `technical-visual-explainer`, and deployed
                `academic-writing-skills` (sets RESEARCH_HUB_NO_ZOTERO=1).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VECTORS_PATH = ROOT / "tests" / "fixtures" / "unsafe_paths_vectors.json"
MARKETPLACE_PATH = ROOT / ".claude-plugin" / "marketplace.json"
OBSERVATIONS_PATH = ROOT / "test-corpus" / "integration" / "manifest-observations.json"

_RESERVED_NAMES = frozenset(
    {"con", "prn", "aux", "nul"} | {f"{p}{i}" for p in ("com", "lpt") for i in range(1, 10)}
)


def is_safe_relative_path(rel: str) -> bool:
    """Reject traversal, absolute paths, backslashes, ADS, reserved names, trailing dots, and controls."""
    if not isinstance(rel, str) or not rel or "\\" in rel or "\x00" in rel or "\n" in rel or "\r" in rel:
        return False
    if rel.startswith("/") or re.match(r"^[A-Za-z]:", rel):
        return False
    for part in rel.split("/"):
        if part in {"", ".", ".."} or part.endswith(".") or ":" in part:
            return False
        if part.split(".", 1)[0].lower() in _RESERVED_NAMES:
            return False
    return True


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def run_offline_checks() -> list[str]:
    errors: list[str] = []
    if not VECTORS_PATH.is_file():
        return [f"missing vectors fixture: {VECTORS_PATH}"]
    vectors_doc = json.loads(VECTORS_PATH.read_text(encoding="utf-8"))
    unsafe = vectors_doc.get("unsafe_paths")
    if not isinstance(unsafe, list) or len(unsafe) < 10:
        errors.append("unsafe_paths_vectors.json must contain a non-trivial unsafe_paths list")
    else:
        for vec in unsafe:
            if is_safe_relative_path(vec):
                errors.append(f"unsafe path vector erroneously accepted: {vec!r}")
    for good in ("data/train.csv", ".research/analysis_audit.json", "figures/fig1.svg"):
        if not is_safe_relative_path(good):
            errors.append(f"valid path erroneously rejected: {good!r}")

    market = json.loads(MARKETPLACE_PATH.read_text(encoding="utf-8"))
    obs = json.loads(OBSERVATIONS_PATH.read_text(encoding="utf-8"))
    market_by_name = {p["name"]: p for p in market.get("plugins", [])}
    obs_by_name = {r["plugin"]["name"]: r for r in obs.get("observations", [])}
    for pname in ("research-workspace", "academic-writing-skills"):
        mp = market_by_name.get(pname)
        ob = obs_by_name.get(pname)
        if not mp or not ob:
            errors.append(f"missing marketplace or observation record for {pname}")
            continue
        if mp["version"] != ob["plugin"]["version"]:
            errors.append(f"version mismatch for {pname}: marketplace={mp['version']} vs obs={ob['plugin']['version']}")
        raw = ob["manifest_text"].encode("utf-8")
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
        if blob != ob["manifest_blob"]:
            errors.append(f"manifest blob mismatch for {pname}: computed={blob} vs recorded={ob['manifest_blob']}")
        parsed = json.loads(ob["manifest_text"])
        if parsed.get("version") != mp["version"]:
            errors.append(f"manifest_text version mismatch for {pname}: {parsed.get('version')} vs {mp['version']}")
    return errors


def _valid_svg() -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 504 200" width="504" height="200">'
        '<rect x="10" y="10" width="120" height="40" fill="#eef2f6"/>'
        '<text x="20" y="34" font-size="12">Smoke</text></svg>\n'
    )


def _resolve_aws_manuscript_check(home: Path) -> Path:
    """Prefer canonical flat deploy.ps1/deploy.sh path, falling back to nested repo clone."""
    candidates = (
        home / ".agents" / "skills" / "academic-writing-skills" / "scripts" / "manuscript_check.py",
        home / ".agents" / "skills" / "academic-writing-skills" / "skills" / "academic-writing-skills" / "scripts" / "manuscript_check.py",
    )
    return next((p for p in candidates if p.is_file()), candidates[0])


def run_installed_probe() -> list[str]:
    errors: list[str] = []
    home = Path.home()
    tve_script = home / ".agents" / "skills" / "technical-visual-explainer" / "scripts" / "audit_figures_manifest.py"
    aws_mc = _resolve_aws_manuscript_check(home)
    for label, path in (("TVE audit_figures_manifest.py", tve_script), ("AWS manuscript_check.py", aws_mc)):
        if not path.is_file():
            errors.append(f"missing deployed script for {label}: {path}")
    if errors:
        return errors

    env = dict(os.environ, RESEARCH_HUB_NO_ZOTERO="1", PYTHONUTF8="1")
    zotero_db = home / "Zotero" / "zotero.sqlite"
    z_before = (zotero_db.stat().st_mtime_ns, zotero_db.stat().st_size) if zotero_db.exists() else None

    with tempfile.TemporaryDirectory(prefix="ars_smoke_") as td:
        root = Path(td)
        (root / ".research" / "runs").mkdir(parents=True)
        (root / ".paper").mkdir()
        (root / "data").mkdir()
        (root / "raw").mkdir()
        (root / "results").mkdir()
        (root / "figures").mkdir()
        (root / ".research" / "project_manifest.yml").write_text("project:\n  id: smoke-proj\n", encoding="utf-8")
        (root / ".research" / "data_dictionary.yml").write_text("datasets:\n  - path: raw\n", encoding="utf-8")
        (root / ".research" / "experiment_matrix.yml").write_text(
            "experiments:\n  - id: exp1\n    status: completed\n    seed: 42\n    output_path: results/main.json\n",
            encoding="utf-8",
        )
        csv_p = root / "data" / "train.csv"
        csv_p.write_text("id,split,val\n1,train,0.5\n2,test,0.8\n", encoding="utf-8")
        raw_p = root / "raw" / "init.csv"
        raw_p.write_text("id,val\n1,0.5\n2,0.8\n", encoding="utf-8")
        res_p = root / "results" / "main.json"
        res_p.write_text(json.dumps({"n": 2, "metrics": {"auc": 0.9, "r2": 0.85}}), encoding="utf-8")
        (root / ".research" / "runs" / "run_01.json").write_text(
            json.dumps({
                "run_id": "run_01",
                "status": "completed",
                "inputs": [{"path": "data/train.csv", "sha256": _sha256(csv_p)}],
                "outputs": [{"path": "results/main.json", "sha256": _sha256(res_p)}],
            }),
            encoding="utf-8",
        )
        svg_p = root / "figures" / "fig1.svg"
        svg_p.write_text(_valid_svg(), encoding="utf-8")
        (root / ".paper" / "claims.yml").write_text("claims:\n  - id: C1\n    text: AUC=0.9\n    run_ids: [run_01]\n", encoding="utf-8")
        fig_yml = root / ".paper" / "figures.yml"
        fig_yml.write_text(
            f"figures:\n  - id: Fig1\n    file: figures/fig1.svg\n    supports_claims: [C1]\n    figure_sha256: {_sha256(svg_p)}\n    print_width_in: 7\n",
            encoding="utf-8",
        )
        ms_p = root / "manuscript.md"
        ms_p.write_text("# Smoke Test\n\nOur evaluation observed AUC of 0.9 on the holdout split. Figure 1 summarizes the workflow.\n", encoding="utf-8")
        state_p = root / "manuscript_state.json"
        state_p.write_text(
            json.dumps({
                "schema_version": "1.1",
                "project": {"id": "smoke-proj", "title": "Smoke", "archetype": "empirical"},
                "artifacts": [{"id": "main", "path": "manuscript.md", "role": "main_manuscript", "status": "ACTIVE", "required_for_release": True}],
                "authority_sources": [{"id": "s1", "kind": "verified_primary_evidence", "path_or_reference": "results/main.json", "scope": ["results"], "status": "VERIFIED", "last_verified": "2026-12-20"}],
                "contract": {"gap": "g", "task": "t", "outcomes": [], "questions": [{"id": "Q1", "text": "Does coupling improve AUC?", "lock": "SEMANTIC"}], "contribution": "c", "nonclaims": []},
                "semantic_locks": [],
                "terminology": [],
                "facts": [],
                "alignment": [{"question_id": "Q1", "method": "ABM", "evidence": "results/main.json", "result": "AUC=0.9", "interpretation": "gain", "limitation": "pilot", "contribution": "demo", "status": "VERIFIED"}],
                "dimensions": [],
                "decisions": [],
                "issues": [],
                "release": {"status": "WORKING", "candidate_artifact_ids": ["main"], "required_checks": []},
            }),
            encoding="utf-8",
        )

        ca = subprocess.run(["research-hub", "context", "check-analysis", "--project", str(root), "--write-report", ".research/analysis_audit.json", "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        if ca.returncode != 0:
            return [f"research-hub check-analysis failed (rc={ca.returncode}): {ca.stdout} {ca.stderr}"]
        ca_doc = json.loads(ca.stdout)
        if ca_doc.get("schema_version") != "analysis_verifier.v1" or ca_doc.get("verdict") != "PASS":
            errors.append(f"unexpected check-analysis payload: schema={ca_doc.get('schema_version')}, verdict={ca_doc.get('verdict')}")
        for req in ("project_id", "project_scopes", "inputs_manifest", "inputs_digest", "discovery"):
            if req not in ca_doc:
                errors.append(f"missing additive field {req} in check-analysis output")

        tve_ok = subprocess.run([sys.executable, str(tve_script), str(fig_yml), "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        if tve_ok.returncode != 0 or json.loads(tve_ok.stdout).get("status") != "PASS":
            errors.append(f"TVE valid manifest failed: rc={tve_ok.returncode} out={tve_ok.stdout}")

        tif_p = root / "figures" / "raw.tif"
        tif_p.write_bytes(b"II*\x00smoke")
        tif_yml = root / ".paper" / "tif_only.yml"
        tif_yml.write_text("figures:\n  - id: Tif1\n    file: figures/raw.tif\n", encoding="utf-8")
        tve_tif = subprocess.run([sys.executable, str(tve_script), str(tif_yml), "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        if tve_tif.returncode != 1 or json.loads(tve_tif.stdout).get("status") != "NO_CHECKS":
            errors.append(f"TVE unsupported .tif without hash did not return NO_CHECKS rc=1: rc={tve_tif.returncode} out={tve_tif.stdout}")

        aws_ok = subprocess.run([sys.executable, str(aws_mc), str(ms_p), "--stage", "submission", "--project-root", str(root), "--state", str(state_p), "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        if aws_ok.returncode != 0 or json.loads(aws_ok.stdout).get("metadata", {}).get("analysis_audit", {}).get("status") != "passed":
            errors.append(f"AWS valid check failed: rc={aws_ok.returncode} out={aws_ok.stdout}")

        orig_csv = csv_p.read_text(encoding="utf-8")
        csv_p.write_text(orig_csv + "3,test,0.9\n", encoding="utf-8")
        aws_stale = subprocess.run([sys.executable, str(aws_mc), str(ms_p), "--stage", "submission", "--project-root", str(root), "--state", str(state_p), "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        stale_codes = {b.get("code") for b in json.loads(aws_stale.stdout).get("blocking_findings", [])}
        if aws_stale.returncode != 1 or "ANALYSIS005" not in stale_codes:
            errors.append(f"AWS failed to block stale data with ANALYSIS005: rc={aws_stale.returncode} codes={stale_codes}")

        csv_p.write_text(orig_csv, encoding="utf-8")
        (root / "raw" / "added.csv").write_text("id,val\n3,0.9\n", encoding="utf-8")
        aws_new = subprocess.run([sys.executable, str(aws_mc), str(ms_p), "--stage", "submission", "--project-root", str(root), "--state", str(state_p), "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        new_codes = {b.get("code") for b in json.loads(aws_new.stdout).get("blocking_findings", [])}
        if aws_new.returncode != 1 or "ANALYSIS006" not in new_codes:
            errors.append(f"AWS failed to block new file in declared raw/ dir with ANALYSIS006: rc={aws_new.returncode} codes={new_codes}")

        # Phase 3 probes: audit_epistemic_diff.py + research-hub context revision-impact
        ep_script = aws_mc.parent / "audit_epistemic_diff.py"
        if ep_script.is_file():
            ep_p = subprocess.run([sys.executable, str(ep_script), "--before", "Floods were associated with relocation.", "--after", "Floods caused relocation.", "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=20)
            ep_codes = {f.get("code") for f in json.loads(ep_p.stdout).get("findings", [])} if ep_p.stdout.strip().startswith("{") else set()
            if ep_p.returncode != 1 or "EPIST001" not in ep_codes:
                errors.append(f"audit_epistemic_diff.py failed to catch EPIST001 causal escalation: rc={ep_p.returncode} codes={ep_codes}")
        else:
            errors.append(f"missing deployed audit_epistemic_diff.py at {ep_script}")

        ri_p = subprocess.run(["research-hub", "context", "revision-impact", "--project", str(root), "--json"], env=env, capture_output=True, text=True, encoding="utf-8", timeout=30)
        if ri_p.returncode != 0 or not ri_p.stdout.strip().startswith("{"):
            errors.append(f"research-hub revision-impact failed: rc={ri_p.returncode} out={ri_p.stdout} err={ri_p.stderr}")
        else:
            ri_doc = json.loads(ri_p.stdout)
            if ri_doc.get("schema_version") != "revision_impact.v1" or "raw/added.csv" not in ri_doc.get("added_untracked_inputs", []):
                errors.append(f"unexpected revision-impact payload: {ri_doc}")

    z_after = (zotero_db.stat().st_mtime_ns, zotero_db.stat().st_size) if zotero_db.exists() else None
    if z_before != z_after:
        errors.append("live Zotero sqlite mutated during smoke probe!")
    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--installed", action="store_true", help="Also run isolated temp-dir probe across installed/deployed tools.")
    args = ap.parse_args(argv)

    t0 = time.perf_counter()
    errors = run_offline_checks()
    if args.installed and not errors:
        errors.extend(run_installed_probe())
    elapsed = round(time.perf_counter() - t0, 2)
    if errors:
        print(f"RESULT: FAIL ({len(errors)} error(s)) in {elapsed}s")
        for err in errors:
            print(f"  - {err}")
        return 1
    mode = "offline+installed" if args.installed else "offline"
    print(f"RESULT: PASS ({mode}) in {elapsed}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
