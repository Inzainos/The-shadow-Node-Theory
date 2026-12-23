"""
asi_market.py — Atomic Sovereignty Index for a hub/shadow market pair (Delta)
=============================================================================
ASI = (δH · α) / F        (docs/GLOSARIO_SNT.md, "ASI — fórmula")

EXPLORATORY. ASI is a definition, not a validated result. It is reported next
to the Delta signal and changes neither its direction nor its confidence.
There is no sovereignty threshold here (the documents cite both 1 and 0.167).

What counts as an event, for the daily log-return r of the shadow and h of the
hub. Every estimate uses only the 60 sessions BEFORE the day being classified:

  event        |r| > 0.5 · σ_r            quiet days are not events
  drag         β · h                      part of the move explained by the hub
  own part     r − β · h
  autonomous   |own part| > |drag|
  type         {up, down} × {large: |r| > 1.5 · σ_r, normal}  → 4 types

Over the last 90 sessions:

  δH  Shannon entropy of the 4 event types, divided by log(4)  → 0..1
  α   autonomous events / events                               → 0..1
  F   tanh(CV / 2), CV = std(|r|) / mean(|r|)

`one_minus_r2` (1 − R² of r on h, same window) is reported as the baseline that
ASI has to beat. On BTC pairs up to 2025-12-31 ASI tracked α almost entirely
(Spearman 0.92) and 1 − R² closely (0.72); see delta/README.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import numpy as np
import pandas as pd

from data_adapters import align_pair

BETA_WINDOW = 60       # sessions used to estimate β and σ_r
ASI_WINDOW = 90        # sessions the index is computed over
EVENT_SIGMAS = 0.5
LARGE_SIGMAS = 1.5
N_TYPES = 4
MIN_PRICES = BETA_WINDOW + ASI_WINDOW + 1


@dataclass
class AsiResult:
    asi: float
    delta_h: float
    alpha: float
    f: float
    one_minus_r2: float
    n_events: int
    start: str             # first and last session of the window (ISO dates)
    end: str


def classify_days(hub: pd.Series, shadow: pd.Series) -> pd.DataFrame:
    """One row per session with its event flag, origin and type."""
    hub, shadow = align_pair(hub, shadow)
    h = np.log(hub).diff()
    r = np.log(shadow).diff()
    beta = (r.rolling(BETA_WINDOW).cov(h) / h.rolling(BETA_WINDOW).var()).shift(1)
    sigma = r.rolling(BETA_WINDOW).std().shift(1)
    days = pd.DataFrame({"r": r, "h": h, "drag": beta * h, "sigma": sigma})
    days = days.replace([np.inf, -np.inf], np.nan).dropna()
    days["event"] = days["r"].abs() > EVENT_SIGMAS * days["sigma"]
    own = (days["r"] - days["drag"]).abs()
    days["autonomous"] = days["event"] & (own > days["drag"].abs())
    days["up"] = days["r"] > 0
    days["large"] = days["r"].abs() > LARGE_SIGMAS * days["sigma"]
    return days


def compute_asi(hub: pd.Series, shadow: pd.Series) -> Optional[AsiResult]:
    """ASI over the last ASI_WINDOW sessions; None if it cannot be computed."""
    days = classify_days(hub, shadow)
    if len(days) < ASI_WINDOW:
        return None
    w = days.iloc[-ASI_WINDOW:]
    events = w[w["event"]]
    size = w["r"].abs()
    if events.empty or size.std() == 0 or w["h"].std() == 0:
        return None
    share = events.groupby(["up", "large"]).size().to_numpy() / len(events)
    delta_h = float(abs((share * np.log(share)).sum()) / np.log(N_TYPES))
    alpha = float(events["autonomous"].mean())
    f = float(np.tanh(size.std() / size.mean() / 2))
    r2 = float(np.corrcoef(w["r"], w["h"])[0, 1] ** 2)
    return AsiResult(
        asi=round(delta_h * alpha / f, 4),
        delta_h=round(delta_h, 4),
        alpha=round(alpha, 4),
        f=round(f, 4),
        one_minus_r2=round(1.0 - r2, 4),
        n_events=int(len(events)),
        start=w.index[0].date().isoformat(),
        end=w.index[-1].date().isoformat(),
    )
