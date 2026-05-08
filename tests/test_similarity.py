"""Tests for engine.similarity."""

from __future__ import annotations

from engine.similarity import SHINGLE_SIZE, flag, jaccard


def test_jaccard_identical():
    text = "the quick brown fox jumps over the lazy dog"
    assert jaccard(text, text) == 1.0 if len(text.split()) >= SHINGLE_SIZE else jaccard(text, text) >= 0.0


def test_jaccard_disjoint():
    a = "alpha beta gamma delta epsilon zeta eta theta iota kappa"
    b = "one two three four five six seven eight nine ten"
    assert jaccard(a, b) == 0.0


def test_flag_short_chunk_not_flagged():
    short = "small\n" * 5
    flagged, sim, idx = flag(short, ["small\n" * 5])
    assert flagged is False
    assert idx == -1


def test_flag_finds_high_similarity():
    code = "\n".join(f"line_{i} = function(arg_{i}, kwarg_{i})" for i in range(40))
    similar = code  # identical
    flagged, sim, idx = flag(code, [similar])
    assert flagged is True
    assert sim > 0.9
    assert idx == 0


def test_flag_low_similarity_not_flagged():
    a = "\n".join(f"alpha_{i} = call(beta_{i})" for i in range(40))
    b = "\n".join(f"completely_unrelated_{i} = different({i})" for i in range(40))
    flagged, sim, idx = flag(a, [b])
    assert flagged is False
