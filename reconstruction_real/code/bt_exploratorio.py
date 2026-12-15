#!/usr/bin/env python3
"""Exploratorio posterior a la corrida única de b(t) (adenda 2). NO confirmatorio.

Nada de aquí cambia el veredicto de H-bt1 ni de H-bt2. Usa las funciones del
script sellado `bt_prueba.py`, sin modificarlo.

1. `entrenamiento.csv`: la misma maquinaria sobre los dominios ya vistos
   (preregistro §5.3): E3, E4, B, A2, Energía, EFIPEM y Finanzas-mundo.
2. `residuos_prueba.csv`: largo real, desviación y autocorrelación de los
   residuos por dominio de prueba (lo pide la adenda 1c §5).
3. `calibracion_posterior.csv`: el nulo de la adenda 1c repetido con los nodos,
   nacimientos y huecos que entraron de verdad en la corrida, y con φ de hasta
   0.95. Da el rechazo a α* y la p observada calibrada.
4. `corte_ultimo_dato/`: la corrida completa con el calendario de ébola y cólera
   cortado en la última semana con dato, como dice el texto de §1.2–1.3.

Uso: python reconstruction_real/code/bt_exploratorio.py --salida DIR --doi DOI
"""
import argparse
import csv
import gzip
import json
import logging
import os
import sys
from multiprocessing import Pool

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, AQUI)
import bt_calibracion_alfa as cal_alfa  # noqa: E402
import bt_prueba as bt  # noqa: E402

PHIS = (0.3, 0.5, 0.8, 0.9, 0.95)
SIM = 2000
CORTE = {"ebola": ((2014, 1), (2015, 13)), "colera_yemen": ((2017, 14), (2018, 7))}
log = logging.getLogger("bt_exploratorio")


# ---------------------------------------------------------------- análisis

def analizar(tipo, series, cal, rng):
    """series: {nodo: (nivel, i0)}. Misma cuenta que `modo_correr`, por nodo."""
    nodos, d_rep = [], []
    for cod in sorted(series):
        x, i0 = series[cod]
        prep, _ = bt.preparar_nodo(tipo, x, i0, cal)
        if prep is None:
            continue
        t, logy, pos, ks, W = prep["t"], prep["logy"], prep["pos"], prep["ks"], prep["W"]
        y, _, d, _, beta, res, _, d_star = bt.d_y_nulo(rng, t, logy, pos, ks, W, bt.REPLICAS)
        d_rep.append(d_star)
        seguidos = np.diff(pos) == 1
        a, b = res[:-1][seguidos], res[1:][seguidos]
        phi = float(np.sum(a * b) / np.sum(res ** 2)) if np.sum(res ** 2) > 0 else float("nan")
        aic_pl = bt.aic_gauss(float(np.sum(res ** 2)), y.size, 2)
        aic_lg = bt.aic_logistica(t, logy)
        nodos.append({"nodo": cod, "d": d, "beta": beta, "n": y.size, "sd": float(np.std(res, ddof=2)),
                      "phi": phi, "logistica": bool(np.isfinite(aic_lg) and aic_lg < aic_pl),
                      "disenio": (cod, t, np.isfinite(logy), pos, ks, W)})
    med, p = bt.p_dominio([n["d"] for n in nodos], d_rep)
    return nodos, med, p


def _med(nodos, campo):
    return float(np.median([n[campo] for n in nodos])) if nodos else float("nan")


# ---------------------------------------------------------------- entrenamiento

def _epidemia(rel):
    reg = {}
    with gzip.open(os.path.join(RAIZ, rel), "rt", encoding="utf-8") as fh:
        for i, f in enumerate(csv.DictReader(fh)):
            iso = f["iso_code"].strip()
            if not iso or (iso.startswith("OWID_") and iso != "OWID_KOS"):
                continue
            reg.setdefault(iso, []).append((bt.dt.date.fromisoformat(f["date"]), i,
                                            bt.Celda(f["total_cases"])))
    fechas = [r[0] for v in reg.values() for r in v]
    cal = bt.calendario_iso(bt.semana_iso(min(fechas)), bt.semana_iso(max(fechas)))
    series = {}
    for iso, v in reg.items():
        x, acum = bt.serie_semanal({"celdas": bt._acumulado_semanal(v)}, cal, acumulado=True)
        series[iso] = (x, bt.nacimiento_semanal(x, acum))
    return "semanal", series, cal


def _anuales(por_nodo):
    anios = [a for s in por_nodo.values() for a, v in s.items() if np.isfinite(v)]
    cal = list(range(min(anios), max(anios) + 1))
    series = {}
    for c, s in por_nodo.items():
        x = np.array([s.get(a, np.nan) for a in cal], float)
        series[c] = (x, bt.nacimiento_anual(x))
    return "anual", series, cal


