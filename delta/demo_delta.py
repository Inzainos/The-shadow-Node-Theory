"""
demo_delta.py — offline end-to-end run of the Delta engine on real prices
=========================================================================
Uses the daily Binance closes versioned in the repo (data/), so it needs no
network. History stops at 2025-12-31, where the ASI exploration stopped.
2026-01-01 → 2026-08-30 is not a clean window: those prices were already
versioned, Delta read part of them on 2026-07-08 (the day the altcoin list was
chosen) and the crypto backcast used them. It can serve as a retrospective test;
the confirmatory one will use only data after the pre-registration seal.

Bolsa has no versioned prices here; run run_real_delta.py for it.

    python demo_delta.py
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from delta_engine import analyze_pair

CLOSES = Path(__file__).resolve().parent.parent / "data" / "binance_cierres_diarios.csv.gz"
CUTOFF = "2025-12-31"


def load_binance(symbols: list[str], until: str = CUTOFF) -> dict[str, pd.Series]:
    """Real daily USDT closes by date for symbols such as 'BTC', up to `until`."""
    df = pd.read_csv(CLOSES)
    df = df[df["fecha"] <= until]
    out = {}
    for sym in symbols:
        rows = df[df["par"] == f"{sym}USDT"]
        out[sym] = pd.Series(rows["close"].to_numpy(), dtype=float,
                             index=pd.DatetimeIndex(rows["fecha"])).sort_index()
    return out


def main() -> None:
    print(f"=== Delta engine — real Binance closes, last 180 days to {CUTOFF} ===\n")
    prices = load_binance(["BTC", "ETH", "TRX"])
    for alt in ("ETH", "TRX"):
        sig = analyze_pair(prices["BTC"].iloc[-180:], prices[alt].iloc[-180:],
                           hub="BTC", shadow=alt, market="crypto")
        print(f"[CRYPTO] BTC vs {alt}")
        for k, v in sig.to_dict().items():
            print(f"   {k:16s}: {v}")
        print()
    print("Demo complete — pipeline ran end-to-end with no exceptions.")


if __name__ == "__main__":
    main()
