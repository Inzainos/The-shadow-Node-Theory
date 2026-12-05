#!/usr/bin/env python3
"""Prueba confirmatoria H3 del dominio Estado (Paraguay).

Implementa EXACTAMENTE lo fijado en
  reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md
  reconstruction_real/preregistro/ADENDA1_ESTADO_CONGELAMIENTO_B_2026-12-05.md
  reconstruction_real/preregistro/ADENDA2_ESTADO_POBLACION_H3_2026-12-05.md

H3: el signo de b (congelado con 2012-2025) predice la dirección de
R2026 - R2025. b > 0 predice que R sube; b < 0, que R baja.

NO corre sobre 2026 completo hasta que exista el release (después del
2027-01-31). Hasta entonces solo se prueba con datos sintéticos
(`reconstruction_real/tests/test_estado_h3_prueba.py`).

Entradas
--------
--valores   docs/estado-snt-valores.csv (b congelados). Se verifica su SHA-256
            contra el de la adenda 1; si no coincide, el script ABORTA.
--series    CSV largo con columnas `entidad_id,anio,R`, anios 2012-2026,
            construido con la misma regla de R que `docs/estado-snt.md`
            (licitado complete/active en PYG de la entidad / licitado del resto).
            Una entidad sin ningún tender en el release 2026 completo NO debe
            tener fila de 2026 (se trata como ausente, adenda 2 §3). Una
            entidad con tenders en 2026 pero todos fuera por estado o moneda
            lleva R = 0 explícito.
--corte     fecha de corte del release 2026 (texto, se registra tal cual).
--salida    prefijo de los archivos de salida (CSV de detalle + JSON).

Salidas: <prefijo>_detalle.csv, <prefijo>_resultado.json y log en
reconstruction_real/logs/estado_h3_prueba_log.txt.

Criterio (preregistro §3): se SOSTIENE si el límite inferior del IC95 de la
tasa de acierto de b supera la mejor de las líneas base (i) y (ii) y p contra
el nulo AR(1) < 0.05; se FALSA si el IC95 incluye la mejor línea base. Entre
ambos casos se reporta «no concluyente».

Nulo AR(1) (misma especificación que PREREGISTRO_NULOS_AR1_ACO_2026-10-26):
x = log10(R), mu = media, phi = autocorrelación lag-1 de (x - mu) con
clamp [0, 0.995], sigma = std (ddof=1) de los residuos, semilla 20261026,
M = 2000 réplicas, un paso desde x_2025. Solo entran al nulo las entidades con
al menos 4 puntos positivos hasta 2025 y R2025 > 0; el acierto observado y el
del nulo se comparan sobre ese mismo subconjunto.
"""
import argparse
import csv
import json
import logging
import math
import os
import sys

import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.insert(0, RAIZ)
from snt import configurar_log as _configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402

LOG_DIR = os.path.join(SCRIPT_DIR, "..", "logs")
log = logging.getLogger("estado_h3_prueba")

SHA_VALORES = "cdb17b393e3a2c87b6c5206a7a5875a6eba764e25033058efea77ab2aa633f90"
N_MIN = 8
ANIO_BASE = 2025
ANIO_PRUEBA = 2026
SEMILLA = 20261026
REPLICAS_NULO = 2000
REPLICAS_BOOT = 10000
MIN_PUNTOS_AR1 = 4


