# Architecture

A bird's-eye view. For context, not contracts — the contracts live in `AGENT.md` and `policies/`.

## Components

```
┌─────────────────────────────────────────────────────────────────┐
│                    GitHub Actions (cron)                        │
│  daily-bounty-hunt.yml ─→ select.py ─→ jules-action ─→ Jules   │
│  weekly-report.yml ─→ scripts/weekly_report.py                  │
│  quality-check.yml ─→ pytest + ruff + policy_guard              │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                       engine/                                    │
│  models.py      — Bounty, ScoredBounty, LedgerEntry             │
│  score.py       — EV = bounty × P(merge) ÷ hours                │
│  select.py      — top-K picker + cooldowns + tripwires          │
│  ledger.py      — append-only CSV I/O                           │
│  submit.py      — PR-body templating + transparency             │
│  similarity.py  — copyright-flag heuristic                      │
│  platforms/     — Algora / Polar / BountyHub adapters           │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                       data/ (state)                              │
│  ledger.csv         — every state change (append-only)          │
│  claimed.csv        — open claims                               │
│  rejected.csv       — lessons                                   │
│  claim-queue.json   — daily picker output (gitignored)          │
│  no-pick-log.md     — when filters reject everything            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│           landing/ (Stream B marketing — Vercel)                 │
│  index.html      — hero, pricing, proof feed (live ledger)      │
│  security.html   — security one-pager                           │
└─────────────────────────────────────────────────────────────────┘
```

## Why Python (and only stdlib)

Day-1 dependency footprint is zero — `requirements.txt` is empty. This is intentional:
- GitHub Actions Python images are uniform; any dependency is something that can break in CI.
- Adapters use `urllib` not `requests` — boring, not exciting, ships forever.
- Tests use only `pytest`. Lint via `ruff`. No mocks library; we use protocol-based fakes in `tests/test_select.py`.

Add a dependency only when stdlib makes the code materially worse. Justify in the PR.

## Why CSV ledger (not SQLite)

Three reasons:
1. **Diff-able.** Every state change is a one-line append. `git log -p data/ledger.csv` is the audit trail.
2. **Public.** Anyone can clone the repo and verify our claims. The proof feed on the landing page literally fetches it as raw.githubusercontent.com.
3. **Operationally cheap.** No migrations, no DB to back up, no connection pool. The file IS the database.

We'll outgrow this. Probably around 10,000 rows. Migration plan: parquet + a small DuckDB query layer. No premature abstraction.

## Why GitHub Actions (not a real scheduler)

Free, durable, observable. Logs persist 90 days. UI for manual triggers is good enough. The day we outgrow it, we move to Cloud Run + Cloud Scheduler — but that day is far away.

## Why "Jules is the boss" instead of Claude/GPT/etc.

Three properties:
1. **Async + long-running.** Jules can spend an hour on one issue without a human session. Most other agents are interactive.
2. **GitHub-native.** PRs are the output, not a deliverable we have to ship to PR-land manually.
3. **VM isolation.** Each task runs in its own VM. No state leak between bounties; better security story for Stream B.

Other agents may catch up. The repo's policies don't depend on Jules-the-product; they depend on "an autonomous coding agent." If we ever swap, we change one adapter file.

## Failure modes (and the answer)

| Failure | Detection | Response |
|---|---|---|
| Selection picks bad bounty | merge rate drops | guardrail #1, pause cron |
| Jules ships incorrect code | target CI fails | quality gate #1, mark rejected |
| Platform bans us | warning email | tripwire pause + ack PR |
| Cost runaway | $20 daily cap | escalation rule 7 |
| Self-modification gone wrong | PR to immutable file from non-human | quality-check.yml policy_guard |
| Ledger corruption | manual review | append-only + correction row |
| Repo deleted | git history | recover from any local clone |

The system is designed to fail safely. When in doubt, it pauses.
