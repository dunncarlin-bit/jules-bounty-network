# Day 0 — first-run checklist

Time budget: 60–90 minutes. Do these in order. Anything you skip turns into a bug later.

---

## 0. Pre-flight

You should already have:
- GitHub account: `dunncarlin-bit` ✅
- Google Jules connected to GitHub ✅
- A computer with `git`, `python 3.11+`, and a text editor

If Jules isn't connected: visit [jules.google](https://jules.google), sign in, install the GitHub App for your account, and verify by running a no-op task on a sandbox repo.

---

## 1. Push the repo (5 min)

```bash
cd "C:/Users/dunnd/OneDrive/Documents/Claude/Projects/The Whats/jules-bounty-network"
git init
git checkout -b main
git add .
git commit -m "initial: Jules Bounty Network operating layer"
gh repo create dunncarlin-bit/jules-bounty-network --public --source . --remote origin --push
```

If you don't have `gh`, create the repo in the GitHub web UI then `git remote add origin … && git push -u origin main`.

Verify the repo exists: <https://github.com/dunncarlin-bit/jules-bounty-network>

---

## 2. Create platform accounts (15 min)

### Algora
1. Sign in at <https://console.algora.io> with your GitHub.
2. Complete payout setup (PayPal or Stripe Connect).
3. Visit your developer settings → API → generate token. Save as `ALGORA_API_TOKEN`.

### Polar
1. Sign in at <https://polar.sh> with GitHub.
2. Settings → Personal access tokens → create token with `issues:read` + `pledges:read`.
3. Save as `POLAR_API_TOKEN`.

### BountyHub
1. Create account; complete KYC if prompted.
2. Generate API token. Save as `BOUNTYHUB_API_TOKEN`.

> Posture: operating under your personal name. The bounty platforms will 1099 you if cumulative payouts exceed $600 in a calendar year. Keep your books clean.

---

## 3. Get a Jules API token (5 min)

1. Visit <https://developers.google.com/jules/api> → start the alpha API flow.
2. Generate a key tied to the same Google account that has your Jules GitHub App installed.
3. Save as `JULES_API_TOKEN`.

---

## 4. Wire GitHub Actions secrets (5 min)

In the new repo, go to **Settings → Secrets and variables → Actions → New repository secret**. Add:

| Name | Value |
|---|---|
| `ALGORA_API_TOKEN` | from step 2 |
| `POLAR_API_TOKEN` | from step 2 |
| `BOUNTYHUB_API_TOKEN` | from step 2 |
| `JULES_API_TOKEN` | from step 3 |

Optional but recommended:
| `GH_BOT_PAT` | A GitHub PAT with `repo` scope used by Jules to push to *target* bounty repos when a fork PR is required. Scope it tight. |

---

## 5. Run a local sanity check (10 min)

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
ruff check .
```

All green? Good. If not, fix before continuing.

Then dry-run the picker against fixtures:

```bash
python -m engine.select --dry-run
```

(Returns "no picks today" because adapters are offline by default — that's correct.)

---

## 6. Enable the workflows (2 min)

GitHub disables Actions on new accounts after long inactivity. Visit the **Actions** tab in the repo and click **I understand my workflows, go ahead and enable them**.

---

## 7. First live run (manual) (15 min)

Trigger the daily-bounty-hunt workflow manually:

1. Repo → Actions → **Daily Bounty Hunt** → **Run workflow** → leave `top_k=1`.
2. Watch the logs in real time.
3. If it picks a bounty, Jules will be invoked and a PR will appear in the *target* repo within ~30 minutes.
4. Review the PR before it leaves draft state — for the first 5 PRs, you stay in the loop. After that, switch to draft-then-auto-ready.

If it returns "no picks today," check `data/no-pick-log.md` to understand what got filtered. Tune thresholds in `policies/acceptance-criteria.md` if needed.

---

## 8. Deploy the Stream B landing (10 min)

```bash
cd landing
npx vercel --prod
```

Update `index.html` Formspree endpoint *first*: replace `REPLACE_ME` with a real form action URL (Formspree free tier is fine to start).

Buy a domain (`ticketcloser.dev` is open as of writing — ~$15/yr on Cloudflare Registrar). Point Vercel at it. Done.

---

## 9. Bookmark these (1 min)

- Operating repo: <https://github.com/dunncarlin-bit/jules-bounty-network>
- Daily Hunt logs: `…/actions/workflows/daily-bounty-hunt.yml`
- Weekly review: `playbook/weekly-review.md` (regenerated Fridays)
- Live ledger: `data/ledger.csv`
- Stream B landing: (your Vercel URL)
- Risk register tripwires: `policies/risk-register.md`

---

## 10. The pause button

If anything goes sideways:

```bash
git switch main
echo "manual pause - $(date -u)" > data/PAUSED
git add data/PAUSED && git commit -m "[ledger] pause" && git push
```

The picker refuses to run while `data/PAUSED` exists. Resume by deleting the file and removing it via commit.

---

You're live. Move to `runbook/30-day-plan.md`.
