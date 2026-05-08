"""Jules Bounty Network — selection + scoring + submission engine.

Public API:
    score.compute_ev(bounty)      -> float
    select.pick_top(candidates)   -> list[Bounty]
    ledger.log(...)               -> None
    platforms.algora.fetch()      -> list[Bounty]
"""

__version__ = "0.1.0"
