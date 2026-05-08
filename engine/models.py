"""Shared data models.

Kept dependency-free so platform adapters and the scorer don't pull each other in.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime

try:
    from datetime import UTC  # Python 3.11+
except ImportError:  # pragma: no cover
    from datetime import timezone as _tz
    UTC = _tz.utc

SUPPORTED_LANGUAGES = frozenset({
    "TypeScript", "JavaScript", "Python", "Go", "Rust", "Java",
})

PERMISSIVE_LICENSES = frozenset({
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "MPL-2.0",
})


@dataclass(frozen=True)
class Bounty:
    """One bountied issue, normalized across platforms."""

    platform: str            # "algora" | "polar" | "bountyhub"
    platform_id: str         # platform-native id
    issue_url: str
    repo_full_name: str      # "owner/repo"
    title: str
    body: str
    bounty_usd: float
    language: str | None  # primary language of the repo
    license_spdx: str | None
    repo_stars: int
    issue_age_days: int
    repo_last_commit_days: int                # days since last commit on default branch
    maintainer_median_review_latency_days: float | None
    maintainer_merge_rate: float | None    # 0.0–1.0
    has_ci: bool
    has_design_doc: bool
    has_tests: bool
    already_claimed: bool
    contributing_allows_ai: bool | None    # None if unknown
    keywords: tuple[str, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class ScoredBounty:
    bounty: Bounty
    ev: float
    hours_estimate: float
    p_merge: float
    skip_reasons: list[str] = field(default_factory=list)

    @property
    def is_takeable(self) -> bool:
        return not self.skip_reasons

    def explain(self) -> str:
        b = self.bounty
        head = f"[{b.platform}] {b.repo_full_name} — ${b.bounty_usd:.0f} — EV={self.ev:.1f}"
        if self.skip_reasons:
            return f"{head}\n  SKIP: {', '.join(self.skip_reasons)}"
        return f"{head}\n  hours~{self.hours_estimate:.1f}, P(merge)={self.p_merge:.2f}"


@dataclass
class LedgerEntry:
    """One row in data/ledger.csv."""
    ts: str                  # ISO 8601
    platform: str
    issue_url: str
    repo_full_name: str
    bounty_usd: float
    status: str              # "claimed" | "submitted" | "merged" | "rejected" | "withdrawn"
    pr_url: str | None = None
    payout_usd: float | None = None
    notes: str = ""

    @staticmethod
    def now_iso() -> str:
        return datetime.now(UTC).isoformat(timespec="seconds")
