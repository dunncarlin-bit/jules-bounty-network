from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime

try:
    from datetime import UTC
except ImportError:
    UTC = UTC

@dataclass(frozen=True)
class StockCandidate:
    symbol: str
    price: float
    change_percent: float
    volume: float
    avg_volume: float
    market_cap: float
    short_ratio: float | None = None
    has_options: bool = False
    volatility: float | None = None

    def to_dict(self) -> dict:
        return asdict(self)

@dataclass
class ScoredStock:
    candidate: StockCandidate
    score: float
    signal: str  # "BUY" | "SELL" | "SHORT" | "COVER"
    reason: str
    target_price: float
    stop_loss: float
    expected_return: float

    @property
    def is_tradable(self) -> bool:
        return self.score > 0

    def explain(self) -> str:
        c = self.candidate
        return (f"[{self.signal}] {c.symbol} @ ${c.price:.2f} (Score: {self.score:.1f})\n"
                f"  Reason: {self.reason}\n"
                f"  Target: ${self.target_price:.2f}, Stop: ${self.stop_loss:.2f}")

@dataclass
class StockLedgerEntry:
    """One row in data/stock_ledger.csv."""
    ts: str
    symbol: str
    side: str  # "buy" | "sell" | "short" | "cover"
    qty: float
    price: float
    total_usd: float
    status: str  # "notified" | "executed" | "closed"
    strategy: str
    pnl_usd: float | None = None
    notes: str = ""

    @staticmethod
    def now_iso() -> str:
        return datetime.now(UTC).isoformat(timespec="seconds")
