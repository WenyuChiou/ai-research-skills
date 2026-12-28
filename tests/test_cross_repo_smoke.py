"""Unit tests for scripts/check_cross_repo_smoke.py."""

from __future__ import annotations

import json
from pathlib import Path

from scripts import check_cross_repo_smoke as smoke

ROOT = Path(__file__).resolve().parents[1]


def test_shared_unsafe_path_vectors_all_rejected() -> None:
    doc = json.loads((ROOT / "tests/fixtures/unsafe_paths_vectors.json").read_text(encoding="utf-8"))
    for vec in doc["unsafe_paths"]:
        assert not smoke.is_safe_relative_path(vec), f"accepted unsafe vector: {vec!r}"
    assert smoke.is_safe_relative_path("data/train.csv")
    assert smoke.is_safe_relative_path(".research/analysis_audit.json")


def test_offline_cross_repo_smoke_passes() -> None:
    assert smoke.run_offline_checks() == []


def test_resolve_aws_manuscript_check_prefers_flat_and_falls_back_to_nested(tmp_path: Path) -> None:
    flat = tmp_path / ".agents" / "skills" / "academic-writing-skills" / "scripts" / "manuscript_check.py"
    nested = tmp_path / ".agents" / "skills" / "academic-writing-skills" / "skills" / "academic-writing-skills" / "scripts" / "manuscript_check.py"

    # Neither exists -> returns canonical flat candidate
    assert smoke._resolve_aws_manuscript_check(tmp_path) == flat

    # Only nested exists -> falls back to nested
    nested.parent.mkdir(parents=True, exist_ok=True)
    nested.write_text("# nested\n", encoding="utf-8")
    assert smoke._resolve_aws_manuscript_check(tmp_path) == nested

    # Both exist -> prefers canonical flat
    flat.parent.mkdir(parents=True, exist_ok=True)
    flat.write_text("# flat\n", encoding="utf-8")
    assert smoke._resolve_aws_manuscript_check(tmp_path) == flat
