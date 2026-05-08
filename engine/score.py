"""Expected-value scoring.

EV = bounty_usd * P(merge) / hours_estimate

P(merge) is a logistic over signals we have today; we'll replace the heuristic
with a real model once we have ≥ 100 ledger outcomes.
"""

from __future__ import annotations

import math
import re

from .models import (
    PERMISSIVE_LICENSES,
    SUPPORTED_LANGUAGES,
    Bounty,
    ScoredBounty,
)

# --- Effort estimation -------------------------------------------------------

_EFFORT_KEYWORDS = {
    "refactor": 2.0,
    "rewrite": 2.0,
    "migration": 1.5,
    "performance": 1.0,
    "optimize": 0.75,
    "design doc": -0.5,    # pre-decided architecture cuts effort
    "good first issue": -0.25,
    "help wanted": 0.0,
    "typo": -0.5,
    "docs": -0.25,
    "documentation": -0.25,
    "test": 0.25,
    "flaky": 1.0,
    "race": 1.5,
    "deadlock": 1.5,
}

_FILE_HINT_RE = re.compile(
    r"\b([\w/.-]+\.(?:ts|tsx|js|jsx|py|go|rs|java|md|yml|yaml|toml|json))\b"
)


def estimate_effort(bounty: Bounty) -> float:
    """Hours of Jules-time we expect this issue to take."""
    h = 0.25  # baseline: read issue + comments

    text = f"{bounty.title}\n{bounty.body}".lower()
    file_hits = len(set(_FILE_HINT_RE.findall(text)))
    h += 0.5 * max(file_hits, 1)
    h += 0.5  # test discovery + writing

    for kw, delta in _EFFORT_KEYWORDS.items():
        if kw in text:
            h += delta

    if bounty.repo_stars > 5000 and file_hits == 0:
        h += 1.0  # large repo with no file hint = navigation cost

    if bounty.has_design_doc:
        h -= 0.5

    return max(h, 0.5)  # floor


# --- Merge probability -------------------------------------------------------

def _sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def estimate_p_merge(bounty: Bounty) -> float:
    """Logistic combination of signals. Coefficients hand-tuned; will replace with fitted model."""
    z = -1.0  # intercept ≈ 27% baseline merge

    # Maintainer history (strongest signal we have)
    if bounty.maintainer_merge_rate is not None:
        z += 3.0 * (bounty.maintainer_merge_rate - 0.5)

    # Responsiveness — long latency drops merge probability
    if bounty.maintainer_median_review_latency_days is not None:
        latency = bounty.maintainer_median_review_latency_days
        z -= 0.05 * max(latency - 7, 0)  # penalty above 1 week

    # Repo health
    if bounty.has_ci:
        z += 0.5
    if bounty.has_tests:
        z += 0.3
    if bounty.has_design_doc:
        z += 0.6

    # Issue rot
    if bounty.issue_age_days > 90:
        z -= 0.5
    if bounty.issue_age_days > 180:
        z -= 0.5

    # Contributing policy
    if bounty.contributing_allows_ai is True:
        z += 0.5
    if bounty.contributing_allows_ai is False:
        z -= 5.0  # effectively kills it; selection filter will skip anyway

    # Stale repo
    if bounty.repo_last_commit_days > 30:
        z -= 0.2
    if bounty.repo_last_commit_days > 90:
        z -= 0.8

    return _sigmoid(z)


# --- Hard-filter checks ------------------------------------------------------

def find_skip_reasons(bounty: Bounty, hours: float) -> list[str]:
    reasons: list[str] = []

    if bounty.bounty_usd < 50:
        reasons.append(f"bounty<{50}")
    if hours > 4:
        reasons.append(f"hours>{4:.0f}")
    if not bounty.has_ci:
        reasons.append("no-ci")
    if bounty.language not in SUPPORTED_LANGUAGES:
        reasons.append(f"lang:{bounty.language}")
    if bounty.license_spdx not in PERMISSIVE_LICENSES:
        reasons.append(f"license:{bounty.license_spdx}")
    if bounty.contributing_allows_ai is False:
        reasons.append("ai-banned")
    if bounty.already_claimed:
        reasons.append("claimed")
    if (bounty.maintainer_median_review_latency_days or 0) > 30:
        reasons.append("slow-maintainer")
    if bounty.repo_last_commit_days > 90:
        reasons.append("stale-repo")
    if bounty.issue_age_days > 180:
        reasons.append("issue-rotted")

    return reasons


# --- Public API --------------------------------------------------------------

def compute_ev(bounty: Bounty) -> ScoredBounty:
    hours = estimate_effort(bounty)
    p_merge = estimate_p_merge(bounty)
    skip_reasons = find_skip_reasons(bounty, hours)

    if skip_reasons:
        ev = 0.0
    else:
        ev = bounty.bounty_usd * p_merge / max(hours, 0.25)

    return ScoredBounty(
        bounty=bounty,
        ev=ev,
        hours_estimate=hours,
        p_merge=p_merge,
        skip_reasons=skip_reasons,
    )
