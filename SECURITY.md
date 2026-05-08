# Security policy

## For Stream B customers

When you onboard with TicketCloser, your code is handled as follows:

1. **Compute boundary.** All work happens inside Google Cloud VMs spun up by Jules per task. We never clone your code to a workstation we control.
2. **Persistence.** We retain only metadata: issue URL, PR URL, merge status, billing event. We do not store your source code outside the ephemeral Jules VM.
3. **Access scope.** We request only the GitHub repository scope necessary for the PR being delivered. No org-wide read.
4. **Revocability.** You can revoke our GitHub app installation at any time from your org settings. Active sessions die immediately.
5. **Dependencies.** No new third-party packages are introduced into your repo without explicit per-PR approval.
6. **Logs.** Jules' VM logs are retained by Google per their published policy. We do not augment them with our own logging.

## Reporting a vulnerability

If you believe you've discovered a vulnerability in this repository — `engine/`, the workflows, or anything in `scripts/` — email **dunndarrington@gmail.com** with subject prefix `[security]`.

Acknowledgement within 24 hours. Triage within 72 hours. Public disclosure coordinated with the reporter.

## Vulnerabilities found while working a bounty

If Jules discovers a vulnerability in a target repo while resolving an issue, the policy is:
1. Pause the PR.
2. File privately with the maintainer using the repo's published security policy.
3. If no published policy: email the org's security@ alias if it exists; otherwise contact the most active maintainer privately.
4. Do not include the vulnerability in the bounty PR.
5. Log the disclosure (redacted) in `docs/incident-reports/`.

## In-scope assets

- This repository (`dunncarlin-bit/jules-bounty-network`).
- The Stream B landing page once deployed.
- Any third-party access tokens stored in GitHub Actions secrets.

## Out of scope

- Bugs in the target bounty repos themselves (file with the upstream project).
- Bugs in Jules itself (file with Google).
- Bugs in bounty platforms (Algora/Polar/BountyHub) (file with the platform).
