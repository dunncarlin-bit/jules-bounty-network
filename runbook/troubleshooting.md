# Troubleshooting

When something is wrong, you usually know within a single Friday review cycle. Find the symptom below.

---

## "Daily Hunt cron isn't picking anything for 3+ days"

**Diagnose:**
1. Open the most recent run logs in Actions → Daily Bounty Hunt.
2. Read `data/no-pick-log.md` (committed by the workflow when no picks).
3. Look at the top reason — that's the dominant filter.

**Common causes + fixes:**
- `slow-maintainer` dominates → relax `maintainer_median_review_latency_days` ceiling from 30 to 45 in `engine/select.py`.
- `lang:Ruby/PHP/etc.` dominates → consider adding a language to `SUPPORTED_LANGUAGES` *only after* manually testing 5 issues in that language to confirm Jules' merge rate.
- `bounty<50` dominates → the platforms have shifted to lower bounties; either lower floor (be careful — cost-to-serve floor) or wait it out.
- `claimed` dominates → faster competitors. Investment: switch to webhook-based pickup instead of cron polling.

---

## "PR opened but CI fails"

**Diagnose:** Look at the failing job in the *target* repo's CI.

**Common causes + fixes:**
- Linter difference between target repo and Jules' default → AGENT.md Rule 4 says match repo style; Jules should re-read the repo's `.eslintrc`/`pyproject.toml`. Re-prompt with explicit "match `<config-file>` linter rules."
- Test depends on env vars not set in CI → not Jules' problem; document in `docs/lessons-learned.md` and skip similar issues with the `env-deps` filter.
- Flaky test → re-run; if persists, raise with maintainer.

---

## "Maintainer rejected the PR with negative feedback"

**Always do:**
1. Apologize once, briefly, in the PR.
2. Add a row to `data/rejected.csv` with reason.
3. Add a lesson to `docs/lessons-learned.md`.
4. Do NOT re-submit a revised PR unless invited.

**If feedback was "this is AI slop":** stop ALL submissions to that repo for 90 days. Add the repo to a personal denylist (`docs/repo-denylist.md` — create if missing).

---

## "Platform sent a warning email"

This is a Severity-CRITICAL R1 event.

1. Touch `data/PAUSED` immediately.
2. Read the warning carefully. What policy did we breach?
3. Reply within 24 hours, professionally, taking responsibility.
4. Open a `policy:` PR amending whichever `policies/*.md` file would prevent recurrence.
5. Do not resume cron until the platform confirms account is in good standing AND a `tripwire-ack.txt` exists.

---

## "Jules cost spike"

If `JULES_API_TOKEN` usage runs > $20 in a day:

1. Workflow self-pauses (Rule 7 escalation).
2. Investigate: did one task loop? Did the picker pick 3 bounties when ceiling is 1?
3. Cap concurrent runs in `daily-bounty-hunt.yml` if needed (`concurrency` block).
4. Consider upgrading to Google AI Ultra for higher per-task quotas at predictable price.

---

## "GitHub Actions hits rate limits"

Symptom: 403s in workflow logs, "rate limit exceeded."

Fix:
- Use a fine-grained PAT with read access only to the repos we touch.
- Reduce scan frequency in adapters.
- For Stream B at scale: use a GitHub App rather than a PAT (5,000 → 12,500 req/hr).

---

## "Tests fail locally but pass in CI (or vice versa)"

- Mostly a Python version mismatch. CI runs 3.12; ensure local matches: `python --version`.
- `BOUNTY_NETWORK_OFFLINE` env var differs. The `conftest.py` sets it; if you set it in your shell, unset it.
- Filesystem case sensitivity (Windows vs. Linux). Be careful with file naming in tests.

---

## "Ledger looks wrong"

The ledger is append-only. Don't edit. To correct:

1. Append a new row with the corrected status + a note like `correction: see issue #N`.
2. File a `data-fix` issue in this repo describing the discrepancy.
3. The latest-row-wins logic ensures the corrected state is what counts.

---

## "I want to pause the entire system"

```bash
echo "manual pause - $(date -u)" > data/PAUSED
git add data/PAUSED && git commit -m "[ledger] pause" && git push
```

Resume:

```bash
git rm data/PAUSED && git commit -m "[ledger] resume" && git push
```

`engine/select.py` checks for this file every run.

---

## "I want to disable Jules entirely without touching the repo"

GitHub → Settings → GitHub Apps → Jules → Configure → Suspend or Uninstall. This severs the agent from your account and from this repo. Reinstalling later restores the connection.

---

## "How do I manually fire the workflow?"

Repo → Actions → Daily Bounty Hunt → Run workflow → choose `top_k`. Useful for testing changes to selection without waiting for cron.
