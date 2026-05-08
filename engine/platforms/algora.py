"""Algora adapter.

API docs: https://algora.io/docs (subject to change). The adapter parses public
listings; auth via ALGORA_API_TOKEN if available for higher rate limits.

For early-stage operation, we operate against the public RSS feed of bounties
since it doesn't require auth and rate-limits are generous. Once we pass $1K
booked, swap to authenticated API for richer signals (maintainer history, etc).
"""

from __future__ import annotations

import os
from collections.abc import Iterable

from ..models import Bounty


class AlgoraAdapter:
    name = "algora"
    BASE_URL = "https://console.algora.io"

    def __init__(self) -> None:
        self.token = os.getenv("ALGORA_API_TOKEN")

    def fetch(self) -> Iterable[Bounty]:
        # Implementation note: when we wire the live HTTP call, do it here.
        # The public discover endpoint returns enough info for our scorer; the
        # auth'd endpoint adds maintainer_merge_rate + median_review_latency.
        #
        # We intentionally return [] when run without network so unit tests
        # (and Day-0 dry runs) don't depend on external state. The integration
        # test in tests/integration/test_algora_live.py exercises the real call
        # behind an env-flag.
        if os.getenv("BOUNTY_NETWORK_OFFLINE", "1") == "1":
            return []
        return self._fetch_live()

    def _fetch_live(self) -> Iterable[Bounty]:  # pragma: no cover - network
        import json
        import urllib.request
        url = f"{self.BASE_URL}/api/discover/bounties"
        req = urllib.request.Request(url, headers={"User-Agent": "jules-bounty-network/0.1"})
        if self.token:
            req.add_header("Authorization", f"Bearer {self.token}")
        with urllib.request.urlopen(req, timeout=15) as r:
            payload = json.loads(r.read())
        return [self._normalize(item) for item in payload.get("items", [])]

    @staticmethod
    def _normalize(item: dict) -> Bounty:  # pragma: no cover - schema-bound
        repo = item.get("repository", {})
        return Bounty(
            platform="algora",
            platform_id=str(item.get("id", "")),
            issue_url=item.get("issue_url", ""),
            repo_full_name=repo.get("full_name", ""),
            title=item.get("title", ""),
            body=item.get("body", "") or "",
            bounty_usd=float(item.get("amount_usd", 0)),
            language=repo.get("language"),
            license_spdx=repo.get("license_spdx"),
            repo_stars=int(repo.get("stargazers_count", 0)),
            issue_age_days=int(item.get("issue_age_days", 0)),
            repo_last_commit_days=int(repo.get("last_commit_days", 0)),
            maintainer_median_review_latency_days=item.get("maintainer_review_latency_days"),
            maintainer_merge_rate=item.get("maintainer_merge_rate"),
            has_ci=bool(repo.get("has_ci", False)),
            has_design_doc=bool(item.get("has_design_doc", False)),
            has_tests=bool(repo.get("has_tests", False)),
            already_claimed=bool(item.get("claimed", False)),
            contributing_allows_ai=item.get("contributing_allows_ai"),
            keywords=tuple(item.get("labels", [])),
        )
