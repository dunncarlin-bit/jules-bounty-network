from __future__ import annotations

from .stock_models import ScoredStock, StockCandidate


def score_stock(c: StockCandidate) -> ScoredStock:
    score = 0.0
    signal = "NEUTRAL"
    reason_parts = []

    # Momentum Signal
    if c.change_percent > 3.0:
        score += 2.0
        reason_parts.append(f"Strong upward momentum ({c.change_percent:+.1f}%)")
        if c.volume > c.avg_volume * 1.5:
            score += 1.0
            reason_parts.append("High volume breakout")
        signal = "BUY"
    elif c.change_percent < -3.0:
        score += 2.0
        reason_parts.append(f"Strong downward momentum ({c.change_percent:+.1f}%)")
        if c.volume > c.avg_volume * 1.5:
            score += 1.0
            reason_parts.append("High volume breakdown")
        signal = "SHORT"

    # Liquidity & Risk
    if c.market_cap < 500_000_000:
        score -= 5.0 # Too risky for Stream C
        reason_parts.append("Low market cap / high risk")

    # Options Bonus
    if c.has_options:
        score += 0.5
        reason_parts.append("Options leverage available")

    # Final signal determination
    if score < 1.0:
        signal = "NEUTRAL"
        score = 0.0

    reason = "; ".join(reason_parts) if reason_parts else "No significant signal"

    # Simple target/stop logic (2% reward/risk)
    target_price = c.price * (1.02 if signal == "BUY" else 0.98 if signal == "SHORT" else 1.0)
    stop_loss = c.price * (0.99 if signal == "BUY" else 1.01 if signal == "SHORT" else 1.0)

    return ScoredStock(
        candidate=c,
        score=score,
        signal=signal,
        reason=reason,
        target_price=target_price,
        stop_loss=stop_loss,
        expected_return=2.0
    )
