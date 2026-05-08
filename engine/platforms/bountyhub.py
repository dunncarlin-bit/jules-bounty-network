"""BountyHub adapter.

Placeholder for the third bounty platform. Wire when account is created.
"""

from __future__ import annotations

import os
from collections.abc import Iterable

from ..models import Bounty


class BountyHubAdapter:
    name = "bountyhub"

    def __init__(self) -> None:
        self.token = os.getenv("BOUNTYHUB_API_TOKEN")

    def fetch(self) -> Iterable[Bounty]:
        # Not yet wired — returns empty until we have an account.
        return []
