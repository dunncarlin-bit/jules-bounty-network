"""Similarity check — flag potential copyright issues before submission.

Heuristic shingle-based similarity. Production version should call out to a
proper copy-detection service when usage justifies cost. For now: catch the
obvious case where a generated solution is verbatim from a popular framework.
"""

from __future__ import annotations

import re

SHINGLE_SIZE = 8  # tokens per shingle
TRIGGER_THRESHOLD = 0.70  # Jaccard similarity above this → human review
MIN_CHUNK_LINES = 30      # only check long-enough blocks


_TOKEN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*|\d+|\S")


def _tokenize(text: str) -> list[str]:
    return _TOKEN_RE.findall(text)


def _shingles(tokens: list[str], n: int = SHINGLE_SIZE) -> set[tuple[str, ...]]:
    if len(tokens) < n:
        return set()
    return {tuple(tokens[i:i + n]) for i in range(len(tokens) - n + 1)}


def jaccard(a: str, b: str) -> float:
    sa = _shingles(_tokenize(a))
    sb = _shingles(_tokenize(b))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def flag(generated: str, exemplars: list[str]) -> tuple[bool, float, int]:
    """Return (should_flag, max_similarity, exemplar_index).

    `exemplars` is a list of public-source code snippets we've decided are
    risky to mimic verbatim — populated lazily as we encounter them.
    """
    if generated.count("\n") + 1 < MIN_CHUNK_LINES:
        return False, 0.0, -1

    best = 0.0
    best_idx = -1
    for i, ex in enumerate(exemplars):
        sim = jaccard(generated, ex)
        if sim > best:
            best, best_idx = sim, i
    return best >= TRIGGER_THRESHOLD, best, best_idx
