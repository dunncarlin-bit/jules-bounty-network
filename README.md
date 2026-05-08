# Jules Bounty Network

> A self-managing GitHub repository where **Google Jules is the COO**. Jules picks bounties, ships PRs, books revenue, and updates its own operating policies.

[![Daily Hunt](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/daily-bounty-hunt.yml/badge.svg)](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/daily-bounty-hunt.yml)
[![Weekly Report](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/weekly-report.yml/badge.svg)](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/weekly-report.yml)
[![Quality Gate](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/quality-check.yml/badge.svg)](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/quality-check.yml)

---

## What this is

A two-stream autonomous business:

| Stream | Product | Customer | How it makes money |
|---|---|---|---|
| **A** | OSS Bounty Hunting | Bounty platforms (Algora, Polar, BountyHub) | Jules picks issues with high expected value, codes a fix, ships a PR, collects the bounty |
| **B** | TicketCloser (managed-PR SaaS) | Resource-constrained startups + solo founders | Customers forward GitHub issues; Jules quotes & ships; we bill per merged PR or monthly retainer |

Stream A funds runtime and produces public proof-of-work. Stream B compounds — every Stream A merge is a marketing asset for Stream B.

## Why this is novel

Manual bounty hunters exist. AI-assisted PRs exist. **Fully autonomous selection + execution + submission + ledger, with the agent self-modifying the policies inside its own repository, has not been shipped at scale.** Jules' async cloud-VM architecture is what makes a human-out-of-the-loop loop credible — it can run for an hour on a single issue without our supervision.

## How "Jules is the COO" actually works

1. **`AGENT.md`** is Jules' charter. It defines what to take, what to skip, quality gates, and the transparency contract. Jules reads it on every task.
2. **`engine/`** scores bounties by expected value (`EV = bounty × P(merge) ÷ hours_estimate`) using a model trained on this repo's own ledger.
3. **`.github/workflows/daily-bounty-hunt.yml`** triggers Jules on a cron via the official `google-labs-code/jules-action`. Jules picks the top-EV bounty, claims it, opens a PR.
4. **`data/ledger.csv`** is the source of truth on revenue. Jules updates it via PR after each merge or rejection — we never edit it by hand.
5. **`playbook/weekly-review.md`** is regenerated every Friday by the weekly-report workflow with KPIs.
6. **Quality gate** (`workflows/quality-check.yml`) blocks PRs that fail tests, lint, or the transparency contract. No drive-by garbage.

## Quickstart (humans)

```bash
git clone https://github.com/dunncarlin-bit/jules-bounty-network
cd jules-bounty-network
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                          # confirm engine works
python -m engine.select --dry-run    # see what Jules would pick today
```

Then push to `dunncarlin-bit/jules-bounty-network` and follow `runbook/day0-setup.md` to wire Jules + GitHub Actions secrets.

## Repo layout

```
jules-bounty-network/
├── AGENT.md                  # Jules' operating manual (the brain)
├── CHARTER.md                # What we sell, who we serve, what they fear
├── engine/                   # Selection + scoring + submission
│   ├── score.py              # EV scoring
│   ├── select.py             # Daily picker
│   ├── submit.py             # PR submission helper
│   ├── ledger.py             # Revenue ledger I/O
│   └── platforms/            # Algora, Polar, BountyHub adapters
├── policies/                 # The rules of engagement
│   ├── acceptance-criteria.md
│   ├── quality-gates.md
│   ├── ethics.md
│   └── risk-register.md
├── data/                     # Source-of-truth state
│   ├── ledger.csv            # Earnings (Jules-edited only)
│   ├── claimed.csv           # Currently working
│   └── rejected.csv          # Lessons from rejections
├── playbook/                 # Strategy + review docs
│   ├── daily-loop.md
│   ├── growth-strategy.md
│   └── weekly-review.md
├── runbook/                  # Human ops docs
│   ├── day0-setup.md
│   ├── 30-day-plan.md
│   └── troubleshooting.md
├── .github/workflows/        # Automation
│   ├── daily-bounty-hunt.yml
│   ├── weekly-report.yml
│   └── quality-check.yml
├── landing/                  # Stream B marketing site (Vercel-deploy)
│   └── index.html
├── tests/                    # pytest suite
└── docs/                     # Architecture, ADRs, FAQ
```

## License

MIT. The OSS components (engine, policies, runbook) are open. The ledger is private business data and is gitignored from public forks.

## Contact

Built and operated by Darrington Dunn ([dunndarrington@gmail.com](mailto:dunndarrington@gmail.com)) with Google Jules as the autonomous operator.
