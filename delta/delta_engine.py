"""
delta_engine.py — Delta prediction engine (crypto & bolsa)
==========================================================
Independent SNT-based signal engine. Given two price series indexed by date for
a hub/shadow pair, it aligns them by date and:

  1. builds the dominance ratio R(t) = hub/shadow (market_mapping),
  2. fits R(t) = a·t^b (snt_market_core),
  3. compares the latest rolling b against the pair's own earlier rolling b,
  4. tracks the rolling b to flag regime shifts / leapfrogs,
  5. emits a directional signal with a confidence that grows with fit quality
     and with how unusual the latest b is for that pair.

This is a descriptive/decision-support signal, NOT financial advice and NOT a
guarantee — b describes the *direction and speed* of dominance. In two
pre-registered SNT tests (BIS, Energy) the sign of b predicted direction worse
than the majority class. Position sizing / risk management are out of scope.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any, Optional

import numpy as np
import pandas as pd

from asi_market import compute_asi
from data_adapters import align_pair
from market_mapping import DominanceSeries, build_dominance
from snt_market_core import (
    DominanceRegime,
    SatellizationResult,
    fit_satellization,
    rolling_b,
)


@dataclass
class DeltaSignal:
    market: str
    hub: str
    shadow: str
    b: float
    regime: str
    r_squared: float
    p_value: float
    b_recent: Optional[float]     # b of the latest rolling window
    baseline_b: Optional[float]   # median rolling b of the pair's earlier windows
    anomaly_score: Optional[float]  # |b_recent - baseline_b| in robust deviations
    leapfrog: bool                # rolling b crossed from + to strongly -
    direction: str                # "hub_dominates" | "shadow_leapfrog" | "balanced"
    confidence: float             # 0..1
    n_observations: int
    as_of: str                    # last session used (ISO date)
    # Exploratory, informative only: not used by direction or confidence.
    asi: Optional[float] = None
    asi_delta_h: Optional[float] = None
    asi_alpha: Optional[float] = None
    asi_f: Optional[float] = None
    one_minus_r2: Optional[float] = None   # baseline ASI has to beat

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _baseline_b(
    bhist: list[Optional[float]], window: int,
) -> tuple[Optional[float], Optional[float], Optional[float]]:
    """(latest b, median earlier b, |difference| in robust deviations).

    Every b compared here comes from windows of the same length, because b
    changes with the window. Earlier windows sharing sessions with the latest
    one are left out. The deviation is 1.4826·MAD. Values are None when the
    history does not hold at least `window` earlier windows.
    """
    recent = bhist[-1] if bhist else None
    past = [x for x in bhist[:-window] if x is not None]
    if recent is None or len(past) < window:
        return recent, None, None
    median = float(np.median(past))
    mad = 1.4826 * float(np.median(np.abs(np.asarray(past) - median)))
    return recent, median, abs(recent - median) / mad if mad > 0 else None


def _detect_leapfrog(bhist: list[Optional[float]]) -> bool:
    """A leapfrog: b was clearly positive earlier and turned clearly negative."""
    vals = [x for x in bhist if x is not None]
    if len(vals) < 4:
        return False
    early = np.nanmean(vals[: len(vals) // 2])
    late = np.nanmean(vals[len(vals) // 2:])
    return bool(early > 0.1 and late < -0.1)


def _direction(b: float, leapfrog: bool) -> str:
    if leapfrog or b <= -0.1:
        return "shadow_leapfrog"
    if b > 0.05:
        return "hub_dominates"
    return "balanced"


def _confidence(fit: SatellizationResult, anomaly: Optional[float]) -> float:
    """Fit quality (R², significance) plus anomaly size, full at 3 deviations.

    A heuristic 0..1 score, not a calibrated probability.
    """
    sig = 1.0 if fit.p_value < 0.05 else 0.5
    anomaly_term = 0.0 if anomaly is None else min(anomaly / 3.0, 1.0)
    conf = 0.5 * max(fit.r_squared, 0.0) + 0.3 * anomaly_term + 0.2 * sig
    return round(min(max(conf, 0.0), 1.0), 3)


def analyze_pair(
    hub_price: pd.Series,
    shadow_price: pd.Series,
    hub: str,
    shadow: str,
    market: str,
    rolling_window: int = 30,
    fit_bars: Optional[int] = None,
) -> DeltaSignal:
    """
    Run the full Delta pipeline on one hub/shadow pair and emit a signal.

    Prices are pd.Series indexed by date and are aligned by date here. `b` is
    fitted on the last `fit_bars` common sessions (all of them if None); the
    earlier ones only feed the ASI warm-up.
    """
    hub_all, shadow_all = align_pair(hub_price, shadow_price)
    asi = compute_asi(hub_all, shadow_all)
    hub_fit, shadow_fit = (hub_all, shadow_all) if fit_bars is None else (
        hub_all.iloc[-fit_bars:], shadow_all.iloc[-fit_bars:])
    dom: DominanceSeries = build_dominance(
        hub_fit.to_numpy(), shadow_fit.to_numpy(), hub, shadow, market)
    fit = fit_satellization(dom.t, dom.ratio)

    window = min(rolling_window, max(3, len(dom.ratio) // 2))
    bhist = rolling_b(dom.ratio, window=window)
    b_recent, baseline, anomaly = _baseline_b(bhist, window)
    leapfrog = _detect_leapfrog(bhist)

    return DeltaSignal(
        market=market,
        hub=hub,
        shadow=shadow,
        b=fit.b,
        regime=fit.regime.value if isinstance(fit.regime, DominanceRegime) else str(fit.regime),
        r_squared=fit.r_squared,
        p_value=fit.p_value,
        b_recent=b_recent,
        baseline_b=None if baseline is None else round(baseline, 4),
        anomaly_score=None if anomaly is None else round(anomaly, 4),
        leapfrog=leapfrog,
        direction=_direction(fit.b, leapfrog),
        confidence=_confidence(fit, anomaly),
        n_observations=fit.n_observations,
        as_of=hub_all.index[-1].date().isoformat(),
        asi=asi.asi if asi else None,
        asi_delta_h=asi.delta_h if asi else None,
        asi_alpha=asi.alpha if asi else None,
        asi_f=asi.f if asi else None,
        one_minus_r2=asi.one_minus_r2 if asi else None,
    )
