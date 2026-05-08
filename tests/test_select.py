"""Tests for engine.select.

We monkeypatch all_adapters() to return canned bounty fixtures so the test
exercises filtering, sorting, and cooldowns without touching the network.
"""

from __future__ import annotations

import pytest

from engine import ledger as L
from engine import select as S
from engine.models import Bounty, LedgerEntry


def _b(repo="acme/api", bounty=300, **kw):
    return Bounty(
        platform="algora",
        platform_id=kw.get("id", "x"),
        issue_url=kw.get("url", f"https://github.com/{repo}/issues/{kw.get('id', '1')}"),
        repo_full_name=repo,
        title=kw.get("title", "Add feature"),
        body=kw.get("body", "Adds a small feature with clear acceptance criteria."),
        bounty_usd=bounty,
        language=kw.get("language", "Python"),
        license_spdx=kw.get("license_spdx", "MIT"),
        repo_stars=kw.get("stars", 800),
        issue_age_days=kw.get("age", 10),
        repo_last_commit_days=kw.get("last_commit", 2),
        maintainer_median_review_latency_days=kw.get("latency", 4.0),
        maintainer_merge_rate=kw.get("mrate", 0.7),
        has_ci=kw.get("has_ci", True),
        has_design_doc=kw.get("design", False),
        has_tests=kw.get("has_tests", True),
        already_claimed=kw.get("claimed", False),
        contributing_allows_ai=kw.get("allow_ai", True),
        keywords=kw.get("keywords", ()),
    )


class FakeAdapter:
    def __init__(self, items):
        self.items = items
    def fetch(self):
        return self.items


@pytest.fixture
def fake_adapters(monkeypatch):
    holder = {"items": []}
    def _get():
        return [FakeAdapter(holder["items"])]
    monkeypatch.setattr(S, "all_adapters", _get)
    return holder


def test_select_picks_highest_ev(isolated_data, fake_adapters):
    fake_adapters["items"] = [
        _b(repo="a/x", bounty=100, id="1"),
        _b(repo="b/y", bounty=500, id="2"),
        _b(repo="c/z", bounty=300, id="3"),
    ]
    picks = S.select(top_k=1)
    assert len(picks) == 1
    assert picks[0].bounty.repo_full_name == "b/y"


def test_select_skips_unfit_bounties(isolated_data, fake_adapters):
    fake_adapters["items"] = [
        _b(repo="bad/lang", bounty=500, id="1", language="C"),
        _b(repo="bad/license", bounty=500, id="2", license_spdx="GPL-3.0"),
        _b(repo="ok/repo", bounty=200, id="3"),
    ]
    picks = S.select(top_k=3)
    assert len(picks) == 1
    assert picks[0].bounty.repo_full_name == "ok/repo"


def test_select_returns_nothing_when_all_skipped(isolated_data, fake_adapters):
    fake_adapters["items"] = [_b(bounty=10, id="1")]  # below floor
    assert S.select() == []


def test_select_respects_top_k(isolated_data, fake_adapters):
    fake_adapters["items"] = [
        _b(repo=f"r{i}/x", bounty=200 + i*10, id=str(i)) for i in range(5)
    ]
    picks = S.select(top_k=3)
    assert len(picks) == 3


def test_select_caps_at_hard_ceiling(isolated_data, fake_adapters):
    fake_adapters["items"] = [
        _b(repo=f"r{i}/x", bounty=200 + i, id=str(i)) for i in range(10)
    ]
    picks = S.select(top_k=999)
    assert len(picks) <= S.HARD_DAILY_CEILING


def test_select_applies_repo_cooldown(isolated_data, fake_adapters, monkeypatch):
    # Pre-seed ledger with 3 recent submissions to the same repo
    for i in range(3):
        L.append(LedgerEntry(
            ts=LedgerEntry.now_iso(),
            platform="algora",
            issue_url=f"https://github.com/hot/repo/issues/{i}",
            repo_full_name="hot/repo",
            bounty_usd=200,
            status="submitted",
        ))
    fake_adapters["items"] = [
        _b(repo="hot/repo", bounty=500, id="new"),
        _b(repo="cool/repo", bounty=200, id="cool"),
    ]
    picks = S.select(top_k=2)
    repos = [p.bounty.repo_full_name for p in picks]
    assert "hot/repo" not in repos
    assert "cool/repo" in repos
