"""Shared test fixtures."""

from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def offline_env(monkeypatch):
    """Default to offline so platform adapters don't make HTTP calls in tests."""
    monkeypatch.setenv("BOUNTY_NETWORK_OFFLINE", "1")


@pytest.fixture
def isolated_data(monkeypatch, tmp_path):
    """Redirect engine.ledger writes to a temp directory."""
    import engine.ledger as L
    new_data = tmp_path / "data"
    new_data.mkdir()
    monkeypatch.setattr(L, "DATA_DIR", new_data)
    monkeypatch.setattr(L, "LEDGER_PATH", new_data / "ledger.csv")
    return new_data


@pytest.fixture
def sample_bounty():
    from engine.models import Bounty
    return Bounty(
        platform="algora",
        platform_id="abc123",
        issue_url="https://github.com/example/repo/issues/42",
        repo_full_name="example/repo",
        title="Add CSV export to /reports endpoint",
        body="Should match acceptance criteria in design doc...",
        bounty_usd=200.0,
        language="Python",
        license_spdx="MIT",
        repo_stars=1500,
        issue_age_days=14,
        repo_last_commit_days=2,
        maintainer_median_review_latency_days=3.0,
        maintainer_merge_rate=0.78,
        has_ci=True,
        has_design_doc=True,
        has_tests=True,
        already_claimed=False,
        contributing_allows_ai=True,
        keywords=("good-first-issue", "help-wanted"),
    )
