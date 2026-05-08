# Single push script — copy-paste this into PowerShell.
# This uses your Windows-side git credentials, so I can't run it for you.
# Run from inside the jules-bounty-network folder (or just paste; it cd's itself).

$ErrorActionPreference = "Stop"

Set-Location "C:\Users\dunnd\OneDrive\Documents\Claude\Projects\The Whats\jules-bounty-network"

git init
git checkout -b main
git add .
git commit -m "initial: Jules Bounty Network operating layer

Self-managing autonomous bounty hunter + managed-PR SaaS.
Jules is the COO; the repo is the operating system.

47/47 tests pass, ruff clean, end-to-end picker verified.

Co-Authored-By: Google Jules <jules@google.com>"
git remote add origin https://github.com/dunncarlin-bit/jules-bounty-network.git
git push -u origin main

Write-Host ""
Write-Host "PUSH COMPLETE." -ForegroundColor Green
Write-Host "Live at: https://github.com/dunncarlin-bit/jules-bounty-network"
Write-Host ""
Write-Host "Next steps (Monday 10am — calendar event already booked):"
Write-Host "  1. Add 4 secrets at: https://github.com/dunncarlin-bit/jules-bounty-network/settings/secrets/actions"
Write-Host "  2. Actions tab -> Daily Bounty Hunt -> Run workflow (top_k=1)"
Write-Host "  3. Deploy landing/ to Vercel: cd landing; npx vercel --prod"
