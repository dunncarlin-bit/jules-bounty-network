"""Ledger I/O — the source of truth for revenue and outcomes.

Schema (data/ledger.csv):
    ts,platform,issue_url,repo_full_name,bounty_usd,status,pr_url,payout_usd,notes

Statuses:
    claimed     - we hold the platform claim
    submitted   - PR opened
    merged      - PR merged + payout received (payout_usd set)
    rejected    - PR closed without merge
    withdrawn   - we abandoned the claim

The file is append-only with status updates done by appending a new row keyed
on issue_url; the most recent row wins. This makes Jules' commits trivially
reviewable in git history.
"""

from __future__ import annotations

import csv
import datetime as dt
from collections import defaultdict
from pathlib import Path

from .models import UTC, LedgerEntry

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
LEDGER_PATH = DATA_DIR / "ledger.csv"

LEDGER_HEADER = [
    "ts",
    "platform",
    "issue_url",
    "repo_full_name",
    "bounty_usd",
    "status",
    "pr_url",
    "payout_usd",
    "notes",
]


def _ensure_ledger() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not LEDGER_PATH.exists():
        with LEDGER_PATH.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(LEDGER_HEADER)


def append(entry: LedgerEntry) -> None:
    _ensure_ledger()
    with LEDGER_PATH.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([
            entry.ts,
            entry.platform,
            entry.issue_url,
            entry.repo_full_name,
            f"{entry.bounty_usd:.2f}",
            entry.status,
            entry.pr_url or "",
            f"{entry.payout_usd:.2f}" if entry.payout_usd is not None else "",
            entry.notes.replace("\n", " "),
        ])


def load_ledger() -> list[dict]:
    _ensure_ledger()
    with LEDGER_PATH.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def latest_status_per_issue() -> dict[str, dict]:
    """Most recent row keyed by issue_url."""
    rows = load_ledger()
    rows.sort(key=lambda r: r["ts"])
    out: dict[str, dict] = {}
    for r in rows:
        out[r["issue_url"]] = r
    return out


def repos_in_cooldown(max_prs: int, window_days: int) -> set[str]:
    """Repos that exceeded the per-repo PR cap inside the rolling window."""
    cutoff = dt.datetime.now(UTC) - dt.timedelta(days=window_days)
    counts: dict[str, int] = defaultdict(int)
    for _issue_url, row in latest_status_per_issue().items():
        try:
            ts = dt.datetime.fromisoformat(row["ts"])
        except ValueError:
            continue
        if ts < cutoff:
            continue
        if row["status"] in {"submitted", "merged", "rejected"}:
            counts[row["repo_full_name"]] += 1
    return {repo for repo, n in counts.items() if n >= max_prs}


def rolling_merge_rate(window_days: int = 30) -> float | None:
    """Merge rate over decided (merged|rejected) outcomes. None if too few samples."""
    cutoff = dt.datetime.now(UTC) - dt.timedelta(days=window_days)
    decided = 0
    merged = 0
    for row in latest_status_per_issue().values():
        try:
            ts = dt.datetime.fromisoformat(row["ts"])
        except ValueError:
            continue
        if ts < cutoff:
            continue
        if row["status"] == "merged":
            decided += 1
            merged += 1
        elif row["status"] == "rejected":
            decided += 1
    if decided < 5:
        return None
    return merged / decided


def failed_attempts_ratio(window_days: int = 14) -> float | None:
    """rejected ÷ (submitted + merged + rejected) within window. None if too few samples."""
    cutoff = dt.datetime.now(UTC) - dt.timedelta(days=window_days)
    total = 0
    rejected = 0
    for row in latest_status_per_issue().values():
        try:
            ts = dt.datetime.fromisoformat(row["ts"])
        except ValueError:
            continue
        if ts < cutoff:
            continue
        if row["status"] in {"submitted", "merged", "rejected"}:
            total += 1
        if row["status"] == "rejected":
            rejected += 1
    if total < 5:
        return None
    return rejected / total


def total_revenue() -> float:
    return sum(
        float(row["payout_usd"] or 0)
        for row in latest_status_per_issue().values()
        if row["status"] == "merged"
    )


def summarize() -> dict:
    """Quick KPI snapshot."""
    by_status: dict[str, int] = defaultdict(int)
    for row in latest_status_per_issue().values():
        by_status[row["status"]] += 1
    return {
        "by_status": dict(by_status),
        "rolling_merge_rate_30d": rolling_merge_rate(30),
        "failed_ratio_14d": failed_attempts_ratio(14),
        "total_revenue_usd": total_revenue(),
    }
