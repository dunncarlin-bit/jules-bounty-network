from __future__ import annotations

import json
import os
import urllib.request
from collections.abc import Iterable
from datetime import datetime, timedelta

from ..stock_models import StockCandidate


class AlpacaAdapter:
    name = "alpaca"

    def __init__(self) -> None:
        self.api_key = os.getenv("APCA_API_KEY_ID")
        self.api_secret = os.getenv("APCA_API_SECRET_KEY")
        self.data_url = "https://data.alpaca.markets/v2"
        self.trade_url = "https://paper-api.alpaca.markets/v2" # Default to paper

    def _headers(self):
        return {
            "APCA-API-KEY-ID": self.api_key or "",
            "APCA-API-SECRET-KEY": self.api_secret or "",
            "User-Agent": "jules-bounty-network/0.1"
        }

    def fetch_candidates(self) -> Iterable[StockCandidate]:
        if not self.api_key or not self.api_secret:
            print("[alpaca] Missing API keys, returning empty list.")
            return []

        # For a real implementation, we would fetch a list of active symbols
        # and then their bars/quotes. For now, we use a set of popular high-momentum stocks.
        symbols = ["NVDA", "TSLA", "AAPL", "MSFT", "AMD", "META", "AMZN", "GOOGL", "NFLX", "COIN"]

        candidates = []
        for symbol in symbols:
            try:
                candidate = self._get_stock_data(symbol)
                if candidate:
                    candidates.append(candidate)
            except Exception as e:
                print(f"[alpaca] Failed to fetch data for {symbol}: {e}")

        return candidates

    def _get_stock_data(self, symbol: str) -> StockCandidate | None:
        # Get latest bar
        bar_url = f"{self.data_url}/stocks/bars/latest?symbols={symbol}"
        req = urllib.request.Request(bar_url, headers=self._headers())
        with urllib.request.urlopen(req, timeout=10) as r:
            bar_data = json.loads(r.read())

        if not bar_data.get("bars") or symbol not in bar_data["bars"]:
            return None

        bar = bar_data["bars"][symbol]
        price = float(bar.get("c", 0))

        # Get yesterday's close for change %
        yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
        hist_url = f"{self.data_url}/stocks/bars?symbols={symbol}&timeframe=1Day&start={yesterday}&limit=2"
        req_hist = urllib.request.Request(hist_url, headers=self._headers())
        with urllib.request.urlopen(req_hist, timeout=10) as r:
            hist_data = json.loads(r.read())

        prev_close = price
        if hist_data.get("bars") and symbol in hist_data["bars"] and len(hist_data["bars"][symbol]) > 0:
            prev_close = float(hist_data["bars"][symbol][0].get("c", price))

        change_pct = ((price - prev_close) / prev_close) * 100 if prev_close != 0 else 0

        # Mocking some data that requires more complex queries for the sake of the MVP
        return StockCandidate(
            symbol=symbol,
            price=price,
            change_percent=change_pct,
            volume=float(bar.get("v", 0)),
            avg_volume=float(bar.get("v", 0)), # Heuristic
            market_cap=1_000_000_000, # Placeholder
            has_options=True
        )

    def get_account_pnl(self) -> float:
        """Returns the daily profit/loss from the account."""
        try:
            url = f"{self.trade_url}/account"
            req = urllib.request.Request(url, headers=self._headers())
            with urllib.request.urlopen(req, timeout=10) as r:
                data = json.loads(r.read())
                equity = float(data.get("equity", 0))
                last_equity = float(data.get("last_equity", 0))
                return equity - last_equity
        except Exception:
            return 0.0
