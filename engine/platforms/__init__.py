"""Platform adapters — each one returns a list of normalized Bounty objects.

Adapters MUST be safe to call without credentials at import time; they should
read auth from env vars only when fetch() is invoked.

To add a new platform:
    1. Create engine/platforms/<name>.py defining a class with a `fetch()` method.
    2. Add the class to ALL_ADAPTERS below.
    3. Cover it with tests in tests/platforms/test_<name>.py.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol

from ..models import Bounty


class PlatformAdapter(Protocol):
    name: str
    def fetch(self) -> Iterable[Bounty]: ...


def all_adapters() -> list[PlatformAdapter]:
    """Lazy-import so a single adapter's missing dep doesn't break the rest."""
    adapters: list[PlatformAdapter] = []
    from .algora import AlgoraAdapter
    from .bountyhub import BountyHubAdapter
    from .polar import PolarAdapter
    adapters.append(AlgoraAdapter())
    adapters.append(PolarAdapter())
    adapters.append(BountyHubAdapter())
    return adapters
