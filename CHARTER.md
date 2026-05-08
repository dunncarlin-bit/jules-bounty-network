# Charter — Jules Bounty Network

The three questions, answered. To be revisited every Monday morning by the weekly-report workflow.

---

## What do we sell?

**Two products from one operating layer.**

### Stream A — Autonomous Bounty Fulfillment
We sell *resolved GitHub issues* on bounty platforms. The unit is one merged PR. The customer doesn't directly pay us — they pay the platform; the platform pays us when the maintainer accepts our PR.

We do not sell:
- "Try our AI tool" subscriptions
- Hours of dev time
- Code review services

We sell **outcomes priced at the bounty**.

### Stream B — TicketCloser (managed-PR SaaS)
We sell *guaranteed PR throughput* to teams that have backlogs they can't burn down. Two pricing modes:
1. **Per-PR**: $99–$799 per merged PR depending on complexity.
2. **Retainer**: $1,500/mo for 5 PRs, $3,000/mo for 12 PRs, $7,000/mo for 30 PRs (volume discount; unmerged = no charge).

We do not sell:
- Access to Jules
- Generic AI coding consulting
- Code-by-the-hour

We sell **issues turned into merged PRs, with a no-merge-no-charge guarantee.**

---

## Who do we serve?

### Stream A primary beneficiary: us
The platforms (Algora, Polar, BountyHub) are the venue, not the customer. The bounty-funding company is a transactional payer, not a relationship.

The *philosophical* customer for Stream A is the OSS maintainer who gets a real fix. Goodwill with maintainers compounds: maintainers who like our PRs flag us to their employers as candidates for Stream B.

### Stream B ICP (Ideal Customer Profile)
- **Stage:** seed to Series A startups, 5–40 engineers.
- **Pain shape:** 50+ open issues older than 30 days; backlog growth rate exceeds close rate.
- **Stack:** TypeScript, Python, Go, Rust — strongly-typed languages where Jules' success rate is highest.
- **Budget authority:** founder/CTO can swipe a card for $1,500/mo without procurement.
- **Geography:** US/EU initially (timezone overlap for support).

### Stream B disqualifications (DO NOT serve)
- Embedded/firmware (Jules' VM doesn't have hardware).
- Heavily regulated codebases without explicit AI-disclosure approval (HIPAA EHRs, FedRAMP, etc.).
- Companies that ban AI authorship in their contributor agreements.
- Pre-revenue solo founders below $50K runway — they can't pay reliably.

---

## What are their fears?

### Stream A maintainer fears (about our PRs)
1. **"It's an AI drive-by."** They've been spammed by low-quality LLM PRs. Our counter: every PR includes a 60-second video walkthrough (Jules-generated audio changelog) + manual test transcript.
2. **"License pollution."** Did the AI regurgitate copyrighted code? Our counter: explicit prompt rule that Jules MUST cite every external snippet, MIT/Apache only, and we run a similarity check before submission.
3. **"No accountability if it breaks prod."** Our counter: every PR carries a 30-day rollback offer — if it breaks something within 30 days, Jules ships the fix free.
4. **"They didn't read the contributing guide."** Our counter: AGENT.md requires Jules to read CONTRIBUTING.md, CODE_OF_CONDUCT.md, and the last 5 merged PRs before drafting.

### Stream B customer fears (about hiring an AI to ship PRs to their repo)
1. **"It'll look right but break prod."** Counter: no-merge-no-charge guarantee + we require their CI to pass + we run the same quality gate as Stream A.
2. **"Security exposure giving repo access to an AI."** Counter: Jules runs in Google Cloud VMs we don't control, isolated per task; we never store their code locally; they can revoke the GitHub app any time. Onboarding ships them our SECURITY.md.
3. **"How do I know I'm not paying for slop?"** Counter: per-PR pricing + their merge button is the only payment trigger. They literally don't pay until they hit Squash & Merge.
4. **"What if I become dependent on you?"** Counter: every PR uses standard patterns + idiomatic style for the codebase (no Jules-specific lock-in). We publish a switch-out guide.
5. **"Is it legal to ship AI code in our codebase?"** Counter: contributor agreement template + AI disclosure language; we recommend their lawyer reviews once before signing the SaaS contract. (Not legal advice.)

---

## Daily ritual (project-mandated)

Each morning, the daily-bounty-hunt workflow regenerates the answer to the three questions in `docs/daily-charter-snapshot.md`. If any answer drifts more than ±10% on key metrics (ICP fit, pricing, quality gate pass rate), Jules opens a PR proposing the update for human review.

The questions don't change. The answers do, because the market does.

---

*Last revised: 2026-05-08 — initial charter*
