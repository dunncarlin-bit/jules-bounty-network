# 30-Day Plan

The first month is about **proving the unit economics** and **lighting the Stream B funnel**. Don't optimize for revenue — optimize for clean signal.

---

## Week 1 (Days 1–7) — Calibration

**Goal:** First 5 PRs submitted. First 1 merged. No platform warnings. No maintainer complaints.

| Day | Owner | Task |
|---|---|---|
| 1 | Human | Day-0 setup checklist complete. First manual `daily-bounty-hunt` run. |
| 2 | Jules | Pick #2. Human reviews PR draft before ready-for-review. |
| 3 | Jules | Pick #3. Human reviews. |
| 4 | Jules | Pick #4. Human reviews. |
| 5 | Jules | Pick #5. Human reviews. |
| 6 | Human | Read all 5 PRs end-to-end. Identify the weakest one. Capture lesson in `docs/lessons-learned.md`. |
| 7 | Jules | Weekly review auto-generates. Human reads. |

**Tripwires that pause Week 1:**
- Any platform warning email → stop, root-cause, ack PR before resuming.
- Any maintainer complaint → stop, respond honestly, root-cause.
- 0/5 merge rate after 14d → tighten selection (raise bounty floor to $100, drop one language).

**Don't yet:**
- Promote the landing page publicly.
- Onboard Stream B customers.
- Touch the policy files.

---

## Week 2 (Days 8–14) — Quality scaling

**Goal:** 7 more PRs. Merge rate ≥ 60% on decided outcomes. Auto-ready-for-review enabled.

| Day | Action |
|---|---|
| 8–14 | Daily cron runs unsupervised. Human spot-checks 1 PR every 2 days. |
| 14 | Friday review. If merge rate ≥ 60% AND failed-attempts ratio < 30%, increase daily cap to 2. |

**This week we add:**
- A `docs/lessons-learned.md` entry for every rejection.
- An `engine/select.py --explain` review on any no-pick day to identify what's gating us.

---

## Week 3 (Days 15–21) — Stream B soft launch

**Goal:** First 25 waitlist signups. First 1 paying customer.

| Day | Action |
|---|---|
| 15 | Post on r/SaaS, IndieHackers, HackerNews "Show HN: TicketCloser…" with link to landing. Link the live ledger. |
| 16 | Personal outreach — DM 20 founders you know who complained about backlogs. |
| 17 | First Stream B onboarding call (yes, on Zoom — first 3 customers get a call). Pricing locked at $79/PR founding rate. |
| 18–21 | Continue Stream A. Triage Stream B issues as they come in. |

**Risks to watch:**
- Stream B customer issue is too complex for AGENT.md filters — escalate to human, possibly refund.
- Stream A merge rate dips while attention shifts to B — guardrail on auto-pauses cron.

---

## Week 4 (Days 22–30) — Hardening + retro

**Goal:** $1,000 booked across both streams. Decide LLC trigger.

| Day | Action |
|---|---|
| 22 | Mid-week ledger check. If lifetime revenue > $1,000, kick off Stripe Atlas LLC application. |
| 23–28 | Continue daily ops. Refine pricing based on win/loss. |
| 29 | Write `docs/retro-month-1.md` — what worked, what didn't, what to change. |
| 30 | Decide on Business #2 (likely candidate: **Repo Insurance** — Jules monitors CVEs/dep updates and ships fix PRs as a $99/mo subscription). |

---

## North-star KPIs (track on `playbook/weekly-review.md`)

| Metric | Week 1 target | Week 4 target |
|---|---|---|
| PRs submitted | 5 | 25 |
| Rolling 30d merge rate | n/a (small N) | ≥ 65% |
| 14d failed-attempts ratio | n/a | < 30% |
| Stream A revenue | $0 | $400 |
| Stream B waitlist | 0 | 25 |
| Stream B paying customers | 0 | 1–2 |
| Total revenue | $0 | $1,000+ |

---

## Decision gates

**End of Day 14:** if merge rate < 50%, **stop adding bounties**. Do a deep review with the human. Adjust selection. Retry.

**End of Day 21:** if Stream B has zero waitlist signups despite the launch, **rewrite the landing copy**. The product hasn't failed; the messaging has.

**End of Day 30:** if total revenue < $300, **the thesis is at risk**. Options: (a) double down on Stream B with paid ads, (b) pivot Stream A to a higher-quality, lower-volume strategy targeting just one platform, (c) escalate to founder for honest re-evaluation.

---

## What we are explicitly *not* doing in month 1

- Hiring.
- Forming an LLC (until $5K MRR or first $1K bounty triggers it).
- Adding new bounty platforms beyond the first three.
- Building Stream B integrations (Slack, Linear, etc.) — those come month 2+.
- Multi-language expansion beyond TS/JS/Py/Go/Rust/Java.

The discipline of doing fewer things faster is itself a moat.
