# landing/ — Stream B marketing site

Single-file static landing for **TicketCloser**, the managed-PR product. Deployable to Vercel/Cloudflare/Netlify with zero build step.

## Deploy in 60 seconds (Vercel)

```bash
npm i -g vercel
cd landing
vercel --prod
```

Or drag-drop the folder into Cloudflare Pages.

## What's wired

- `index.html` — single-file landing, no build, no JS framework, vanilla CSS variables.
- `security.html` — security one-pager mirroring `/SECURITY.md`.
- `vercel.json` — security headers + clean-URL rewrite for `/security`.
- The "proof of work" section pulls live merged PRs from `data/ledger.csv` on the public `main` branch via raw.githubusercontent.com.

## What to swap before publishing

1. **Formspree endpoint** in `index.html` — replace `REPLACE_ME` with your Formspree (or ConvertKit / Loops / Customer.io) form action URL.
2. **Domain** — set up `ticketcloser.dev` (or whatever) and point Vercel at it. Domain budget: ~$15/yr.
3. **Open Graph image** — add a `<meta property="og:image">` with a generated 1200×630 PNG once we have a brand mark.

## What NOT to do

- Don't add tracking pixels until we have a privacy policy live.
- Don't gate the FAQ behind email — friction kills conversions early.
- Don't lie. The "no-merge-no-charge" promise is load-bearing; honor it without exception.
