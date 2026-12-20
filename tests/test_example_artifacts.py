"""Validate the worked-example artifacts the catalog ships in docs/.

The catalog advertises producer↔consumer schema integrity as a differentiator,
but until 1.5.30 it never opened a single example artifact it shipped — which is
how a dangling `linked_claim: C6` (fixed in 1.5.29) reached users. These tests
close that silent-failure surface.
"""
from hashlib import sha256
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def _load(name):
    return yaml.safe_load((DOCS / name).read_text(encoding="utf-8"))


def _example_yaml_paths():
    # glob("example-*.yml") already covers the *.gaps.yml files (they end in .yml)
    return sorted(DOCS.glob("example-*.yml"))


def test_all_example_yaml_parses():
    paths = _example_yaml_paths()
    assert paths, "no example-*.yml artifacts found in docs/"
    for p in paths:
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
        assert data is not None, f"{p.name} parsed to None"


def _unresolved_linked_claims(gaps_data, claim_ids):
    """Return [(gap_id, linked_claim), ...] for every non-null linked_claim that
    does not resolve to a known claim id. Null links are honest (no companion
    claims file) and are skipped."""
    bad = []
    for gap in gaps_data.get("gaps", []):
        lc = gap.get("linked_claim")
        if lc is not None and lc not in claim_ids:
            bad.append((gap.get("id"), lc))
    return bad


def test_linked_claims_resolve_or_null():
    """Claim IDs are local to one manuscript. Neither shipped gaps file has
    a companion manuscript. In particular, HydroLLM's C5 cannot be reused
    by the synthetic cognitive-bias example just because the ID exists."""
    for gaps_path in sorted(DOCS.glob("example-*.gaps.yml")):
        data = _load(gaps_path.name)
        assert data["gaps"] and all("linked_claim" in gap for gap in data["gaps"])
        bad = _unresolved_linked_claims(data, set())
        assert not bad, f"{gaps_path.name}: linked claims without a companion: {bad}"


def test_literature_review_gap_evidence_matches_both_word_exports():
    data = _load("example-literature-review-deliverable.gaps.yml")
    assert data["synthetic"] and data["corpus_size"] == 6
    assert data["evidence_grade"] == "screening-grade-triage"
    assert [gap["id"] for gap in data["gaps"]] == [f"G{i}" for i in range(1, 7)]

    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    for locale, scope in (("", "six abstracts"), (".zh-TW", "六篇摘要")):
        stem = DOCS / (data["deliverable"] + locale)
        md = Path(f"{stem}.md").read_text(encoding="utf-8")
        rows = [
            [cell.strip().strip("*") for cell in line.split("|")[1:-1]]
            for line in md.splitlines() if line.startswith("| **[G")
        ]
        assert [row[0] for row in rows] == [f"[{gap['id']}]" for gap in data["gaps"]]
        for row, gap in zip(rows, data["gaps"]):
            assert re.findall(r"S[0-9]+", row[2]) == re.findall(r"S[0-9]+", gap["evidence"])
        if not locale:
            assert [row[1:] for row in rows] == [
                [g["statement"], g["evidence"], g["closes_via"]] for g in data["gaps"]
            ]
        with ZipFile(f"{stem}.docx") as archive:
            body = ET.fromstring(archive.read("word/document.xml"))

        def text(node):
            return "".join(part.text or "" for part in node.iter(w + "t"))

        word_rows = [[text(c) for c in row.findall(w + "tc")] for row in body.iter(w + "tr")]
        assert [r for r in word_rows if r[0].startswith("[G")] == rows
        word = text(body)
        for question in data["open_questions"]:
            prefix = f"- **{question['id']}:** "
            question_text = next(line[len(prefix):] for line in md.splitlines() if line.startswith(prefix))
            assert question_text in word
            if not locale:
                assert question_text == question["text"]
        for document in (md, word):
            assert scope in document and "linked_claim: null" in document
            assert not re.search(r"(?<![A-Za-z0-9])C[0-9]+(?![A-Za-z0-9])", document), stem


def test_unresolved_linked_claims_both_branches():
    """The shipped fixtures are all-null, so exercise the resolver's positive AND
    negative branches on synthetic data — guarding the logic itself, not the
    current fixtures (which would re-introduce the O1 cross-link if linked)."""
    ids = {"C1", "C2"}
    assert _unresolved_linked_claims({"gaps": [{"id": "G1", "linked_claim": "C1"}]}, ids) == []
    assert _unresolved_linked_claims({"gaps": [{"id": "G1", "linked_claim": "C9"}]}, ids) == [("G1", "C9")]
    assert _unresolved_linked_claims({"gaps": [{"id": "G1", "linked_claim": None}]}, ids) == []


def _unpaired_links(claims, figures):
    from_claims = {(c["id"], fid) for c in claims for fid in c["figure_or_table"]}
    from_figures = {(cid, f["id"]) for f in figures for cid in f["supports_claims"]}
    return from_claims ^ from_figures


def test_figure_claim_links_in_both_directions():
    claims = _load("example-paper-memory-claims.yml")["claims"]
    figures = _load("example-paper-memory-figures.yml")["figures"]
    assert not _unpaired_links(claims, figures)