def _signo(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def leer_valores(ruta, sha_esperado=SHA_VALORES):
    """Lee el CSV congelado; aborta si el SHA-256 no coincide."""
    digest = sha256(ruta)
    if digest != sha_esperado:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: abortando (los b no son los congelados)."
                         % (ruta, digest, sha_esperado))
    log.info("valores verificados: %s", digest)
    filas = []
    with open(ruta, newline="", encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            if not f["b_R_licitado"].strip():
                continue
            filas.append({
                "entidad_id": f["entidad_id"],
                "b": float(f["b_R_licitado"]),
                "n": int(float(f["b_R_n"])),
                "ultimo_anio": f["R_ultimo_anio"].strip(),
                "R_ultimo": float(f["R_ultimo"]) if f["R_ultimo"].strip() else None,
            })
    return filas


def leer_series(ruta):
    """{entidad_id: {anio: R}} desde el CSV largo."""
    series = {}
    with open(ruta, newline="", encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            series.setdefault(f["entidad_id"], {})[int(f["anio"])] = float(f["R"])
    return series


def poblacion(valores, series, sensibilidad=False):
    """Devuelve (filas, excluidas). Primaria: n >= 8; sensibilidad: todas con b.

    Cada fila: entidad_id, b, R2024, R2025, R2026, obs (signo de R2026-R2025).
    En la sensibilidad, una entidad ausente de 2026 cuenta con R2026 = 0.
    """
    filas, excluidas = [], []
    for v in valores:
        eid = v["entidad_id"]
        if v["ultimo_anio"] != str(ANIO_BASE):
            continue
        if not sensibilidad and v["n"] < N_MIN:
            continue
        s = series.get(eid, {})
        if ANIO_BASE not in s:
            excluidas.append((eid, "sin R%d en las series" % ANIO_BASE))
            continue
        if v["R_ultimo"] is not None and abs(s[ANIO_BASE] - v["R_ultimo"]) > 5e-4:
            log.warning("%s: R%d de las series (%.4f) difiere de R_ultimo del CSV congelado (%.4f)",
                        eid, ANIO_BASE, s[ANIO_BASE], v["R_ultimo"])
        if ANIO_PRUEBA in s:
            r26 = s[ANIO_PRUEBA]
        elif sensibilidad:
            r26 = 0.0
        else:
            excluidas.append((eid, "sin tenders en el release %d" % ANIO_PRUEBA))
            continue
        obs = _signo(r26 - s[ANIO_BASE])
        if obs == 0:
            excluidas.append((eid, "R%d = R%d (sin dirección)" % (ANIO_PRUEBA, ANIO_BASE)))
            continue
        filas.append({"entidad_id": eid, "b": v["b"], "R2024": s.get(2024),
                      "R2025": s[ANIO_BASE], "R2026": r26, "obs": obs,
                      "serie": {a: r for a, r in s.items() if a <= ANIO_BASE}})
    return filas, excluidas


def aciertos(filas):
    """Vectores de acierto: teoría (signo de b), base (i) y base (ii)."""
    obs = np.array([f["obs"] for f in filas])
    pred_b = np.array([_signo(f["b"]) for f in filas])
    pred_i = -np.ones(len(filas), dtype=int)  # base (i): «R baja» para todas
    pred_ii = np.array([_signo(f["R2025"] - f["R2024"]) if f["R2024"] is not None else 0
                        for f in filas])
    return obs, pred_b, pred_i, pred_ii


def tasa(obs, pred):
    return float(np.mean(obs == pred)) if len(obs) else float("nan")


def tasa_balanceada(obs, pred):
    """Promedio de la tasa de acierto en cada clase observada (+1 y -1)."""
    t = []
    for c in (1, -1):
        m = obs == c
        if m.any():
            t.append(float(np.mean(pred[m] == c)))
    return float(np.mean(t)) if t else float("nan")


def bootstrap(obs, pred_b, pred_i, pred_ii, rng, replicas=REPLICAS_BOOT):
    """IC95 por bootstrap sobre entidades (remuestreo de filas)."""
    n = len(obs)
    if n == 0:
        nan = (float("nan"), float("nan"))
        return {"acc_b": nan, "dif_i": nan, "dif_ii": nan}
    ab, d1, d2 = [], [], []
    for _ in range(replicas):
        idx = rng.integers(0, n, n)
        o = obs[idx]
        tb, t1, t2 = tasa(o, pred_b[idx]), tasa(o, pred_i[idx]), tasa(o, pred_ii[idx])
        ab.append(tb)
        d1.append(tb - t1)
        d2.append(tb - t2)
    ic = lambda v: (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)))  # noqa: E731
    return {"acc_b": ic(ab), "dif_i": ic(d1), "dif_ii": ic(d2)}


def _ar1_params(x):
    mu = float(np.mean(x))
    d = x - mu
    denom = float(np.sum(d[:-1] ** 2))
    phi = float(np.sum(d[:-1] * d[1:]) / denom) if denom > 0 else 0.0
    phi = min(max(phi, 0.0), 0.995)
    res = d[1:] - phi * d[:-1]
    sigma = float(np.std(res, ddof=1)) if len(res) > 1 else 0.0
    return mu, phi, sigma


