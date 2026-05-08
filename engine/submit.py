"""PR-body construction + transparency-disclosure helpers.

The actual `git push` + PR creation runs inside Jules' VM via the standard
GitHub flow; this module formats the artifacts Jules needs.
"""

from __future__ import annotations

from textwrap import dedent

from .models import Bounty

DISCLOSURE_LINE = (
    "> Authored by Google Jules, operating under the **Jules Bounty Network** "
    "([github.com/dunncarlin-bit/jules-bounty-network]"
    "(https://github.com/dunncarlin-bit/jules-bounty-network)) on behalf of Darrington Dunn."
)

CO_AUTHOR_TRAILER = "Co-Authored-By: Google Jules <jules@google.com>"


def pr_body(
    bounty: Bounty,
    summary: str,
    acceptance_criteria: list[str],
    test_plan: str,
    rollback: str,
) -> str:
    """Render a PR body that satisfies the transparency contract + quality gates."""
    ac_lines = "\n".join(f"- [x] {ac}" for ac in acceptance_criteria) or "- [x] (See issue.)"
    return dedent(
        f"""\
        ## Summary
        {summary.strip()}

        Closes [{bounty.issue_url}]({bounty.issue_url}).

        ## Acceptance criteria
        {ac_lines}

        ## Test plan
        {test_plan.strip()}

        ## Rollback
        {rollback.strip()}

        ---
        {DISCLOSURE_LINE}

        If this PR introduces a regression within 30 days of merge, file an issue and tag
        @dunncarlin-bit — we will ship the fix free.
        """
    )


def commit_trailers(extra: list[str] | None = None) -> str:
    trailers = [CO_AUTHOR_TRAILER]
    if extra:
        trailers.extend(extra)
    return "\n".join(trailers)


def validate_pr_body(body: str) -> list[str]:
    """Return a list of missing-required-section errors. Empty list = OK."""
    errors: list[str] = []
    for required in ("## Summary", "## Acceptance criteria", "## Test plan", "## Rollback"):
        if required not in body:
            errors.append(f"missing section: {required}")
    if "Authored by Google Jules" not in body:
        errors.append("missing transparency disclosure")
    return errors
