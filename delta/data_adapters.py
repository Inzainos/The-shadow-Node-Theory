"""
data_adapters.py — real market-data adapters for Delta
======================================================
Fetches real historical daily closes with no API key required:

  Crypto : CoinGecko  /coins/{id}/market_chart   (USD daily prices)
  Bolsa  : Yahoo Finance /v8/finance/chart/{sym}  (daily closes)

Both return {symbol -> pd.Series of closes indexed by calendar date}. Pairs are
aligned BY DATE (inner join, see align_pair), never by position: if one symbol
misses a session, positional trimming would shift every earlier bar and pair the
hub of one day with the shadow of another.

Unfinished bars are dropped: CoinGecko appends an intraday point for the current
day, and Yahoo returns the live bar while the session is open.

No credentials are stored or required. Network only; nothing is written here.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd

_UA = {"User-Agent": "Mozilla/5.0 (Delta/0.1; SNT research)"}

# CoinGecko ids: BTC hub + top-10 non-stablecoin alts
CRYPTO_HUB = "bitcoin"
CRYPTO_SHADOWS = [
    "ethereum", "ripple", "binancecoin", "solana", "dogecoin",
    "cardano", "tron", "chainlink", "avalanche-2", "polkadot",
]

# Bolsa: index hub + shadow tickers (Yahoo symbols)
US_HUB = "^GSPC"
US_SHADOWS = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA"]
MX_HUB = "^MXX"
MX_SHADOWS = ["AMXB.MX", "WALMEX.MX", "GFNORTEO.MX", "FEMSAUBD.MX",
              "GMEXICOB.MX", "CEMEXCPO.MX"]

DAY_MS = 86_400_000


def _get(url: str, timeout: int = 30, retries: int = 4) -> bytes:
    """GET with retry/backoff on HTTP 429 (rate limit), honoring Retry-After."""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=_UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < retries - 1:
                wait = int(exc.headers.get("Retry-After", 0) or 0) or (10 * (attempt + 1))
                time.sleep(wait)
                continue
            raise
    raise RuntimeError("unreachable")


def _dated(dates: list, closes: list) -> pd.Series:
    """Series of closes on a unique, sorted, timezone-free daily index."""
    out = pd.Series(closes, index=pd.DatetimeIndex(dates), dtype=float)
    out = out[out.notna() & (out > 0)]
    return out[~out.index.duplicated(keep="first")].sort_index()


def fetch_crypto(coin_id: str, days: int = 180) -> pd.Series:
    """Daily USD prices (00:00 UTC snapshots) for a CoinGecko coin id.

    The date is that of the snapshot. The trailing point is the price at request
    time, not a close, and is dropped unless it falls exactly on 00:00 UTC.
    """
    url = (f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
           f"?vs_currency=usd&days={days}&interval=daily")
    data = json.loads(_get(url))
    pts = [p for p in data.get("prices", []) if p and p[1] is not None]
    if pts and pts[-1][0] % DAY_MS:
        pts = pts[:-1]
    dates = [pd.Timestamp(p[0], unit="ms").normalize() for p in pts]
    return _dated(dates, [p[1] for p in pts])


def fetch_yahoo(symbol: str, rng: str = "1y") -> pd.Series:
    """Daily closes for a Yahoo Finance symbol, dated in exchange local time."""
    sym = urllib.parse.quote(symbol)
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
           f"?interval=1d&range={rng}")
    data = json.loads(_get(url))
    result = data["chart"]["result"][0]
    meta = result.get("meta", {})
    stamps = list(result["timestamp"])
    closes = list(result["indicators"]["quote"][0]["close"])
    session = meta.get("currentTradingPeriod", {}).get("regular", {})
    if stamps and session and session["start"] <= stamps[-1] and time.time() < session["end"]:
        stamps, closes = stamps[:-1], closes[:-1]   # live bar, not a close
    offset = int(meta.get("gmtoffset", 0))
    dates = [pd.Timestamp(ts + offset, unit="s").normalize() for ts in stamps]
    return _dated(dates, closes)


def align_pair(hub: pd.Series, shadow: pd.Series) -> tuple[pd.Series, pd.Series]:
    """Keep only the dates present in BOTH series (inner join on the calendar)."""
    for name, x in (("hub", hub), ("shadow", shadow)):
        if not isinstance(getattr(x, "index", None), pd.DatetimeIndex):
            raise TypeError(f"{name} must be a pd.Series indexed by date")
    both = pd.concat([hub.rename("hub"), shadow.rename("shadow")],
                     axis=1, join="inner").dropna().sort_index()
    return both["hub"], both["shadow"]


def fetch_crypto_universe(days: int = 180, pause: float = 6.0) -> dict[str, pd.Series]:
    """Fetch BTC hub + all alt shadows. Small pause between calls (rate limits)."""
    out: dict[str, pd.Series] = {}
    for cid in [CRYPTO_HUB] + CRYPTO_SHADOWS:
        try:
            out[cid] = fetch_crypto(cid, days)
        except Exception as exc:  # noqa: BLE001 — one bad symbol shouldn't kill the run
            print(f"[warn] crypto fetch failed for {cid}: {exc}")
        time.sleep(pause)
    return out


def fetch_bolsa_universe(hub: str, shadows: list[str], rng: str = "1y",
                         pause: float = 0.5) -> dict[str, pd.Series]:
    """Fetch one index hub + its shadow tickers from Yahoo."""
    out: dict[str, pd.Series] = {}
    for sym in [hub] + shadows:
        try:
            out[sym] = fetch_yahoo(sym, rng)
        except Exception as exc:  # noqa: BLE001
            print(f"[warn] yahoo fetch failed for {sym}: {exc}")
        time.sleep(pause)
    return out
