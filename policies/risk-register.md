# Risk Register

Living document. Reviewed weekly. Each risk has owner, mitigation, and a tripwire metric.

| ID | Risk | Severity | Likelihood | Owner | Mitigation | Tripwire |
|---|---|---|---|---|---|---|
| R1 | Platform bans AI bounty hunters | CRITICAL | MEDIUM | Human | Read TOS quarterly; transparent disclosure on every PR; quality > volume | Platform sends warning, OR < 60% merge rate over 14d |
| R2 | Maintainer brigading / GitHub flag | HIGH | LOW | Human | Hard 3-PR / 7d / repo cap; ethics.md compliance | Any single complaint |
| R3 | License violation in generated code | CRITICAL | LOW | Jules | similarity.py gate; permissive-only license filter | Any DMCA notice |
| R4 | Jules API cost runaway | HIGH | MEDIUM | Jules | Daily $20 cost cap (Rule 7 escalation) | Daily Jules cost > $20 |
| R5 | Low-quality PR tarnishes brand | HIGH | MEDIUM | Jules | Quality gates 1–7; failed_attempts ratio < 0.4 | failed_attempts/total > 0.4 over 14d |
| R6 | Stream B customer data exposure | CRITICAL | LOW | Human | Customer code never leaves Jules VM; SECURITY.md; revoke-anytime | Any reported breach |
| R7 | Bounty platform payout fraud / non-pay | MEDIUM | LOW | Human | Track per-platform payout latency in ledger; cease at first non-pay incident | Any non-pay > 30d after merge |
| R8 | GitHub suspends `dunncarlin-bit` account | CRITICAL | LOW | Human | Comply with all GH ToS; no automation that violates rate limits | Any GH warning email |
| R9 | Race conditions with other AI hunters | MEDIUM | HIGH | Jules | Speed advantage + better selection (top-EV not first-come) | Claim-collision rate > 30% |
| R10 | Tax / legal liability | MEDIUM | MEDIUM | Human | Track gross income; LLC formation trigger at $5K MRR or $1K single bounty | Income > $600/year (1099 threshold) |
| R11 | Jules generates plausible-but-wrong code | HIGH | MEDIUM | Jules | Test gate (regression test must fail on parent commit); CI must pass | Repo's CI failure rate on our PRs > 20% |
| R12 | Maintainer asks for video call / KYC | LOW | LOW | Human | Escalation Rule 7; respond honestly | Any such request |
| R13 | Reputation: one viral negative tweet | HIGH | LOW | Human | Public ledger + transparency narrative; respond once, factually | Mentioned in trade media |
| R14 | Jules API alpha → breaking change | MEDIUM | HIGH | Jules | Adapter module isolation; pin GH Action version | API call failure rate > 5% |
| R15 | Underpricing Stream B | MEDIUM | HIGH | Human | Quarterly pricing review against actual cost-to-serve | Gross margin < 60% |

## Severity x Likelihood matrix (informational)

```
                LOW         MEDIUM       HIGH
CRITICAL        R3,R6,R8    R1                
HIGH            R2,R13      R4,R5,R11    R14   
MEDIUM          R7,R12      R10,R15      R9    
```

## Tripwires summary (these MUST page the human)

- Any platform warning email.
- Any DMCA / IP complaint.
- Any reported security breach involving Stream B.
- Daily Jules cost > $20.
- failed_attempts / total > 0.4 over 14d.
- 30-day rolling merge rate < 60%.

When a tripwire fires, `engine/select.py` refuses to return picks until the human commits an `ack:` PR confirming awareness or remediation.
