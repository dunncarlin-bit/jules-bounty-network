"""Polar.sh adapter.

API: https://docs.polar.sh/api-reference/. Polar uses GitHub OAuth; a personal
access token is sufficient for read-only listing.
"""

from __future__ import annotations

import os
from collections.abc import Iterable

from ..models import Bounty


class PolarAdapter:
    name = "polar"
    BASE_URL = "https://api.polar.sh"

    def __init__(self) -> None:
        self.token = os.getenv("POLAR_API_TOKEN")

    def fetch(self) -> Iterable[Bounty]:
        if os.getenv("BOUNTY_NETWORK_OFFLINE", "1") == "1":
            return []
        return self._fetch_live()

    def _fetch_live(self) -> Iterable[Bounty]:  # pragma: no cover - network
        import json
        import urllib.request
        url = f"{self.BASE_URL}/v1/issues?has_pledge=true"
        req = urllib.request.Request(url, headers={
            "User-Agent": "jules-bounty-network/0.1",
            "Accept": "application/json",
        })
        if self.token:
            req.add_header("Authorization", f"Bearer {self.token}")
        with urllib.request.urlopen(req, timeout=15) as r:
            payload = json.loads(r.read())
        return [self._normalize(item) for item in payload.get("items", [])]

    @staticmethod
    def _normalize(item: dict) -> Bounty:  # pragma: no cover - schema-bound
        repo = item.get("repository", {})
        return Bounty(
            platform="polar",
            platform_id=str(item.get("id", "")),
            issue_url=item.get("html_url", ""),
            repo_full_name=f"{repo.get('organization', {}).get('name', '')}/{repo.get('name', '')}",
            title=item.get("title", ""),
            body=item.get("body", "") or "",
            bounty_usd=float(item.get("funding", {}).get("pledges_sum", {}).get("amount", 0)) / 100.0,
            language=repo.get("language"),
            license_spdx=repo.get("license", {}).get("spdx_id") if repo.get("license") else None,
            repo_stars=int(repo.get("stars", 0)),
            issue_age_days=int(item.get("issue_age_days", 0)),
            repo_last_commit_days=int(repo.get("last_commit_days", 0)),
            maintainer_median_review_latency_days=item.get("review_latency_days"),
            maintainer_merge_rate=item.get("merge_rate"),
            has_ci=bool(repo.get("has_ci", False)),
            has_design_doc=False,
            has_tests=bool(repo.get("has_tests", False)),
            already_claimed=bool(item.get("assignee")),
            contributing_allows_ai=None,  # polar doesn't surface this; selector reads CONTRIBUTING.md if needed
            keywords=tuple(label.get("name", "") for label in item.get("labels", [])),
        )
