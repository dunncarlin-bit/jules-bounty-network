# Daily loop

What happens every day, in order. This file is descriptive — the workflow files in `.github/workflows/` are the source of truth.

```mermaid
flowchart TD
  A[13:00 UTC cron] --> B{Tripwires green?}
  B -- No --> Z[Exit, leave PAUSED]
  B -- Yes --> C[Fetch bounties from all platforms]
  C --> D[Score each bounty - EV]
  D --> E[Apply filters + repo cooldowns]
  E --> F{Any takeable picks?}
  F -- No --> N[Write data/no-pick-log.md, commit, exit]
  F -- Yes --> G[Pick top-K, write claim-queue.json]
  G --> H[Hand task to Jules via jules-action]
  H --> I[Jules reads AGENT.md, runs pre-flight]
  I --> J[Jules writes code + tests + lint]
  J --> K{Quality gates pass?}
  K -- No --> R[Mark rejected in ledger, release claim]
  K -- Yes --> L[Open PR with disclosure + body template]
  L --> M[Update data/ledger.csv: submitted]
  M --> END[Exit cleanly]
```

## What the human does daily

Effectively nothing. That's the point.

- Glance at the Daily Hunt run in Actions (10 seconds).
- If it picked something, glance at the PR (60 seconds).
- If anything looks off, touch `data/PAUSED`.

## What the human does weekly

- Read `playbook/weekly-review.md` (auto-generated Friday).
- If KPIs are off-track, file an issue tagged `tune` describing the suspected cause.
- Read `data/rejected.csv` — copy lessons into `docs/lessons-learned.md`.

## What gets surfaced to humans automatically

- Tripwire fires → workflow paused, requires `tripwire-ack.txt`.
- Bounty > $1,000 → Jules pauses pre-submit, comments `@dunncarlin-bit` for review.
- Any policy file change → PR requires CODEOWNERS approval.
- Failed-attempts ratio > 0.4 → cron self-pauses.
