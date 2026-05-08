# Acceptance Criteria — what we take

Hard filters Jules applies in `engine/select.py`. If you change these, ship the change as a PR with a `policy:` prefix and reference the ledger data motivating the change.

## Hard filters (any false → SKIP)

| # | Filter | Threshold | Why |
|---|---|---|---|
| 1 | Bounty value | ≥ $50 | Below this, our cost-to-serve eats the margin. |
| 2 | Estimated effort | ≤ 4h Jules time | Longer tasks have lower merge rate; better to take 4× shorter. |
| 3 | Has acceptance criteria | yes (or derivable in 5min) | Ambiguous issues = scope-creep risk. |
| 4 | Repo has CI | yes | We need automated signal we didn't break things. |
| 5 | Language in supported set | TS, JS, Python, Go, Rust, Java | Jules' merge rate is highest in these. Revisit set quarterly. |
| 6 | License | MIT, Apache-2.0, BSD-*, ISC, MPL-2.0 | GPL adds caution overhead; case-by-case if maintainer invites. |
| 7 | Repo allows AI contributions | yes | Read CONTRIBUTING.md and recent PR threads for explicit bans. |
| 8 | Issue not already claimed | yes | Race conditions waste Jules-hours. |
| 9 | Maintainer responsiveness | < 30d median PR review latency | Otherwise PR sits forever, no payout. |
| 10 | Repo last commit | within 90d | Stale repos = abandoned bounties. |

## Soft scoring (weighted, summed; higher = preferred)

| Factor | Weight | Notes |
|---|---|---|
| Bounty $ | 1.0 | Direct revenue. |
| 1 / hours_estimate | 30.0 | Throughput multiplier. |
| Maintainer historical merge rate | 50.0 | Repos that merge things matter more than repos that hoard. |
| Repo star count (log) | 5.0 | Higher visibility = better Stream B marketing. |
| Issue age | -0.1/day | Old issues often have rot. |
| Test infrastructure quality | 20.0 | Good tests = confidence in our PR. |
| Has linked design doc | 25.0 | Decisions pre-made = lower scope risk. |

## Effort estimation

Jules estimates hours via `engine/score.py:estimate_effort()`:
- Read issue + comments → +0.25h baseline
- Per file likely changed (heuristic: keywords in issue) → +0.5h
- Test discovery + writing → +0.5h
- If issue mentions "refactor" or "rewrite" → +2h
- If repo has > 50K lines and issue doesn't pin a file → +1h

If estimate exceeds 4h, SKIP. Don't pad estimates to fit — we'd rather skip than over-commit.

## Daily quota

- Default: 1 bounty claimed per cron run.
- Floor: 0 (no-pick days are fine).
- Ceiling: 3 per day (concurrency cap, prevents runaway burn on Jules free tier).

If 3+ days of zero picks, escalate via `engine/select.py --explain` output committed to `data/no-pick-log.md` so we can see what's getting filtered and why.
