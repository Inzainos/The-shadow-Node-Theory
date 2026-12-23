# Delta — Crypto & Market Prediction Model

**Status:** core implemented (v0.1) · **Owner:** Elán Zainos Corona / Fractal Core Research

Delta is an **independent** SNT-based signal engine for crypto and equity
markets, built on the Shadow Node Theory satellization metric. It reuses the SNT correlation logic (ported
self-contained here — no cross-repo dependency), with the **Omega** platform
(Ω(t)) as conceptual precursor.

## Idea

Map each market to an SNT hub/shadow pair and fit the dominance law
`R(t) = a·t^b`:

- **Crypto:** hub = BTC, shadow = altcoin. `b > 0` → BTC season; `b < 0` → alt
  season / leapfrog.
- **Bolsa:** hub = index (S&P 500 / IPC), shadow = a stock. `b > 0` → stock
  being satellized (lagging); `b < 0` → breakout / leapfrog.

The latest rolling `b` (30 sessions) is then compared with the **pair's own
earlier rolling `b`**: the anomaly is their difference in robust deviations.
Until 2026-12-22 it was compared with a friction-expected `b` (0.60 crypto,
0.30 bolsa). That prior was removed because friction φ is left with almost no
empirical support (root README, epidemic-pole commensurability test).

Prices are aligned **by date**. Unfinished bars are dropped.

## Modules

| File | Role |
|---|---|
| `snt_market_core.py` | Satellization fit `R(t)=a·t^b`, regime classification, rolling-b |
| `market_mapping.py` | Map crypto/bolsa price series → hub/shadow dominance ratio |
| `asi_market.py` | Exploratory Atomic Sovereignty Index of the shadow (informative only) |
| `delta_engine.py` | Full pipeline → `DeltaSignal` (b, regime, anomaly, leapfrog, direction, confidence) |
| `demo_delta.py` | Offline end-to-end run on the real Binance closes versioned in `data/` |
| `data_adapters.py` | Real daily closes indexed by date, no API key (CoinGecko crypto + Yahoo Finance bolsa) |
| `run_real_delta.py` | Real-data run → `real_delta_signals.json` (BTC vs top-10 alts; S&P 500 + IPC) |
| `notebooks/` | Jupyter launcher (`delta_launcher.ipynb`) |

## Run

```bash
cd delta
python demo_delta.py     # real Binance closes, no network
```

Other feeds plug in at `delta_engine.analyze_pair(hub_price, shadow_price, ...)`
as `pd.Series` indexed by date.

## ASI for markets (exploratory)

`ASI = (δH · α) / F`, over the last 90 sessions. All estimates use only the 60
sessions before the day being classified.

| Piece | Definition for a pair |
|---|---|
| Event | The shadow moves more than 0.5 of its own volatility. Quiet days are not events |
| Autonomous event | The part of the move not explained by the hub (`r − β·h`) is larger than the part that is (`β·h`) |
| α | Autonomous events / events |
| δH | Entropy of 4 event types (up/down × large/normal), normalized to 0..1 |
| F | `tanh(CV/2)` of the daily move sizes |

What the exploration showed (269 non-overlapping windows, 10 altcoins vs BTC,
history up to 2025-12-31; `reconstruction_real/code/asi_mercado_exploracion.py`):

- ASI is almost entirely α (Spearman 0.92); δH barely varies.
- It resembles `1 − R²` against BTC (0.72), a standard measure that is also more
  stable from one window to the next (0.45 vs 0.31). **`1 − R²` is the baseline
  ASI has to beat**; both are reported side by side.
- Nothing about future returns was computed. ASI has no predictive evidence here,
  no threshold, and does not touch `direction` or `confidence`.

**Step 0 (2026-12-22): ASI stays descriptive.** In an exploratory test with the
plan committed before any computation (22 quarterly cuts 2020–2025, every USDT
pair with 151 closes), ASI did not predict which pairs fall into the worst third
of 3-month returns better than `1 − R²`, nor improve a `1 − R² + volatility +
prior drawdown` model out of sample. Both autonomy measures pointed the opposite
way: higher ASI went with a slightly higher chance of the worst third (mean AUC
0.449). No pre-registration is sealed
(`reconstruction_real/audits/RESULTADOS_ASI_PASO0_2026-12-22.md`).

**2026-01-01 → 2026-08-30 is not a clean window.** ASI was not explored on it,
but those prices were already versioned in `data/binance_cierres_diarios.csv.gz`,
Delta read part of them on 2026-07-08 (the same day the altcoin list was chosen)
and the crypto backcast used them (`reconstruction_real/audits/BACKCAST_PROSPECTIVA_2026-10-26.md`).
It can serve as a retrospective test; the confirmatory test will use only data
after the pre-registration seal.

## Scope & caveats

- Descriptive/decision-support signal, **not financial advice** and not a
  guarantee — `b` describes the direction and speed of dominance, read alongside
  the friction null. Position sizing / risk management are out of scope here.
- The sign of `b` failed as a predictor of direction in two pre-registered SNT
  tests, worse than the majority class (BIS 44.2 % vs 66.5 %; Energy 58.9 % vs
  66.7 %). Read `direction` as a description of the window, not a forecast.
- `confidence` is a heuristic score, not a calibrated probability.
- `anomaly_score` rests on a short history: the earlier rolling windows overlap and
  span about 5 independent ones in crypto (180 sessions) and 3 in bolsa (126). Large
  values, such as NVDA 9.6 in the versioned run, say the change is big for that short
  history, not how rare it is. `confidence` caps the term at 3.
- Independent of the Omega codebase (own data, pipeline, lifecycle); the SNT
  engine logic is ported here rather than imported.

## Real data

`data_adapters.py` + `run_real_delta.py` fetch **real historical daily closes
with no API key**:

- Crypto → CoinGecko (`/coins/{id}/market_chart`), BTC hub vs top-10 alts.
- Bolsa → Yahoo Finance (`/v8/finance/chart`), S&P 500 (`^GSPC`) + US caps and
  IPC (`^MXX`) + BMV emisoras.

```bash
cd delta
python run_real_delta.py   # writes real_delta_signals.json (23 signals)
```

`real_delta_signals.json` holds the latest run (signals only — no raw prices).
`as_of` is the last session used. In crypto it is the date of CoinGecko's 00:00 UTC
snapshot, i.e. the previous day's close (2026-12-23 = close of the 22nd); Binance
dates that same close as the 22nd. In bolsa it is the last date with a close in
both the index and the stock.

## Roadmap

- [x] Real data adapters (CoinGecko crypto + Yahoo Finance bolsa, no keys).
- [x] Date alignment and exploratory ASI.
- [x] Exploratory test of ASI against `1 − R²` (step 0, 2026-12-22): did not pass;
  ASI stays descriptive and no pre-registration is sealed.
- [ ] Multi-shadow (N-Body) view: one hub vs a basket of shadows.
- [ ] Backtest harness against historical series.
- [ ] ACO-A collapse layer (Δ) for drawdown/collapse regimes.

Base theory: Shadow Node Theory / ACO-A (see `../papers/`, `../reconstruction_real/`).
Tracked in Asana and Notion.
