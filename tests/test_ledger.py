"""Tests for engine.ledger."""

from __future__ import annotations

import csv
import datetime as dt

from engine import ledger as L
from engine.models import UTC, LedgerEntry


def _entry(issue, status, ts=None, **kw):
    return LedgerEntry(
        ts=ts or LedgerEntry.now_iso(),
        platform="algora",
        issue_url=issue,
        repo_full_name=kw.get("repo", "owner/repo"),
        bounty_usd=kw.get("bounty", 100.0),
        status=status,
        pr_url=kw.get("pr_url"),
        payout_usd=kw.get("payout"),
        notes=kw.get("notes", ""),
    )


def test_append_creates_file_with_header(isolated_data):
    L.append(_entry("https://x/1", "claimed"))
    assert L.LEDGER_PATH.exists()
    with L.LEDGER_PATH.open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1
    assert set(rows[0].keys()) >= {"ts", "issue_url", "status", "payout_usd"}


def test_latest_status_per_issue_picks_most_recent(isolated_data):
    L.append(_entry("https://x/1", "claimed",   ts="2026-05-01T12:00:00+00:00"))
    L.append(_entry("https://x/1", "submitted", ts="2026-05-02T12:00:00+00:00"))
    L.append(_entry("https://x/1", "merged",    ts="2026-05-03T12:00:00+00:00", payout=150))
    latest = L.latest_status_per_issue()
    assert latest["https://x/1"]["status"] == "merged"


def test_total_revenue(isolated_data):
    L.append(_entry("https://x/1", "merged", payout=200))
    L.append(_entry("https://x/2", "merged", payout=350))
    L.append(_entry("https://x/3", "rejected"))
    assert abs(L.total_revenue() - 550.0) < 1e-6


def test_repos_in_cooldown_triggers_at_threshold(isolated_data):
    now = dt.datetime.now(UTC)
    def iso(d):
        return (now - dt.timedelta(days=d)).isoformat(timespec="seconds")
    for i in range(3):
        L.append(_entry(f"https://x/{i}", "submitted", ts=iso(1), repo="hot/repo"))
    cooled = L.repos_in_cooldown(max_prs=3, window_days=7)
    assert "hot/repo" in cooled


def test_repos_in_cooldown_ignores_old_entries(isolated_data):
    iso_old = (dt.datetime.now(UTC) - dt.timedelta(days=14)).isoformat(timespec="seconds")
    for i in range(3):
        L.append(_entry(f"https://x/{i}", "submitted", ts=iso_old, repo="old/repo"))
    cooled = L.repos_in_cooldown(max_prs=3, window_days=7)
    assert "old/repo" not in cooled


def test_rolling_merge_rate_returns_none_when_too_few(isolated_data):
    L.append(_entry("https://x/1", "merged", payout=100))
    assert L.rolling_merge_rate(30) is None


def test_rolling_merge_rate_computes_correctly(isolated_data):
    for i in range(8):
        L.append(_entry(f"https://x/m{i}", "merged", payout=100))
    for i in range(2):
        L.append(_entry(f"https://x/r{i}", "rejected"))
    rate = L.rolling_merge_rate(30)
    assert rate is not None
    assert abs(rate - 0.8) < 1e-6


def test_failed_attempts_ratio_basic(isolated_data):
    for i in range(7):
        L.append(_entry(f"https://x/m{i}", "merged", payout=100))
    for i in range(3):
        L.append(_entry(f"https://x/r{i}", "rejected"))
    fr = L.failed_attempts_ratio(14)
    assert fr is not None
    assert 0.29 <= fr <= 0.31


def test_summarize_shape(isolated_data):
    L.append(_entry("https://x/1", "claimed"))
    L.append(_entry("https://x/2", "submitted"))
    L.append(_entry("https://x/3", "merged", payout=250))
    s = L.summarize()
    assert "by_status" in s
    assert "total_revenue_usd" in s
    assert s["total_revenue_usd"] == 250.0
