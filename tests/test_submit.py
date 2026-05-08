"""Tests for engine.submit (PR-body construction + transparency)."""

from __future__ import annotations

from engine.submit import (
    CO_AUTHOR_TRAILER,
    commit_trailers,
    pr_body,
    validate_pr_body,
)


def test_pr_body_contains_all_required_sections(sample_bounty):
    body = pr_body(
        bounty=sample_bounty,
        summary="Adds CSV export endpoint.",
        acceptance_criteria=["Endpoint returns 200", "Headers row present"],
        test_plan="pytest tests/api/test_reports.py",
        rollback="Revert this PR.",
    )
    for required in ("## Summary", "## Acceptance criteria", "## Test plan", "## Rollback"):
        assert required in body
    assert "Authored by Google Jules" in body
    assert sample_bounty.issue_url in body


def test_pr_body_passes_validation(sample_bounty):
    body = pr_body(sample_bounty, "x", ["a"], "y", "z")
    assert validate_pr_body(body) == []


def test_validate_pr_body_catches_missing_disclosure():
    body = "## Summary\nx\n## Acceptance criteria\n## Test plan\n## Rollback\n"
    errors = validate_pr_body(body)
    assert any("disclosure" in e for e in errors)


def test_validate_pr_body_catches_missing_section():
    body = "## Summary\nx\nAuthored by Google Jules\n"
    errors = validate_pr_body(body)
    assert any("Acceptance criteria" in e for e in errors)


def test_commit_trailers_includes_jules():
    t = commit_trailers()
    assert CO_AUTHOR_TRAILER in t


def test_commit_trailers_appends_extras():
    t = commit_trailers(extra=["Signed-off-by: dunncarlin-bit <darrington@example>"])
    assert "Signed-off-by" in t
    assert CO_AUTHOR_TRAILER in t
