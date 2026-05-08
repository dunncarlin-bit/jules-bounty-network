# Push Instructions — get this live

Follow these in order. Total time: ~5 minutes once accounts are ready.

## 1. Create the GitHub repo

```powershell
cd "C:\Users\dunnd\OneDrive\Documents\Claude\Projects\The Whats\jules-bounty-network"
git init
git checkout -b main
git add .
git commit -m "initial: Jules Bounty Network operating layer"
```

Then create the repo on GitHub (web UI or `gh`):

```powershell
gh repo create dunncarlin-bit/jules-bounty-network --public --source . --remote origin --push
```

If `gh` isn't installed: create the repo at <https://github.com/new>, name it `jules-bounty-network`, then:

```powershell
git remote add origin https://github.com/dunncarlin-bit/jules-bounty-network.git
git push -u origin main
```

## 2. Configure secrets

Repo → **Settings → Secrets and variables → Actions** → add the four secrets listed in `runbook/day0-setup.md` step 4.

## 3. Enable Actions

Repo → **Actions** tab → enable workflows.

## 4. First manual run

**Actions → Daily Bounty Hunt → Run workflow** (with `top_k=1`).

## 5. Deploy the landing page

```powershell
cd landing
npx vercel --prod
```

Replace the `REPLACE_ME` Formspree endpoint in `landing/index.html` first.

## 6. Send yourself the proof

Within 24h of first PR, post the merged PR link to:
- Personal LinkedIn: "Built an autonomous AI business this weekend. First PR is live."
- IndieHackers: same
- Show HN: link the operating repo, not the landing page

You're live.
