"""
market_mapping.py — Map market data to SNT hub/shadow dominance (Delta)
=======================================================================
Delta applies SNT satellization to two markets:

  Crypto : hub = BTC (or the exchange's dominant asset), shadow = an altcoin.
           R(t) = price_BTC / price_alt (in a common quote, e.g. USD).
           b < 0 → altcoin gaining (alt season / leapfrog risk)
           b > 0 → BTC gaining dominance (BTC season)

  Bolsa  : hub = index (S&P 500 / IPC), shadow = an individual stock.
           R(t) = index_level / stock_price (rebased).
           b > 0 → stock lagging the index (being satellized)
           b < 0 → stock outperforming (leapfrog / breakout)

The former friction-expected b per market (0.60 crypto, 0.30 bolsa) was removed
on 2026-12-22: friction φ is left with almost no empirical support (see the root
README and reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md).
The engine now compares b against the pair's own past (delta_engine._baseline_b).
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

MARKETS = ("crypto", "stock_market")


@dataclass
class DominanceSeries:
    """A hub/shadow dominance ratio series ready for satellization fitting."""
    t: np.ndarray            # 1..n time index (bars since window start)
    ratio: np.ndarray        # hub/shadow dominance ratio
    hub: str
    shadow: str
    market: str              # "crypto" | "stock_market"


def _rebase(x: np.ndarray) -> np.ndarray:
    """Rebase a price series to its first value (avoids scale artifacts)."""
    x = np.asarray(x, dtype=float)
    if x.size == 0 or x[0] == 0:
        return x
    return x / x[0]


def build_dominance(
    hub_price: np.ndarray,
    shadow_price: np.ndarray,
    hub: str,
    shadow: str,
    market: str,
) -> DominanceSeries:
    """
    Build the dominance-ratio series R(t) = hub/shadow from two aligned,
    same-quote price series (e.g. both in USD). Prices are rebased first so
    the ratio starts at 1.0 and b measures relative drift, not level.
    """
    hub_price = np.asarray(hub_price, dtype=float)
    shadow_price = np.asarray(shadow_price, dtype=float)
    if hub_price.shape != shadow_price.shape:
        raise ValueError("hub and shadow price series must be the same length")
    if market not in MARKETS:
        raise ValueError(f"unknown market '{market}' (use crypto|stock_market)")

    ratio = _rebase(hub_price) / _rebase(shadow_price)
    t = np.arange(1, len(ratio) + 1, dtype=float)
    return DominanceSeries(t=t, ratio=ratio, hub=hub, shadow=shadow, market=market)
