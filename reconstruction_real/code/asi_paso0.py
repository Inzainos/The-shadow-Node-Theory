"""ASI de mercado, Paso 0 (exploratorio). Protocolo: docs/PROTOCOLO_ASI_PASO0_2026-12-22.md

¿Un ASI alto al corte se asocia con menos probabilidad de caer en el peor tercio del
rendimiento a 3 meses, mejor que 1 − R² y fuera de muestra sobre un modelo base?

    python reconstruction_real/code/asi_paso0.py estructura   # sin precios posteriores a un corte
    python reconstruction_real/code/asi_paso0.py correr       # la corrida única

Datos: data/binance_cierres_diarios.csv.gz hasta 2025-12-31 (las filas posteriores se
descartan al cargar). El ASI es delta/asi_market.compute_asi sin cambios.
"""
import argparse
import hashlib
import json
import logging
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "delta"))

from asi_market import MIN_PRICES, compute_asi  # noqa: E402

DATOS = RAIZ / "data" / "binance_cierres_diarios.csv.gz"
SHA_DATOS = "dc9c6cd920b2ab723d8744d1c2dab2859ce791b201c20639a2ce9022b9d23907"
FIN_DATOS = pd.Timestamp("2025-12-31")
CORTES = pd.date_range("2020-06-30", "2025-09-30", freq="QE")    # 22 cortes (§2)
HUB = "BTCUSDT"
MIN_PARES = 30          # pares con precio final para que un corte entre (§3)
MIN_ENTRENO = 4         # cortes de entrenamiento antes del primer corte de prueba (§7.2)
TOL_FINAL = 6           # días antes del corte siguiente en que vale el último cierre (§5)
N_BOOT = 10_000
SEMILLA = 20261222
FUERA_S2 = {"BULLUSDT", "BEARUSDT", "PAXGUSDT"}
BASE = ["one_minus_r2", "vol90", "caida"]
COMPLETO = BASE + ["asi"]
# Puntaje de riesgo (más alto = más riesgo de caer en el peor tercio), fijado en §6.
RIESGO = {"asi": -1.0, "one_minus_r2": -1.0, "vol90": 1.0, "caida": -1.0}
SALIDA = RAIZ / "reconstruction_real" / "data" / "asi_paso0"

log = logging.getLogger("asi_paso0")


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as fh:
        for bloque in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def cargar():
    """Matriz fecha × par en calendario diario, solo hasta FIN_DATOS."""
    got = sha256(DATOS)
    if got != SHA_DATOS:
        raise SystemExit(f"SHA-256 distinto en {DATOS}: {got}")
    d = pd.read_csv(DATOS, usecols=["fecha", "par", "close"], parse_dates=["fecha"])
    d = d[d["fecha"] <= FIN_DATOS]
    p = d.pivot(index="fecha", columns="par", values="close").sort_index()
    p = p.reindex(pd.date_range(p.index.min(), FIN_DATOS, freq="D"))
    assert p.index.max() == FIN_DATOS
    return p


def predictores(hasta, corte):
    """Universo y predictores del corte. `hasta` no tiene filas posteriores al corte."""
    assert hasta.index.max() == corte
    ventana = hasta.iloc[-MIN_PRICES:]
    if ventana[HUB].isna().any():
        return pd.DataFrame()
    filas = []
    for par in ventana.columns:
        if par == HUB or ventana[par].isna().any():
            continue
        res = compute_asi(ventana[HUB], ventana[par])
        if res is None:
            log.info("corte %s: %s sin ASI (fuera del corte)", corte.date(), par)
            continue
        r = np.log(ventana[par]).diff().iloc[-90:]
        cierre = float(ventana[par].iloc[-1])
        filas.append({
            "corte": corte.date().isoformat(), "par": par,
            "asi": res.asi, "one_minus_r2": res.one_minus_r2,
            "vol90": float(r.std(ddof=1)),
            "caida": cierre / float(hasta[par].max()) - 1.0,
            "n_eventos": res.n_events, "cierre_corte": cierre,
        })
    return pd.DataFrame(filas)


def resultado(precios, tabla, corte, siguiente):
    """Precio final, rendimiento a 3 meses y peor tercio (§5)."""
    tramo = precios.loc[siguiente - pd.Timedelta(days=TOL_FINAL):siguiente]
    finales, fechas = [], []
    for par in tabla["par"]:
        s = tramo[par].dropna()
        finales.append(float(s.iloc[-1]) if len(s) else np.nan)
        fechas.append(s.index[-1].date().isoformat() if len(s) else "")
    t = tabla.copy()
    t["precio_final"] = finales
    t["fecha_final"] = fechas
    t["ret_3m"] = t["precio_final"] / t["cierre_corte"] - 1.0
    return t


def peor_tercio(t):
    """y = 1 si el rango percentil del rendimiento dentro del corte es ≤ 1/3."""
    return (t["ret_3m"].rank(pct=True) <= 1.0 / 3.0).astype(int)


def muestra(tabla, analisis):
    """Filas que entran en cada análisis, con su y recalculada dentro de cada corte."""
    t = tabla[~tabla["par"].isin(FUERA_S2)] if analisis == "s2" else tabla
    partes = []
    for _, g in t.groupby("corte", sort=True):
        con = g[g["ret_3m"].notna()].copy()
        con["y"] = peor_tercio(con)
        if analisis == "s1":
            sin = g[g["ret_3m"].isna()].copy()
            sin["y"] = 1
            con = pd.concat([con, sin])
        partes.append(con)
    return pd.concat(partes).sort_values(["corte", "par"]).reset_index(drop=True)


