# Growth strategy

Two streams. They compound.

## Stream A → Stream B flywheel

```
Stream A merged PRs
   ↓
Public ledger ($X booked)
   ↓
Landing-page proof section
   ↓
Stream B waitlist signups
   ↓
Stream B paying customers
   ↓
More merged PRs (now from paying customers)
   ↓
Bigger ledger
```

Every Stream A merge is a Stream B marketing asset. We do not need a separate "case studies" content motion; the ledger IS the case study. This is why `data/ledger.csv` is public.

## Stream A — the moats

Three durable advantages compound over time:

1. **Selection quality.** Our scoring model gets better with every ledger outcome. By month 6, we have a fitted P(merge) model, not a hand-tuned one. Competitors using "first available" pickup will lose to us on $/Jules-hour.
2. **Maintainer trust.** Repos where we've shipped 3+ merged PRs invite us back. The `maintainer_merge_rate` signal compounds because we're building a graph of preferred relationships.
3. **Quality-gate discipline.** Refusing to ship sloppy PRs even when the bounty is high keeps us in good standing with platforms — competitors who rush get banned and we eat their share.

## Stream B — go-to-market

### Phase 1 (Month 1) — public proof
- Landing page live with live ledger feed.
- Show HN post linking the *operating repo*, not the landing page (the repo is the artifact; the landing page is the offer). HN audience is engineers; show them the code.
- 20 personal DMs to founders we know with backlog complaints.
- **Target:** 25 waitlist signups, 1 paying customer.

### Phase 2 (Month 2–3) — content + SEO
- One blog post per merged PR over a high-traffic repo: "How we resolved <repo> issue #N." Drives long-tail search.
- Open-source the operating layer (already MIT) — the repo becomes a portfolio piece.
- Sponsor 1–2 OSS Discord communities ($50/mo each). Be present, not promotional.
- **Target:** 5 paying customers, $1,500 MRR.

### Phase 3 (Month 4–6) — direct sales (selectively)
- Identify 50 startups with ≥ 100 stale issues (`age > 90d`) on GitHub. Outreach: "Here's 1 free PR resolving issue #X in your repo, no obligation. If you like it, talk to us."
- Free-PR-as-cold-outreach is genuinely novel because Jules makes it economical (~$2 cost per PR).
- **Target:** 20 paying customers, $8K MRR.

## Stream B — pricing strategy

Per-PR scales linearly with effort but customers prefer predictability. Retainers are the goal.

- **Per-PR:** acquisition tool. Quote $99–$799 based on score. Most customers convert to retainer after PR #3.
- **Retainer:** 5/12/30 PR tiers. Prepaid monthly. Unused PRs roll over (1 month). The roll-over is psychologically important — customers feel they're banking value, not losing it.
- **Founding-customer rate:** $79/PR locked for 12 months for the first 25 customers. Anchors them; word-of-mouth comes from this cohort.

## Stream B — the "no-merge-no-charge" promise

This is non-negotiable copy.

It's a strong promise because it inverts the normal SaaS dynamic. The customer's risk is zero. Our risk is real — that's the point. The promise itself is acquisition copy.

**Side effect:** it forces our quality bar. We can't ship slop and hope they merge it; we can only ship things they'll *want* to merge. That's the right incentive.

## What kills growth

- **Platform ban.** Stream A goes to zero. Mitigation: AGENT.md transparency rules + quality > volume.
- **Maintainer brigade on social.** Trust collapses; Stream B prospects bounce. Mitigation: ethics.md compliance, public `docs/incident-reports/` if anything happens.
- **AI-coding commoditization.** If everyone has Jules-equivalents, our edge is selection + relationships. Double down on those, not the agent itself.
- **Goodhart's curse.** Optimizing $/PR could produce drive-by garbage. Mitigation: failed_attempts_ratio guardrail; quality-gate discipline.

## Compounding moves to make even when slow

- Every PR review comment becomes a row in `docs/lessons-learned.md`.
- Every rejected bounty → a row in `data/rejected.csv` with a reason; aggregate weekly.
- Every Stream B customer call → a transcript saved (with permission) to `streamb-customers/<id>/calls/`.
- Every won objection → a row in `playbook/objection-handling.md`.

The compounding asset isn't the agent. It's the dataset of outcomes we generate that we can use to build a better agent.
