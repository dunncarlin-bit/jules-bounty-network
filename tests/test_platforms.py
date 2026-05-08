"""Tests for engine.platforms — adapters return [] when offline by default."""

from __future__ import annotations

from engine.platforms import all_adapters
from engine.platforms.algora import AlgoraAdapter
from engine.platforms.bountyhub import BountyHubAdapter
from engine.platforms.polar import PolarAdapter


def test_all_adapters_returns_three():
    adapters = all_adapters()
    assert len(adapters) == 3
    names = {a.name for a in adapters}
    assert names == {"algora", "polar", "bountyhub"}


def test_offline_default_returns_empty(monkeypatch):
    monkeypatch.setenv("BOUNTY_NETWORK_OFFLINE", "1")
    assert list(AlgoraAdapter().fetch()) == []
    assert list(PolarAdapter().fetch()) == []
    assert list(BountyHubAdapter().fetch()) == []


def test_each_adapter_has_name():
    for adapter in all_adapters():
        assert isinstance(adapter.name, str)
        assert adapter.name