def auc(g, col):
    return float(roc_auc_score(g["y"], RIESGO[col] * g[col]))


def logistica():
    """Regresión logística sin penalización (en sklearn ≥ 1.10 `penalty` ya no existe)."""
    try:
        return LogisticRegression(penalty=None, max_iter=10_000)
    except TypeError:
        return LogisticRegression(alpha=0.0, max_iter=10_000)


def auc_modelo(entreno, prueba, cols):
    media, desv = entreno[cols].mean(), entreno[cols].std(ddof=0)
    m = logistica().fit((entreno[cols] - media) / desv, entreno["y"])
    p = m.predict_proba((prueba[cols] - media) / desv)[:, 1]
    return float(roc_auc_score(prueba["y"], p))


def ic95(valores, rng):
    v = np.asarray(valores, dtype=float)
    idx = rng.integers(0, len(v), size=(N_BOOT, len(v)))
    medias = v[idx].mean(axis=1)
    lo, hi = np.percentile(medias, [2.5, 97.5])
    return float(v.mean()), float(lo), float(hi)


def analizar(t, rng):
    cortes = [c for c, g in t.groupby("corte", sort=True)
              if g["ret_3m"].notna().sum() >= MIN_PARES]
    filas = []
    for k, c in enumerate(cortes):
        g = t[t["corte"] == c]
        fila = {"corte": c, "n": len(g), "n_y1": int(g["y"].sum())}
        for col in COMPLETO:
            fila[f"auc_{col}"] = auc(g, col)
        fila["D"] = fila["auc_asi"] - fila["auc_one_minus_r2"]
        if k >= MIN_ENTRENO:
            entreno = t[t["corte"].isin(cortes[:k])]
            fila["auc_base"] = auc_modelo(entreno, g, BASE)
            fila["auc_completo"] = auc_modelo(entreno, g, COMPLETO)
            fila["G"] = fila["auc_completo"] - fila["auc_base"]
        filas.append(fila)
    por_corte = pd.DataFrame(filas)
    d_media, d_lo, d_hi = ic95(por_corte["D"], rng)
    gs = por_corte["G"].dropna()
    g_media, g_lo, g_hi = ic95(gs, rng)
    pasa1 = d_media > 0 and d_lo > 0
    pasa2 = g_media > 0 and g_lo > 0
    resumen = {
        "cortes": len(cortes), "cortes_prueba": int(len(gs)), "filas": int(len(t)),
        "D_media": d_media, "D_ic95": [d_lo, d_hi], "criterio1_pasa": bool(pasa1),
        "G_media": g_media, "G_ic95": [g_lo, g_hi], "criterio2_pasa": bool(pasa2),
        "auc_medio": {col: float(por_corte[f"auc_{col}"].mean()) for col in COMPLETO},
        "veredicto": "pasa" if pasa1 and pasa2 else "no pasa",
    }
    return por_corte, resumen


def estructura(precios):
    filas = []
    for corte in CORTES:
        tab = predictores(precios.loc[:corte], corte)
        filas.append({"corte": corte.date().isoformat(), "universo": len(tab),
                      "asi_mediana": float(tab["asi"].median()) if len(tab) else np.nan})
        log.info("estructura %s: %d pares", corte.date(), len(tab))
    out = pd.DataFrame(filas)
    out.to_csv(SALIDA / "estructura.csv", index=False)
    log.info("valores posteriores a un corte leídos: 0")
    return out


def correr(precios):
    partes = []
    siguientes = list(CORTES[1:]) + [FIN_DATOS]
    for corte, siguiente in zip(CORTES, siguientes):
        tab = predictores(precios.loc[:corte], corte)
        partes.append(resultado(precios, tab, corte, siguiente))
    tabla = pd.concat(partes).reset_index(drop=True)
    assert tabla["fecha_final"].replace("", "0000").max() <= FIN_DATOS.date().isoformat()
    tabla.to_csv(SALIDA / "predictores_y_resultado.csv", index=False)
    rng = np.random.default_rng(SEMILLA)
    resumen = {"principal": None, "s1": None, "s2": None}
    for analisis in resumen:
        t = muestra(tabla, analisis)
        por_corte, resumen[analisis] = analizar(t, rng)
        por_corte.to_csv(SALIDA / f"por_corte_{analisis}.csv", index=False)
        log.info("%s: %s", analisis, json.dumps(resumen[analisis]))
    resumen["veredicto"] = resumen["principal"]["veredicto"]
    resumen["sin_precio_final"] = int(tabla["ret_3m"].isna().sum())
    return resumen


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("modo", choices=["estructura", "correr"])
    args = ap.parse_args()
    SALIDA.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO, format="%(message)s",
        handlers=[logging.FileHandler(SALIDA / f"{args.modo}_log.txt", mode="w", encoding="utf-8"),
                  logging.StreamHandler()])
    meta = {"script_sha256": sha256(Path(__file__)), "datos_sha256": SHA_DATOS,
            "fin_datos": FIN_DATOS.date().isoformat(), "semilla": SEMILLA, "n_boot": N_BOOT,
            "numpy": np.__version__, "pandas": pd.__version__, "sklearn": sklearn.__version__}
    log.info("meta %s", json.dumps(meta))
    precios = cargar()
    if args.modo == "estructura":
        estructura(precios)
        return
    resumen = {"meta": meta, **correr(precios)}
    (SALIDA / "resumen.json").write_text(json.dumps(resumen, indent=2, ensure_ascii=False) + "\n",
                                         encoding="utf-8")
    log.info("veredicto: %s", resumen["veredicto"])


if __name__ == "__main__":
    main()