def entrenamiento():
    """Niveles C2 de la prueba de conmensurabilidad; se toman de sus cargadores."""
    import pandas as pd
    import comercio_maddison
    import conmensurabilidad_polo as polo
    polo.verificar_insumos()
    capt = {}

    def capturar(dominio, construccion, nodo, serie):
        if construccion == "C2":
            capt.setdefault(dominio, {})[nodo] = {int(a): float(v) for a, v in dict(serie).items()}

    polo.ventanas_anuales = capturar
    polo.periodo_completo = lambda *a, **k: None
    polo.ajustar = lambda *a, **k: None
    polo.institucional_energia()
    polo.institucional_efipem()
    polo.institucional_finanzas()
    polo.institucional_A2()
    P = pd.read_csv(polo.ruta("b_pares"))
    _, pib = comercio_maddison.cargar_pib(log)
    capt["B"] = {n: {int(a): float(v) for a, v in pib[n].dropna().items()
                     if max(1950, int(g.year_min.min())) <= a <= 2018} for n, g in P.groupby("nodo")}
    out = {"E3": _epidemia("data/owid_covid_casos_totales.csv.gz"),
           "E4": _epidemia("data/owid_mpox_casos_totales.csv.gz")}
    for d in ("B", "A2", "Energia", "EFIPEM", "Finanzas-mundo"):
        out[d] = _anuales(capt[d])
    return out


# ---------------------------------------------------------------- calibración posterior

def _tarea(arg):
    num, clave, phi, p_obs, disenios = arg
    rng = np.random.default_rng([bt.SEMILLA, num, 3, int(round(phi * 1000))])
    ps = np.array([cal_alfa.p_simulada(rng, disenios, phi, 1.0, False) for _ in range(SIM)])
    a = bt.ALFA_DOMINIO[clave]
    return {"num": num, "dominio": clave, "phi": phi, "nodos": len(disenios), "sim": SIM,
            "rechazo_alfa_estrella": float(np.mean(ps < a)), "alfa_estrella": a,
            "p_observada": p_obs, "p_calibrada": float(np.mean(ps <= p_obs))}


def escribir(salida, nombre, filas):
    bt._csv(os.path.join(salida, nombre), filas)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--salida", required=True)
    ap.add_argument("--doi", required=True)
    args = ap.parse_args(argv)
    os.makedirs(args.salida, exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-7s | %(message)s",
                        handlers=[logging.StreamHandler(),
                                  logging.FileHandler(os.path.join(args.salida, "exploratorio_log.txt"),
                                                      mode="w", encoding="utf-8")])
    for f in ("bt_prueba.py", "bt_calibracion_alfa.py", "bt_exploratorio.py"):
        log.info("%s sha256 %s", f, bt.sha256(os.path.join(AQUI, f)))

    # 4. corrida completa con el corte del texto sellado
    original = dict(bt.PERIODO_SEMANAL)
    bt.PERIODO_SEMANAL.update(CORTE)
    bt.main(["correr", "--salida", os.path.join(args.salida, "corte_ultimo_dato"), "--doi", args.doi])
    bt.PERIODO_SEMANAL.update(original)

    # 2. residuos de los dominios de prueba
    rng = np.random.default_rng(bt.SEMILLA)
    defl = bt.leer_deflactor_ibge()
    filas, tareas = [], []
    for num, clave, _, tipo in bt.DOMINIOS:
        nodos, _ = bt.LECTORES[clave]()
        cal = bt.calendario(clave, tipo, nodos)
        series = {c: bt.serie_nodo(tipo, n, cal, defl if clave == "pib_brasil" else None,
                                   acumulado=n.get("acumulado", False)) for c, n in nodos.items()}
        ns, med, p = analizar(tipo, series, cal, rng)
        innov = [n["sd"] * np.sqrt(max(0.0, 1 - n["phi"] ** 2)) for n in ns]
        filas.append({"num": num, "dominio": clave, "nodos_con_d": len(ns), "mediana_d": med, "p": p,
                      "puntos_mediana": _med(ns, "n"), "sd_residuos_mediana": _med(ns, "sd"),
                      "phi_residuos_mediana": _med(ns, "phi"),
                      "sd_innovacion_mediana": float(np.median(innov)),
                      "pct_nodos_phi_mayor_08": 100.0 * float(np.mean([n["phi"] > 0.8 for n in ns]))})
        tareas += [(num, clave, phi, p, [n["disenio"] for n in ns]) for phi in PHIS]
        log.info("residuos %s", filas[-1])
    escribir(args.salida, "residuos_prueba.csv", filas)

    # 1. entrenamiento
    rng = np.random.default_rng(bt.SEMILLA)
    filas = []
    for dom, (tipo, series, cal) in entrenamiento().items():
        ns, med, p = analizar(tipo, series, cal, rng)
        filas.append({"dominio": dom, "tipo": tipo, "calendario": "%s a %s" % (bt._etq(cal[0]), bt._etq(cal[-1])),
                      "nodos_leidos": len(series), "nodos_con_d": len(ns), "mediana_d": med,
                      "pct_d_neg": 100.0 * float(np.mean([n["d"] < 0 for n in ns])) if ns else float("nan"),
                      "p_sin_calibrar": p, "mediana_beta": _med(ns, "beta"),
                      "pct_prefiere_logistica": 100.0 * float(np.mean([n["logistica"] for n in ns]))
                      if ns else float("nan")})
        log.info("entrenamiento %s", filas[-1])
    escribir(args.salida, "entrenamiento.csv", filas)

    # 3. calibración con los nodos reales de la corrida
    with Pool(4) as pool:
        filas = pool.map(_tarea, tareas, chunksize=1)
    escribir(args.salida, "calibracion_posterior.csv", filas)
    for f in filas:
        log.info("calibración %s", json.dumps(f))
    return 0


if __name__ == "__main__":
    sys.exit(main())