def test_reciprocity_rejects_either_missing_side():
    claims = [{"id": "C1", "figure_or_table": ["Fig1"]}]
    figures = [{"id": "Fig1", "supports_claims": ["C1"]}]
    assert not _unpaired_links(claims, figures)
    assert _unpaired_links(claims, []) == {("C1", "Fig1")}
    assert _unpaired_links([], figures) == {("C1", "Fig1")}


def test_paper_memory_uses_only_available_evidence():
    data = _load("example-paper-memory-claims.yml")
    assert not _claims_anti_leakage_violations(data)
    claims = data["claims"]
    for claim in claims:
        for artifact in claim["evidence_artifacts"]:
            path = (DOCS / artifact).resolve()
            assert path.is_relative_to(DOCS) and path.is_file() and path.stat().st_size
    # Only the catalog title is available. No paper or figures are bundled.
    assert claims[0]["status"] == "draft"
    assert claims[0]["evidence_artifacts"] == ["example-topic-dossier.bib"]
    bib = (DOCS / "example-topic-dossier.bib").read_text(encoding="utf-8")
    assert "@article{kizilkaya2025hydrollm," in bib and "Toward HydroLLM:" in bib
    assert len(claims) == 5 and all(c["status"] == "gap" for c in claims[1:])
    assert not _load("example-paper-memory-figures.yml")["figures"]


def test_hydrollm_claim_pins_the_bibliography_bytes(tmp_path):
    c1 = _load("example-paper-memory-claims.yml")["claims"][0]
    source = DOCS / "example-topic-dossier.bib"
    raw = source.read_bytes()
    assert c1["id"] == "C1"
    assert c1.get("artifact_digests") == {source.name: sha256(raw).hexdigest()}

    # Preserve both the filename and the article key while changing the title.
    changed = tmp_path / source.name
    changed.write_bytes(raw.replace(b"Toward HydroLLM:", b"Different study:", 1))
    assert sha256(changed.read_bytes()).hexdigest() != c1["artifact_digests"][changed.name]


def test_topic_dossier_gaps_have_verdict_and_consumer():
    """The topic-dossier gaps file is the Stage 2 → 3a handoff: it must name its
    downstream_consumer and every gap must carry a non-empty verdict."""
    data = _load("example-topic-dossier.gaps.yml")
    assert data.get("downstream_consumer"), (
        "example-topic-dossier.gaps.yml missing top-level downstream_consumer "
        "(the Stage 3a reader contract)"
    )
    for gap in data.get("gaps", []):
        assert gap.get("verdict"), f"gap {gap.get('id')} missing a verdict"


def _claims_anti_leakage_violations(claims_data):
    """Return violation tuples for active claims lacking evidence_artifacts.

    Any non-rejected claim with empty or absent `evidence_artifacts` must use
    `status: "gap"` and carry a non-empty, non-whitespace `gap_reason`.
    """
    violations = []
    for claim in claims_data.get("claims", []):
        cid = claim.get("id")
        status = claim.get("status")
        evidence = claim.get("evidence_artifacts")
        gap_reason = claim.get("gap_reason")
        if not evidence and status != "rejected":
            if status != "gap" or not isinstance(gap_reason, str) or not gap_reason.strip():
                violations.append((cid, status, gap_reason))
    return violations


def test_corpus_claims_enforce_empty_evidence_anti_leakage():
    """Guard repaired corpus claims (e.g. lim-2025/claims.yml) against status regressions."""
    corpus_claims = sorted((ROOT / "test-corpus").rglob("claims.yml"))
    assert corpus_claims, "expected at least one corpus claims.yml fixture"
    for path in corpus_claims:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        violations = _claims_anti_leakage_violations(data)
        assert not violations, f"{path.relative_to(ROOT)} anti-leakage violations: {violations}"


def test_claims_anti_leakage_rejects_old_lim_2025_invalid_statuses():
    """Negative regression cases mirroring the pre-repair lim-2025 violations."""
    assert _claims_anti_leakage_violations(
        {"claims": [{"id": "C1", "evidence_artifacts": [], "status": "supported"}]}
    ) == [("C1", "supported", None)]
    assert _claims_anti_leakage_violations(
        {"claims": [{"id": "C5", "evidence_artifacts": [], "status": "draft"}]}
    ) == [("C5", "draft", None)]
    assert _claims_anti_leakage_violations(
        {"claims": [{"id": "C2", "evidence_artifacts": [], "status": "gap", "gap_reason": "   "}]}
    ) == [("C2", "gap", "   ")]
    assert _claims_anti_leakage_violations(
        {"claims": [{"id": "C3", "evidence_artifacts": [], "status": "rejected"}]}
    ) == []


def test_hub_handoff_example_identifies_the_same_three_inputs_and_expected_result():
    for guide, start, end, expected in (
        ("examples.md", "Import research files", "Confirm import", "4 gaps"),
        ("examples.zh-TW.md", "匯入研究檔案", "確認匯入", "4 個缺口"),
    ):
        text = (DOCS / guide).read_text(encoding="utf-8")
        assert start in text and end in text and expected in text
        selection = text.split(start, 1)[1].split(end, 1)[0]
        for name in ("example-paper-memory-claims.yml", "example-paper-memory-figures.yml",
                     "example-topic-dossier.bib"):
            assert name in selection and (DOCS / name).is_file()