def nulo_ar1(filas, rng, replicas=REPLICAS_NULO):
    """Acierto de b bajo el nulo AR(1) y p = P(acierto_nulo >= acierto_obs).

    Solo entidades con >= MIN_PUNTOS_AR1 puntos positivos hasta 2025 y R2025 > 0.
    """
    sub = []
    for f in filas:
        pts = [(a, r) for a, r in sorted(f["serie"].items()) if r > 0]
        if len(pts) >= MIN_PUNTOS_AR1 and f["R2025"] > 0:
            x = np.log10([r for _, r in pts])
            sub.append((f, _ar1_params(x), math.log10(f["R2025"])))
    if not sub:
        return {"n": 0, "acc_obs": float("nan"), "p": float("nan")}
    signo_b = np.array([_signo(f["b"]) for f, _, _ in sub])
    obs = np.array([f["obs"] for f, _, _ in sub])
    acc_obs = tasa(obs, signo_b)
    mu = np.array([p[0] for _, p, _ in sub])
    phi = np.array([p[1] for _, p, _ in sub])
    sig = np.array([p[2] for _, p, _ in sub])
    x25 = np.array([x for _, _, x in sub])
    accs = np.empty(replicas)
    for r in range(replicas):
        x26 = mu + phi * (x25 - mu) + rng.normal(0.0, 1.0, len(sub)) * sig
        sim = np.where(x26 > x25, 1, -1)
        accs[r] = np.mean(sim == signo_b)
    p = float(np.mean(accs >= acc_obs))
    return {"n": len(sub), "acc_obs": float(acc_obs), "acc_nulo_media": float(np.mean(accs)), "p": p}


def veredicto(res):
    """Aplica el criterio del preregistro a un resultado de `analizar`."""
    mejor = max(res["base_i"], res["base_ii"])
    lo, hi = res["ic95_acc_b"]
    p = res["nulo_ar1"]["p"]
    if any(math.isnan(v) for v in (lo, hi, mejor)):
        return "no evaluable"
    if lo > mejor and not math.isnan(p) and p < 0.05:
        return "sostiene"
    if lo <= mejor <= hi:
        return "falsa"
    return "no concluyente"


def analizar(valores, series, sensibilidad=False, semilla=SEMILLA,
             replicas_boot=REPLICAS_BOOT, replicas_nulo=REPLICAS_NULO):
    filas, excluidas = poblacion(valores, series, sensibilidad)
    obs, pb, pi, pii = aciertos(filas)
    rng = np.random.default_rng(semilla)
    ic = bootstrap(obs, pb, pi, pii, rng, replicas_boot)
    res = {
        "poblacion": "sensibilidad" if sensibilidad else "primaria",
        "n": len(filas),
        "excluidas": len(excluidas),
        "n_obs_sube": int(np.sum(obs == 1)),
        "n_obs_baja": int(np.sum(obs == -1)),
        "acc_b": tasa(obs, pb),
        "acc_b_balanceada": tasa_balanceada(obs, pb),
        "base_i": tasa(obs, pi),
        "base_ii": tasa(obs, pii),
        "ic95_acc_b": ic["acc_b"],
        "ic95_dif_vs_i": ic["dif_i"],
        "ic95_dif_vs_ii": ic["dif_ii"],
        "nulo_ar1": nulo_ar1(filas, rng, replicas_nulo),
    }
    res["veredicto"] = veredicto(res)
    return res, filas, excluidas


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--valores", required=True)
    ap.add_argument("--series", required=True)
    ap.add_argument("--corte", required=True, help="fecha de corte del release 2026")
    ap.add_argument("--salida", required=True, help="prefijo de salida")
    args = ap.parse_args(argv)
    global log
    log = _configurar_log(nombre="estado_h3_prueba", log_dir=LOG_DIR,
                          log_file="estado_h3_prueba_log.txt")
    log.info("series: %s sha256=%s corte=%s", args.series, sha256(args.series), args.corte)
    valores = leer_valores(args.valores)
    series = leer_series(args.series)
    salida = {"corte_release_2026": args.corte, "sha256_valores": SHA_VALORES,
              "sha256_series": sha256(args.series)}
    for sens in (False, True):
        res, filas, excl = analizar(valores, series, sensibilidad=sens)
        clave = res["poblacion"]
        salida[clave] = res
        log.info("%s: n=%d excluidas=%d acc_b=%.3f base_i=%.3f base_ii=%.3f IC95=%s p_AR1=%s -> %s",
                 clave, res["n"], res["excluidas"], res["acc_b"], res["base_i"], res["base_ii"],
                 res["ic95_acc_b"], res["nulo_ar1"]["p"], res["veredicto"])
        with open("%s_detalle_%s.csv" % (args.salida, clave), "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["entidad_id", "b", "R2024", "R2025", "R2026", "obs"])
            for f in filas:
                w.writerow([f["entidad_id"], f["b"], f["R2024"], f["R2025"], f["R2026"], f["obs"]])
            for eid, motivo in excl:
                w.writerow([eid, "", "", "", "", "EXCLUIDA: " + motivo])
    with open(args.salida + "_resultado.json", "w", encoding="utf-8") as fh:
        json.dump(salida, fh, indent=2, ensure_ascii=False)
    log.info("veredicto de H3 (criterio del preregistro, población primaria): %s",
             salida["primaria"]["veredicto"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
