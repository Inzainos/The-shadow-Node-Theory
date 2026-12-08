#!/usr/bin/env python3
"""Prueba confirmatoria H3-BIS (Finanzas, estadísticas bancarias locacionales del BIS).

Implementa lo fijado en
  reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md
y en su adenda 1 (mapeo de columnas, exclusiones y SHA-256 de este script).

H3-BIS: el signo de b del ajuste R(t) = a·t^b por contraparte, congelado con el
stock anual (cuarto trimestre) hasta el año de ajuste, predice el signo de
R(año de prueba) - R(año base). b > 0 predice que R sube; b < 0, que R baja.

Dos modos (el congelamiento ocurre antes de ver nada del periodo de prueba):
  congelar  Lee la matriz pero solo usa trimestres hasta el año de ajuste
            (descarta las demás filas al leer), calcula b por contraparte y
            escribe <salida>_b_congelados.csv. Ese CSV se registra con su
            SHA-256 en una adenda ANTES de correr `probar`.
  probar    Exige --sha-b (el de la adenda); aborta si el CSV de b no lo
            cumple. Lee los años de prueba, calcula la dirección observada,
            las líneas base y el veredicto.

Perfiles (preregistro §3 y §4):
  retro  ajuste 2000-2019, base 2019, prueba 2025, persistencia = R2019 - R2013
  prosp  ajuste 2000-2025, base 2025, prueba 2026, persistencia = R2025 - R2024
         Regla de muestra emparejada (adenda 4): en cada variante se excluye de
         la población toda contraparte con menos de N_MIN puntos (R > 0) en su
         serie de ajuste en esa variante, o con R_base <= 0; así la población y
         el nulo AR(1) son la misma. El perfil retro NO la aplica (su resultado
         ya está registrado con la adenda 3 y no se toca).

Matriz de entrada: bis-lbs-transfronterizo.csv (SHA-256 verificado contra el
manifiesto; si no coincide, ABORTA). Columnas: rep_iso3, cp_iso3, posicion
('claims'), trimestre ('AAAA-Qn'), valor_usd_millones, obs_status.

R_c(t) = X_c(t) / (T(t) - X_c(t)); X_c = claims sobre la contraparte c sumados
sobre los declarantes, stock del 4.º trimestre; T = suma de X_c sobre las
contrapartes que son un solo país o jurisdicción (se excluye WLD). Celdas
vacías quedan vacías: no se interpola.

Nulo AR(1): igual que estado_h3_prueba.py (x = log10 R; mu, phi acotado a
[0; 0.995], sigma de los residuos), pero con k pasos hasta el año de prueba;
semilla 20261208, 2000 réplicas, 10000 en el bootstrap por contraparte.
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
sys.path.insert(0, SCRIPT_DIR)
from snt import configurar_log as _configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402
import estado_h3_prueba as base  # noqa: E402  (tasa, bootstrap, _ar1_params, veredicto)

LOG_DIR = os.path.join(SCRIPT_DIR, "..", "logs")
log = logging.getLogger("bis_h3_prueba")

SHA_MATRIZ = "bd8b7206519bd78df51ef62bbfb6cf849b96a8c9c68718b8463a3587afc629e3"
AGREGADOS = {"WLD"}
TOP5 = {"USA", "GBR", "FRA", "CYM", "DEU"}
ANIO_ORIGEN = 1999            # t = año - 1999 (2000 -> t = 1)
N_MIN = 10
SEMILLA = 20261208
REPLICAS_NULO = 2000
REPLICAS_BOOT = 10000
PERFILES = {
    "retro": {"ajuste": 2019, "base": 2019, "prueba": 2025, "previo": 2013},
    "prosp": {"ajuste": 2025, "base": 2025, "prueba": 2026, "previo": 2024, "muestra_emparejada": True},
}


def _signo(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)


def leer_matriz(ruta, max_anio, sin_break=False, sha_esperado=None):
    """{(rep, cp, año): valor} del 4.º trimestre, solo año <= max_anio.

    Aborta si el SHA-256 no coincide. Descarta al leer cualquier fila posterior
    a max_anio (en el modo congelar no se usa ningún dato del periodo de prueba).
    """
    sha_esperado = sha_esperado or SHA_MATRIZ
    digest = sha256(ruta)
    if digest != sha_esperado:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: abortando." % (ruta, digest, sha_esperado))
    log.info("matriz verificada: %s (max_anio=%d)", digest, max_anio)
    celdas, stats = {}, {"filas": 0, "no_claims": 0, "no_q4": 0, "fuera_anio": 0,
                         "agregado": 0, "vacias": 0, "autoref": 0, "break": 0, "usadas": 0}
    with open(ruta, newline="", encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            stats["filas"] += 1
            if f["posicion"] != "claims":
                stats["no_claims"] += 1
                continue
            anio_s, q = f["trimestre"].split("-")
            if q != "Q4":
                stats["no_q4"] += 1
                continue
            anio = int(anio_s)
            if anio > max_anio:
                stats["fuera_anio"] += 1
                continue
            if f["cp_iso3"] in AGREGADOS:
                stats["agregado"] += 1
                continue
            if f["rep_iso3"] == f["cp_iso3"]:
                stats["autoref"] += 1
                continue
            if not f["valor_usd_millones"].strip():
                stats["vacias"] += 1
                continue
            es_break = f["obs_status"].strip().upper().startswith("B")
            stats["break"] += int(es_break)
            if sin_break and es_break:
                continue
            clave = (f["rep_iso3"], f["cp_iso3"], anio)
            celdas[clave] = celdas.get(clave, 0.0) + float(f["valor_usd_millones"])
            stats["usadas"] += 1
    log.info("lectura: %s", stats)
    return celdas, stats


def construir_R(celdas, declarantes=None):
    """({cp: {año: R}}, {cp: {año: X}}). declarantes limita el conjunto de rep."""
    X = {}
    for (rep, cp, anio), v in celdas.items():
        if declarantes is not None and rep not in declarantes:
            continue
        X.setdefault(cp, {})
        X[cp][anio] = X[cp].get(anio, 0.0) + v
    T = {}
    for cp, s in X.items():
        for a, v in s.items():
            T[a] = T.get(a, 0.0) + v
    R = {}
    for cp, s in X.items():
        for a, v in s.items():
            resto = T[a] - v
            if v > 0 and resto > 0:
                R.setdefault(cp, {})[a] = v / resto
    return R, X


def declarantes_constantes(celdas, anio_ini, anio_fin):
    """Declarantes con al menos una celda con valor en el Q4 de cada año."""
    por_rep = {}
    for (rep, cp, anio) in celdas:
        por_rep.setdefault(rep, set()).add(anio)
    anios = set(range(anio_ini, anio_fin + 1))
    return {r for r, s in por_rep.items() if anios <= s}


def ajustar_b(serie, anio_ajuste):
    """b del ajuste log-log R = a·t^b con t = año - 1999; None si n < N_MIN."""
    pts = [(a - ANIO_ORIGEN, r) for a, r in sorted(serie.items()) if a <= anio_ajuste and r > 0]
    if len(pts) < N_MIN:
        return None
    x = np.log([t for t, _ in pts])
    y = np.log([r for _, r in pts])
    if np.ptp(x) == 0:
        return None
    A = np.vstack([x, np.ones(len(x))]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    b = coef[0]
    yh = A @ coef
    ss_res = float(np.sum((y - yh) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    return float(b), (1 - ss_res / ss_tot if ss_tot > 0 else 0.0), len(pts)


def congelar(celdas, perfil, declarantes=None):
    R, _ = construir_R(celdas, declarantes)
    out = []
    for cp in sorted(R):
        aj = ajustar_b(R[cp], perfil["ajuste"])
        if aj is not None:
            out.append({"cp_iso3": cp, "b": aj[0], "r2": aj[1], "n": aj[2]})
    return out


def escribir_b(ruta, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["cp_iso3", "b", "r2", "n"])
        w.writeheader()
        for f in filas:
            w.writerow({"cp_iso3": f["cp_iso3"], "b": repr(f["b"]), "r2": repr(f["r2"]), "n": f["n"]})


def leer_b(ruta, sha_esperado):
    digest = sha256(ruta)
    if digest != sha_esperado:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: los b no son los congelados." % (ruta, digest, sha_esperado))
    with open(ruta, newline="", encoding="utf-8") as fh:
        return {f["cp_iso3"]: float(f["b"]) for f in csv.DictReader(fh)}


def poblacion(b_cong, R, X, perfil, excluir=()):
    filas, excluidas = [], []
    for cp, b in sorted(b_cong.items()):
        if cp in excluir:
            continue
        s = R.get(cp, {})
        if perfil["base"] not in s or perfil["prueba"] not in s:
            excluidas.append((cp, "sin R en %d o %d" % (perfil["base"], perfil["prueba"])))
            continue
        if perfil.get("muestra_emparejada"):
            pts = [r for a, r in s.items() if a <= perfil["ajuste"] and r > 0]
            if len(pts) < N_MIN or s[perfil["base"]] <= 0:
                excluidas.append((cp, "serie < %d puntos o R_base <= 0 en la variante" % N_MIN))
                continue
        obs = _signo(s[perfil["prueba"]] - s[perfil["base"]])
        if obs == 0:
            excluidas.append((cp, "sin dirección"))
            continue
        prev = s.get(perfil["previo"])
        filas.append({"cp_iso3": cp, "b": b, "R_previo": prev, "R_base": s[perfil["base"]],
                      "R_prueba": s[perfil["prueba"]], "obs": obs,
                      "X_base": X[cp][perfil["base"]],
                      "serie": {a: r for a, r in s.items() if a <= perfil["ajuste"]}})
    return filas, excluidas


def vectores(filas):
    obs = np.array([f["obs"] for f in filas])
    pred_b = np.array([_signo(f["b"]) for f in filas])
    mayoritaria = 1 if np.sum(obs == 1) >= np.sum(obs == -1) else -1
    pred_i = np.full(len(filas), mayoritaria, dtype=int)
    pred_ii = np.array([_signo(f["R_base"] - f["R_previo"]) if f["R_previo"] is not None else 0
                        for f in filas])
    return obs, pred_b, pred_i, pred_ii


def nulo_ar1(filas, perfil, rng, replicas=REPLICAS_NULO):
    k = perfil["prueba"] - perfil["base"]
    sub = []
    for f in filas:
        pts = [(a, r) for a, r in sorted(f["serie"].items()) if r > 0]
        if len(pts) >= N_MIN and f["R_base"] > 0:
            x = np.log10([r for _, r in pts])
            sub.append((f, base._ar1_params(x), math.log10(f["R_base"])))
    if not sub:
        return {"n": 0, "acc_obs": float("nan"), "p": float("nan")}
    signo_b = np.array([_signo(f["b"]) for f, _, _ in sub])
    obs = np.array([f["obs"] for f, _, _ in sub])
    acc_obs = base.tasa(obs, signo_b)
    mu = np.array([p[0] for _, p, _ in sub])
    phi = np.array([p[1] for _, p, _ in sub])
    sig = np.array([p[2] for _, p, _ in sub])
    x0 = np.array([x for _, _, x in sub])
    accs = np.empty(replicas)
    for r in range(replicas):
        x = x0.copy()
        for _ in range(k):
            x = mu + phi * (x - mu) + rng.normal(0.0, 1.0, len(sub)) * sig
        accs[r] = np.mean(np.where(x > x0, 1, -1) == signo_b)
    return {"n": len(sub), "acc_obs": float(acc_obs), "acc_nulo_media": float(np.mean(accs)),
            "p": float(np.mean(accs >= acc_obs))}


def analizar(filas, excluidas, perfil, etiqueta, semilla=SEMILLA,
             replicas_boot=REPLICAS_BOOT, replicas_nulo=REPLICAS_NULO):
    obs, pb, pi, pii = vectores(filas)
    rng = np.random.default_rng(semilla)
    ic = base.bootstrap(obs, pb, pi, pii, rng, replicas_boot)
    w = np.array([f["X_base"] for f in filas], dtype=float)
    acc_pond = float(np.sum(w * (obs == pb)) / np.sum(w)) if len(filas) and np.sum(w) > 0 else float("nan")
    res = {
        "poblacion": etiqueta, "n": len(filas), "excluidas": len(excluidas),
        "n_obs_sube": int(np.sum(obs == 1)), "n_obs_baja": int(np.sum(obs == -1)),
        "acc_b": base.tasa(obs, pb), "acc_b_balanceada": base.tasa_balanceada(obs, pb),
        "acc_b_ponderada_X_base": acc_pond,
        "base_i": base.tasa(obs, pi), "base_ii": base.tasa(obs, pii),
        "ic95_acc_b": ic["acc_b"], "ic95_dif_vs_i": ic["dif_i"], "ic95_dif_vs_ii": ic["dif_ii"],
        "nulo_ar1": nulo_ar1(filas, perfil, rng, replicas_nulo),
    }
    res["veredicto"] = base.veredicto(res)
    return res


def escribir_detalle(ruta, filas, excluidas):
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["cp_iso3", "b", "R_previo", "R_base", "R_prueba", "obs"])
        for f in filas:
            w.writerow([f["cp_iso3"], f["b"], f["R_previo"], f["R_base"], f["R_prueba"], f["obs"]])
        for cp, motivo in excluidas:
            w.writerow([cp, "", "", "", "", "EXCLUIDA: " + motivo])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("modo", choices=["congelar", "probar"])
    ap.add_argument("--perfil", choices=sorted(PERFILES), required=True)
    ap.add_argument("--matriz", required=True)
    ap.add_argument("--salida", required=True, help="prefijo de salida")
    ap.add_argument("--b", help="CSV de b congelados (modo probar)")
    ap.add_argument("--sha-b", help="SHA-256 del CSV de b registrado en la adenda (modo probar)")
    ap.add_argument("--corte", default="", help="fecha de corte del archivo de prueba (prosp)")
    args = ap.parse_args(argv)
    perfil = PERFILES[args.perfil]
    global log
    log = _configurar_log(nombre="bis_h3_prueba", log_dir=LOG_DIR, log_file="bis_h3_prueba_log.txt")
    log.info("modo=%s perfil=%s %s", args.modo, args.perfil, perfil)

    if args.modo == "congelar":
        celdas, _ = leer_matriz(args.matriz, perfil["ajuste"])
        filas = congelar(celdas, perfil)
        ruta = args.salida + "_b_congelados.csv"
        escribir_b(ruta, filas)
        log.info("b congelados: %d contrapartes -> %s sha256=%s", len(filas), ruta, sha256(ruta))
        print(ruta, sha256(ruta))
        return 0

    if not args.b or not args.sha_b:
        raise SystemExit("el modo probar exige --b y --sha-b (el de la adenda).")
    b_cong = leer_b(args.b, args.sha_b)
    celdas, stats = leer_matriz(args.matriz, perfil["prueba"])
    R, X = construir_R(celdas)
    salida = {"perfil": args.perfil, "corte": args.corte, "sha256_matriz": SHA_MATRIZ,
              "sha256_b": args.sha_b, "lectura": stats}
    # constantes: declarantes presentes en todos los Q4 2000..prueba
    const = declarantes_constantes(celdas, 2000, perfil["prueba"])
    Rc, Xc = construir_R(celdas, declarantes=const)
    celdas_sb, _ = leer_matriz(args.matriz, perfil["prueba"], sin_break=True)
    Rsb, Xsb = construir_R(celdas_sb)
    variantes = [("primaria", R, X, ()), ("sin_top5", R, X, TOP5),
                 ("declarantes_constantes", Rc, Xc, ()), ("sin_filas_break", Rsb, Xsb, ())]
    for etiqueta, R_, X_, excl in variantes:
        filas, ex = poblacion(b_cong, R_, X_, perfil, excluir=excl)
        res = analizar(filas, ex, perfil, etiqueta)
        salida[etiqueta] = res
        if res["nulo_ar1"]["n"] != res["n"]:
            log.warning("%s: n_pob=%d distinto de n_nulo=%d; la adenda debe explicar la contraparte",
                        etiqueta, res["n"], res["nulo_ar1"]["n"])
        log.info("%s: n_pob=%d n_nulo=%d acc_b=%.3f base_i=%.3f base_ii=%.3f IC95=%s p_AR1=%s -> %s",
                 etiqueta, res["n"], res["nulo_ar1"]["n"], res["acc_b"], res["base_i"], res["base_ii"],
                 res["ic95_acc_b"], res["nulo_ar1"]["p"], res["veredicto"])
        escribir_detalle("%s_detalle_%s.csv" % (args.salida, etiqueta), filas, ex)
    salida["declarantes_constantes"]["declarantes"] = sorted(const)
    with open(args.salida + "_resultado.json", "w", encoding="utf-8") as fh:
        json.dump(salida, fh, indent=2, ensure_ascii=False)
    log.info("veredicto de H3-BIS (población primaria): %s", salida["primaria"]["veredicto"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
