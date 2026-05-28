from engine.stock_models import StockCandidate
from engine.stock_score import score_stock


def test_score_stock_momentum():
    c = StockCandidate(
        symbol="NVDA",
        price=100.0,
        change_percent=5.0,
        volume=2000,
        avg_volume=1000,
        market_cap=2_000_000_000,
        has_options=True
    )
    scored = score_stock(c)
    assert scored.signal == "BUY"
    assert scored.score >= 3.0
    assert scored.target_price == 102.0
    assert scored.stop_loss == 99.0

def test_score_stock_risky():
    c = StockCandidate(
        symbol="PENY",
        price=1.0,
        change_percent=10.0,
        volume=1000,
        avg_volume=100,
        market_cap=10_000_000,
        has_options=False
    )
    scored = score_stock(c)
    assert not scored.is_tradable
