"""Tests for engine.score."""

from __future__ import annotations

from dataclasses import replace

from engine.models import Bounty
from engine.score import (
    compute_ev,
    estimate_effort,
    estimate_p_merge,
    find_skip_reasons,
)


def test_compute_ev_strong_bounty(sample_bounty):
    s = compute_ev(sample_bounty)
    assert s.is_takeable
    assert s.ev > 0
    assert 0 < s.p_merge < 1
    assert 0 < s.hours_estimate <= 4


def test_compute_ev_low_bounty_skipped(sample_bounty):
    b = replace(sample_bounty, bounty_usd=20)
    s = compute_ev(b)
    assert not s.is_takeable
    assert any(r.startswith("bounty<") for r in s.skip_reasons)
    assert s.ev == 0.0


def test_compute_ev_unsupported_language_skipped(sample_bounty):
    b = replace(sample_bounty, language="C++")
    s = compute_ev(b)
    assert not s.is_takeable
    assert any(r.startswith("lang:") for r in s.skip_reasons)


def test_compute_ev_copyleft_skipped(sample_bounty):
    b = replace(sample_bounty, license_spdx="GPL-3.0")
    s = compute_ev(b)
    assert not s.is_takeable
    assert any(r.startswith("license:") for r in s.skip_reasons)


def test_compute_ev_ai_banned_skipped(sample_bounty):
    b = replace(sample_bounty, contributing_allows_ai=False)
    s = compute_ev(b)
    assert "ai-banned" in s.skip_reasons


def test_compute_ev_no_ci_skipped(sample_bounty):
    b = replace(sample_bounty, has_ci=False)
    s = compute_ev(b)
    assert "no-ci" in s.skip_reasons


def test_compute_ev_already_claimed_skipped(sample_bounty):
    b = replace(sample_bounty, already_claimed=True)
    s = compute_ev(b)
    assert "claimed" in s.skip_reasons


def test_compute_ev_stale_repo_skipped(sample_bounty):
    b = replace(sample_bounty, repo_last_commit_days=120)
    s = compute_ev(b)
    assert "stale-repo" in s.skip_reasons


def test_compute_ev_rotted_issue_skipped(sample_bounty):
    b = replace(sample_bounty, issue_age_days=200)
    s = compute_ev(b)
    assert "issue-rotted" in s.skip_reasons


def test_compute_ev_long_effort_skipped(sample_bounty):
    # Massive issue body referencing many files + 'rewrite' keyword
    body = "Please rewrite " + " ".join(f"src/file_{i}.py" for i in range(20))
    b = replace(sample_bounty, body=body, has_design_doc=False)
    s = compute_ev(b)
    assert any(r.startswith("hours>") for r in s.skip_reasons)


def test_estimate_effort_design_doc_lowers_estimate(sample_bounty):
    no_doc = replace(sample_bounty, has_design_doc=False)
    with_doc = replace(sample_bounty, has_design_doc=True)
    assert estimate_effort(with_doc) <= estimate_effort(no_doc)


def test_estimate_effort_floor():
    """Even minimal issues take at least 0.5h."""
    minimal = Bounty(
        platform="algora", platform_id="x", issue_url="x",
        repo_full_name="a/b", title="typo", body="",
        bounty_usd=100, language="Python", license_spdx="MIT",
        repo_stars=10, issue_age_days=1, repo_last_commit_days=1,
        maintainer_median_review_latency_days=1, maintainer_merge_rate=0.9,
        has_ci=True, has_design_doc=False, has_tests=True,
        already_claimed=False, contributing_allows_ai=True,
    )
    assert estimate_effort(minimal) >= 0.5


def test_p_merge_increases_with_maintainer_history(sample_bounty):
    bad = replace(sample_bounty, maintainer_merge_rate=0.1)
    good = replace(sample_bounty, maintainer_merge_rate=0.9)
    assert estimate_p_merge(good) > estimate_p_merge(bad)


def test_p_merge_decreases_with_old_issue(sample_bounty):
    fresh = replace(sample_bounty, issue_age_days=5)
    rotted = replace(sample_bounty, issue_age_days=170)
    assert estimate_p_merge(fresh) > estimate_p_merge(rotted)


def test_p_merge_drops_for_ai_banned_repo(sample_bounty):
    allowed = replace(sample_bounty, contributing_allows_ai=True)
    banned = replace(sample_bounty, contributing_allows_ai=False)
    assert estimate_p_merge(allowed) > estimate_p_merge(banned)


def test_p_merge_within_unit_interval(sample_bounty):
    p = estimate_p_merge(sample_bounty)
    assert 0.0 <= p <= 1.0


def test_ev_orders_correctly_when_takeable(sample_bounty):
    """Higher bounty + same effort + same p_merge → higher EV."""
    a = replace(sample_bounty, bounty_usd=100)
    b = replace(sample_bounty, bounty_usd=500)
    assert compute_ev(b).ev > compute_ev(a).ev


def test_find_skip_reasons_returns_empty_for_clean(sample_bounty):
    assert find_skip_reasons(sample_bounty, hours=2.0) == []
