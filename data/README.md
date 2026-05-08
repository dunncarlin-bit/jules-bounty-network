# /data — source of truth

**Jules-edited only.** Humans should only ever read these files. If you need to correct a row, file an issue tagged `data-fix` and let Jules patch via PR — auditability matters.

## Files

- `ledger.csv` — every state change (claimed → submitted → merged|rejected).
- `claimed.csv` — open claims (Jules will close out when status moves).
- `rejected.csv` — lessons; copy each into `docs/lessons-learned.md` weekly.
- `claim-queue.json` (gitignored) — daily picker output, consumed by Jules.
- `no-pick-log.md` — generated when filters reject all candidates.
- `PAUSED` (gitignored) — touch this file to halt the cron immediately.
- `tripwire-ack.txt` (gitignored) — human acknowledgement that a tripwire was reviewed.

## Schema (ledger.csv)

| Column | Notes |
|---|---|
| `ts` | ISO 8601 UTC |
| `platform` | `algora` \| `polar` \| `bountyhub` |
| `issue_url` | upstream issue |
| `repo_full_name` | `owner/repo` |
| `bounty_usd` | declared bounty value |
| `status` | `claimed` \| `submitted` \| `merged` \| `rejected` \| `withdrawn` |
| `pr_url` | filled at `submitted` |
| `payout_usd` | filled at `merged` |
| `notes` | free text |

The most recent row per `issue_url` wins.
