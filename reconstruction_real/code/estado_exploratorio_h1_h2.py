#!/usr/bin/env python3
"""Exploratorios H1 y H2 del dominio Estado (Paraguay). SIN valor de contraste.

Según `PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md` §4, H1 y H2 son
exploratorias: la concentración por año ya está descrita en
`docs/estado-snt.md`. Este script las recalcula de forma reproducible sobre
datos ya vistos y sirve de base para una eventual adenda que las convierta en
confirmatorias con 2026 completo.

H1 estabilidad del núcleo: τ de Kendall del ranking por valor licitado entre
    años consecutivos (entidades presentes en ambos) y si el top-3 es el mismo.
H2 dilución municipal: porción del valor licitado de las entidades de
    `tipo_entidad == municipalidad` por año.

Entrada (--licitado): CSV `entidad_id,entidad_nombre,tipo_entidad,anio,licitado_Gs`
    (licitado complete/active en PYG por entidad y año de publicación, misma
    regla que `docs/estado-snt.md`). Se registra su SHA-256 en el log.
Salida: <prefijo>_h1.csv, <prefijo>_h2.csv y log en
    reconstruction_real/logs/estado_exploratorio_h1_h2_log.txt.
"""
import argparse
import csv
import logging
import os
import sys

from scipy.stats import kendalltau

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.insert(0, RAIZ)
from snt import configurar_log as _configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402

LOG_DIR = os.path.join(SCRIPT_DIR, "..", "logs")
log = logging.getLogger("estado_exploratorio_h1_h2")


def leer_licitado(ruta):
    """{anio: {entidad_id: (nombre, tipo, valor)}}; suma duplicados por entidad-año."""
    datos = {}
    with open(ruta, newline="", encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            anio = int(f["anio"])
            v = float(f["licitado_Gs"]) if f["licitado_Gs"].strip() else 0.0
            por_ent = datos.setdefault(anio, {})
            nom, tipo, previo = por_ent.get(f["entidad_id"], (f["entidad_nombre"], f["tipo_entidad"], 0.0))
            por_ent[f["entidad_id"]] = (nom, tipo, previo + v)
    return datos


def top_n(por_ent, n=3):
    orden = sorted(por_ent.items(), key=lambda kv: (-kv[1][2], kv[0]))
    return [eid for eid, _ in orden[:n]]


def h1(datos):
    """Filas por par de años consecutivos: tau, n comunes y si el top-3 coincide."""
    filas = []
    anios = sorted(datos)
    for a, b in zip(anios, anios[1:]):
        if b != a + 1:
            continue
        comunes = sorted(set(datos[a]) & set(datos[b]))
        if len(comunes) < 3:
            filas.append({"par": "%d-%d" % (a, b), "n_comunes": len(comunes), "tau": "",
                          "top3_a": "|".join(top_n(datos[a])), "top3_b": "|".join(top_n(datos[b])),
                          "mismo_top3": ""})
            continue
        tau, _p = kendalltau([datos[a][e][2] for e in comunes], [datos[b][e][2] for e in comunes])
        ta, tb = top_n(datos[a]), top_n(datos[b])
        filas.append({"par": "%d-%d" % (a, b), "n_comunes": len(comunes), "tau": "%.4f" % tau,
                      "top3_a": "|".join(ta), "top3_b": "|".join(tb),
                      "mismo_top3": str(set(ta) == set(tb))})
    return filas


def h2(datos):
    filas = []
    for anio in sorted(datos):
        total = sum(v[2] for v in datos[anio].values())
        muni = sum(v[2] for v in datos[anio].values() if v[1] == "municipalidad")
        n_muni = sum(1 for v in datos[anio].values() if v[1] == "municipalidad")
        filas.append({"anio": anio, "total_Gs": "%.0f" % total, "municipal_Gs": "%.0f" % muni,
                      "n_municipalidades": n_muni,
                      "porcion_municipal_pct": "%.2f" % (100.0 * muni / total) if total > 0 else ""})
    return filas


def escribir(ruta, filas):
    if not filas:
        return
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--licitado", required=True)
    ap.add_argument("--salida", required=True, help="prefijo de salida")
    args = ap.parse_args(argv)
    global log
    log = _configurar_log(nombre="estado_exploratorio_h1_h2", log_dir=LOG_DIR,
                          log_file="estado_exploratorio_h1_h2_log.txt")
    log.info("entrada: %s sha256=%s", args.licitado, sha256(args.licitado))
    datos = leer_licitado(args.licitado)
    log.info("años: %s", sorted(datos))
    f1, f2 = h1(datos), h2(datos)
    for fila in f1:
        log.info("H1 %s n=%s tau=%s mismo_top3=%s", fila["par"], fila["n_comunes"], fila["tau"], fila["mismo_top3"])
    for fila in f2:
        log.info("H2 %s porcion_municipal=%s%%", fila["anio"], fila["porcion_municipal_pct"])
    escribir(args.salida + "_h1.csv", f1)
    escribir(args.salida + "_h2.csv", f2)
    log.info("EXPLORATORIO: estos números no cuentan como contraste (preregistro §4).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
