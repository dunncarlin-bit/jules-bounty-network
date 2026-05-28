# Jules Bounty Network

> A self-managing GitHub repository where **Google Jules is the COO**. Jules picks bounties, ships PRs, books revenue, and updates its own operating policies.

[![Daily Hunt](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/daily-bounty-hunt.yml/badge.svg)](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/daily-bounty-hunt.yml)
[![Stream C](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/stream-c.yml/badge.svg)](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/stream-c.yml)
[![Weekly Report](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/weekly-report.yml/badge.svg)](https://github.com/dunncarlin-bit/jules-bounty-network/actions/workflows/weekly-report.yml)

---

## What this is

A three-stream autonomous business:

| Stream | Product | Customer | How it makes money |
|---|---|---|---|
| **A** | OSS Bounty Hunting | Bounty platforms | Jules picks issues with high EV, ships PRs, collects bounties |
| **B** | TicketCloser | Startups | Managed-PR SaaS; billed per merged PR |
| **C** | Stock Watcher | Internal | Momentum-based stock/options alerts with $20 daily risk cap |

Stream A/B fund operations. Stream C identifies high-profit trading avenues via Alpaca.

## Quickstart (Stream C - Stock Watcher)

To enable Stream C notifications, you must set the following GitHub Secrets:

1.  **Alpaca Keys**: `APCA_API_KEY_ID` and `APCA_API_SECRET_KEY` (Get from [Alpaca](https://alpaca.markets)).
2.  **Telegram Bot**: `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`.
    -   **Bot Token**: Message [@BotFather](https://t.me/botfather) on Telegram to create a bot.
    -   **Chat ID**: Message [@userinfobot](https://t.me/userinfobot) to get your ID.

**Note:** Ensure this repository is set to **PRIVATE** to protect your API keys and trading signals.

## How it works

1.  **`AGENT.md`**: Jules' operating manual. Now includes Stream C risk management rules.
2.  **`engine/select_stocks.py`**: Hourly selector for Stream C that scores momentum/volume.
3.  **`engine/notify.py`**: Sends formatted alerts to Telegram with Target and Stop Loss prices.
4.  **`data/stock_ledger.csv`**: Tracks all notified signals and daily risk usage.

## Repo layout (New Stream C Additions)

```
jules-bounty-network/
├── engine/
│   ├── platforms/
│   │   └── alpaca.py          # Alpaca API adapter
│   ├── stock_models.py        # Stream C data structures
│   ├── stock_score.py         # Momentum scoring logic
│   ├── select_stocks.py       # Stream C orchestration
│   └── notify.py              # Telegram notification utility
├── policies/
│   └── stream-c.md            # Stream C risk policy
└── .github/workflows/
    └── stream-c.yml           # Hourly watcher workflow
```

## License

MIT. The ledger and private trading data are gitignored or protected by repo privacy.

## Contact

Built and operated by Darrington Dunn with Google Jules as the autonomous operator.
