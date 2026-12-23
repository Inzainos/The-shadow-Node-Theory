"""Delta: alineación por fecha e ASI de mercado, sobre cierres REALES de Binance.

Solo se usa historia hasta 2025-12-31, donde se detuvo la exploración del ASI.
2026-01-01 → 2026-08-30 no es una ventana limpia: los datos ya estaban versionados,
Delta leyó parte el 2026-07-08 (el día en que se eligió la lista de altcoins) y el
backcast de cripto la usó. Sirve como prueba retrospectiva; la confirmatoria usará
solo datos posteriores al sello del preregistro.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "delta"))

import asi_market  # noqa: E402
import data_adapters  # noqa: E402
from delta_engine import _baseline_b, analyze_pair  # noqa: E402
from demo_delta import load_binance  # noqa: E402
from snt_market_core import rolling_b  # noqa: E402


@pytest.fixture(scope="module")
def precios():
    p = load_binance(["BTC", "ETH", "TRX"])
    return {k: v.iloc[-250:] for k, v in p.items()}


def test_datos_se_detienen_en_2025(precios):
    for s in precios.values():
        assert s.index.max() == pd.Timestamp("2025-12-31")


def test_alinea_por_fecha_y_no_por_posicion(precios):
    btc, eth = precios["BTC"], precios["ETH"]
    falta = eth.index[-20]
    hub, sombra = data_adapters.align_pair(btc, eth.drop(falta))
    assert hub.index.equals(sombra.index)
    assert falta not in hub.index and len(hub) == len(btc) - 1
    # Cada cierre conserva su día.
    assert (hub == btc.loc[hub.index]).all() and (sombra == eth.loc[hub.index]).all()
    # Por posición (lo que hacía Delta) el hub queda corrido un día antes del hueco.
    por_posicion = btc.iloc[-(len(eth) - 1):]
    assert por_posicion.index[0] != eth.drop(falta).index[0]


def test_series_sin_fecha_se_rechazan(precios):
    with pytest.raises(TypeError):
        data_adapters.align_pair(precios["BTC"].to_numpy(), precios["ETH"].to_numpy())


def test_asi_coincide_con_calculo_independiente(precios):
    """Recalcula la última ventana día por día, con bucles y sin pandas."""
    btc, eth = precios["BTC"].to_numpy(), precios["ETH"].to_numpy()
    h, r = np.diff(np.log(btc)), np.diff(np.log(eth))
    tipos, propios, eventos = {}, 0, 0
    for i in range(len(r) - 90, len(r)):
        h0, r0 = h[i - 60:i], r[i - 60:i]
        beta = np.cov(r0, h0, ddof=1)[0, 1] / np.var(h0, ddof=1)
        sigma = np.std(r0, ddof=1)
        if abs(r[i]) <= 0.5 * sigma:
            continue
        eventos += 1
        propios += abs(r[i] - beta * h[i]) > abs(beta * h[i])
        clave = (r[i] > 0, abs(r[i]) > 1.5 * sigma)
        tipos[clave] = tipos.get(clave, 0) + 1
    dh = -sum(n / eventos * math.log(n / eventos) for n in tipos.values()) / math.log(4)
    tam = np.abs(r[-90:])
    f = math.tanh(np.std(tam, ddof=1) / tam.mean() / 2)
    res = asi_market.compute_asi(precios["BTC"], precios["ETH"])
    assert res.n_events == eventos
    assert res.alpha == pytest.approx(propios / eventos, abs=1e-4)
    assert res.delta_h == pytest.approx(dh, abs=1e-4)
    assert res.f == pytest.approx(f, abs=1e-4)
    assert res.asi == pytest.approx(dh * propios / eventos / f, abs=1e-4)


def test_clasificar_un_dia_no_usa_el_futuro(precios):
    btc, eth = precios["BTC"], precios["ETH"]
    corte = btc.index[-40]
    completo = asi_market.classify_days(btc, eth).loc[:corte]
    cortado = asi_market.classify_days(btc.loc[:corte], eth.loc[:corte])
    pd.testing.assert_frame_equal(completo, cortado)


def test_el_hub_contra_si_mismo_no_tiene_autonomia(precios):
    res = asi_market.compute_asi(precios["BTC"], precios["BTC"].copy())
    assert res.alpha == 0.0 and res.asi == 0.0 and res.one_minus_r2 == 0.0


def test_historia_insuficiente_da_none(precios):
    n = asi_market.MIN_PRICES
    btc, eth = precios["BTC"], precios["ETH"]
    assert asi_market.compute_asi(btc.iloc[-(n - 1):], eth.iloc[-(n - 1):]) is None
    assert asi_market.compute_asi(btc.iloc[-n:], eth.iloc[-n:]) is not None


def test_asi_es_informativo_y_no_cambia_la_senal(precios, monkeypatch):
    args = dict(hub="BTC", shadow="TRX", market="crypto", fit_bars=180)
    con = analyze_pair(precios["BTC"], precios["TRX"], **args).to_dict()
    monkeypatch.setattr("delta_engine.compute_asi", lambda *a: None)
    sin = analyze_pair(precios["BTC"], precios["TRX"], **args).to_dict()
    asi = {"asi", "asi_delta_h", "asi_alpha", "asi_f", "one_minus_r2"}
    assert con["asi"] is not None and sin["asi"] is None
    assert {k: v for k, v in con.items() if k not in asi} == \
           {k: v for k, v in sin.items() if k not in asi}
    json.dumps(con, allow_nan=False)


@pytest.mark.parametrize("minutos", [9 * 60, 24 * 60 + 5])
def test_coingecko_descarta_el_punto_intradia(precios, monkeypatch, minutos):
    """Cierres reales con el formato de CoinGecko y un punto intradía al final.

    El segundo caso es una corrida a las 00:05 UTC: la foto de ese día aún no existe.
    """
    s = precios["BTC"].iloc[-5:]
    puntos = [[int(d.timestamp() * 1000), float(v)] for d, v in s.items()]
    puntos.append([puntos[-1][0] + minutos * 60 * 1000, float(s.iloc[0])])
    monkeypatch.setattr(data_adapters, "_get",
                        lambda url: json.dumps({"prices": puntos}).encode())
    leido = data_adapters.fetch_crypto("bitcoin", 5)
    assert list(leido.index) == list(s.index) and (leido == s).all()


@pytest.mark.parametrize("abierta", [True, False])
def test_yahoo_descarta_la_barra_viva(precios, monkeypatch, abierta):
    """Cierres reales con el formato de Yahoo; la última barra vale solo al cierre."""
    s = precios["BTC"].iloc[-5:]
    apertura = [int(d.timestamp()) + 14 * 3600 + 1800 for d in s.index]   # 09:30 ET
    fin = apertura[-1] + 23400
    cuerpo = {"chart": {"result": [{
        "meta": {"gmtoffset": -18000, "currentTradingPeriod": {
            "regular": {"start": apertura[-1], "end": fin}}},
        "timestamp": apertura,
        "indicators": {"quote": [{"close": [float(v) for v in s]}]}}]}}
    monkeypatch.setattr(data_adapters, "_get", lambda url: json.dumps(cuerpo).encode())
    monkeypatch.setattr(data_adapters.time, "time", lambda: fin - 60 if abierta else fin + 60)
    leido = data_adapters.fetch_yahoo("^GSPC")
    assert list(leido.index) == list(s.index[:-1] if abierta else s.index)


def test_linea_base_sale_de_la_historia_del_par(precios):
    r = (precios["BTC"] / precios["TRX"]).to_numpy()
    bs = rolling_b(r, window=30)
    reciente, base, z = _baseline_b(bs, 30)
    previas = np.array(bs[29:-30], dtype=float)      # ninguna comparte día con la última
    assert reciente == bs[-1]
    assert base == pytest.approx(np.median(previas))
    mad = np.median(np.abs(previas - np.median(previas)))
    assert z == pytest.approx(abs(bs[-1] - np.median(previas)) / (1.4826 * mad))


def test_sin_historia_no_inventa_linea_base(precios):
    sig = analyze_pair(precios["BTC"].iloc[-60:], precios["TRX"].iloc[-60:],
                       hub="BTC", shadow="TRX", market="crypto")
    assert sig.baseline_b is None and sig.anomaly_score is None
    assert 0.0 <= sig.confidence <= 1.0
