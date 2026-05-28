import csv
from pathlib import Path

from .notify import notify_stock_signal
from .platforms.alpaca import AlpacaAdapter
from .stock_models import StockLedgerEntry
from .stock_score import score_stock

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
STOCK_LEDGER_PATH = DATA_DIR / "stock_ledger.csv"

def ensure_ledger():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not STOCK_LEDGER_PATH.exists():
        with STOCK_LEDGER_PATH.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ts", "symbol", "side", "qty", "price", "total_usd", "status", "strategy", "pnl_usd", "notes"])

def log_signal(scored_stock):
    ensure_ledger()
    entry = StockLedgerEntry(
        ts=StockLedgerEntry.now_iso(),
        symbol=scored_stock.candidate.symbol,
        side=scored_stock.signal.lower(),
        qty=0, # Signal only
        price=scored_stock.candidate.price,
        total_usd=0,
        status="notified",
        strategy="momentum",
        notes=scored_stock.reason
    )
    with STOCK_LEDGER_PATH.open("a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            entry.ts, entry.symbol, entry.side, entry.qty,
            f"{entry.price:.2f}", f"{entry.total_usd:.2f}",
            entry.status, entry.strategy, "", entry.notes
        ])

def select_and_notify():
    adapter = AlpacaAdapter()

    # Risk Check
    daily_pnl = adapter.get_account_pnl()
    if daily_pnl <= -20.0:
        msg = f"⚠️ *Stream C: Daily Risk Limit Reached* (${daily_pnl:.2f}). Notifications paused."
        from .notify import send_telegram_message
        send_telegram_message(msg)
        return []

    candidates = adapter.fetch_candidates()
    picks = []

    for c in candidates:
        scored = score_stock(c)
        if scored.is_tradable:
            picks.append(scored)

    # Sort by score
    picks.sort(key=lambda x: x.score, reverse=True)

    top_picks = picks[:3]
    for p in top_picks:
        notify_stock_signal(p)
        log_signal(p)

    return top_picks

if __name__ == "__main__":
    select_and_notify()
