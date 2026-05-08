"""Daily picker.

Usage:
    python -m engine.select                # pick & write claim queue
    python -m engine.select --dry-run      # show candidates without claiming
    python -m engine.select --explain      # write a no-pick reasoning log

Reads candidates from all configured platform adapters, scores them, applies
cooldowns and tripwires, and emits the top-K to data/claim-queue.json.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from collections import Counter
from pathlib import Path

from .ledger import (
    failed_attempts_ratio,
    repos_in_cooldown,
    rolling_merge_rate,
)
from .models import UTC, ScoredBounty
from .platforms import all_adapters
from .score import compute_ev

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
DAILY_TOP_K = 1   # default daily cap
HARD_DAILY_CEILING = 3
ROLLING_MERGE_RATE_FLOOR = 0.60
FAILED_RATIO_CEILING = 0.40

# Per-repo cooldown — never more than 3 PRs in 7 days to one repo
REPO_RECENT_PR_LIMIT = 3
REPO_RECENT_PR_WINDOW_DAYS = 7


def _check_tripwires(verbose: bool = False) -> list[str]:
    """Tripwires that pause the engine. Empty list = green light."""
    failed: list[str] = []

    merge_rate = rolling_merge_rate(window_days=30)
    if merge_rate is not None and merge_rate < ROLLING_MERGE_RATE_FLOOR:
        failed.append(f"merge-rate {merge_rate:.0%} < {ROLLING_MERGE_RATE_FLOOR:.0%}")

    fr = failed_attempts_ratio(window_days=14)
    if fr is not None and fr > FAILED_RATIO_CEILING:
        failed.append(f"failed-ratio {fr:.0%} > {FAILED_RATIO_CEILING:.0%}")

    # Look for an unacknowledged tripwire from a previous run
    ack_file = DATA_DIR / "tripwire-ack.txt"
    pause_file = DATA_DIR / "PAUSED"
    if pause_file.exists() and not ack_file.exists():
        failed.append(f"PAUSED file present: {pause_file.read_text(errors='ignore').strip()}")

    if verbose:
        for f in failed:
            print(f"TRIPWIRE: {f}", file=sys.stderr)

    return failed


def select(top_k: int = DAILY_TOP_K) -> list[ScoredBounty]:
    """Return the top-K takeable bounties for today, after all filters + cooldowns."""
    top_k = max(1, min(top_k, HARD_DAILY_CEILING))

    cooled = repos_in_cooldown(
        max_prs=REPO_RECENT_PR_LIMIT,
        window_days=REPO_RECENT_PR_WINDOW_DAYS,
    )

    candidates: list[ScoredBounty] = []
    for adapter in all_adapters():
        try:
            for b in adapter.fetch():
                scored = compute_ev(b)
                if not scored.is_takeable:
                    continue
                if b.repo_full_name in cooled:
                    scored.skip_reasons.append("repo-cooldown")
                    continue
                candidates.append(scored)
        except Exception as e:  # adapter failure shouldn't kill the run
            print(f"[select] {adapter.__class__.__name__} fetch failed: {e}", file=sys.stderr)

    candidates.sort(key=lambda s: s.ev, reverse=True)
    return candidates[:top_k]


def _explain_no_pick(reasons: Counter, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# No-pick log — {dt.datetime.now(UTC).isoformat(timespec='seconds')}",
        "",
        "Reasons issues were filtered (sorted by frequency):",
        "",
    ]
    for reason, n in reasons.most_common():
        lines.append(f"- `{reason}` × {n}")
    out.write_text("\n".join(lines) + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--explain", action="store_true")
    parser.add_argument("--top-k", type=int, default=DAILY_TOP_K)
    args = parser.parse_args(argv)

    tripped = _check_tripwires(verbose=True)
    if tripped:
        print("[select] tripwires active — refusing to pick.", file=sys.stderr)
        return 2

    picks = select(top_k=args.top_k)

    if not picks:
        # Build a reason counter from raw candidates so humans can see why
        all_reasons: Counter = Counter()
        for adapter in all_adapters():
            try:
                for b in adapter.fetch():
                    sb = compute_ev(b)
                    for r in sb.skip_reasons:
                        all_reasons[r] += 1
            except Exception:  # noqa: BLE001
                continue
        if args.explain or all_reasons:
            _explain_no_pick(all_reasons, DATA_DIR / "no-pick-log.md")
        print("[select] no picks today.")
        return 0

    print(f"[select] {len(picks)} pick(s):")
    for s in picks:
        print(s.explain())

    if args.dry_run:
        return 0

    out = DATA_DIR / "claim-queue.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps([s.bounty.to_dict() for s in picks], indent=2) + "\n")
    print(f"[select] wrote {out}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
