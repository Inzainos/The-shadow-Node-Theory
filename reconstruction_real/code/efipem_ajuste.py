#!/usr/bin/env python3
"""Ajustes SNT sobre la EFIPEM de INEGI (finanzas públicas estatales, México, 1989-2025).

Origen: reconstrucción del script que generó `data/efipem_snt_fit.csv` el
2026-11-06. Ese script nunca se versionó; existía solo como un bloque
heredoc ejecutado por opencode, registrado en
`~/.local/share/opencode/log/opencode.log` (línea 117858,
timestamp 2026-11-06T07:08:23Z, run 888a88a3). Esta versión conserva su
receta línea a línea:

    agg = df.groupby(['ANIO', 'CVE_ENT', 'TEMA'])['VALOR'].sum()
    para TEMA en (Ingresos, Egresos):
        nat(ANIO) = suma de VALOR sobre las entidades
        R = nat / VALOR            (R = hub/nodo: total nacional / estado)
        t = ANIO - min(ANIO) + 1   (por entidad)
        ajuste log-log con snt.ajuste_loglog sobre R > 0, al menos 3 puntos
    salida: CVE_ENT, TEMA, b, a, n

Los cambios frente al original son solo de procedencia y forma: lee los CSV
directamente del zip de INEGI versionado (y verifica su SHA-256) en vez de
`/tmp/efipem/`, en orden de nombre de archivo; no dibuja las figuras.

Recetas:
  original   suma VALOR sobre TODOS los niveles de CATEGORIA (Tema, Capítulo,
             Concepto, Partida Genérica, Subpartida Genérica). Cada peso se
             cuenta varias veces (una por nivel de desglose). Es la receta
             que produjo las cifras citadas (62 ajustes, b media -0.049).
  solo_tema  corrección declarada: solo CATEGORIA == 'Tema' (el total de
             ingresos o de egresos de cada estado), sin doble conteo. En la
             EFIPEM el «Total de ingresos» es igual al «Total de egresos» en
             cada entidad-año, así que sus 62 ajustes son 31 series distintas,
             cada una dos veces (el log lo comprueba).

Salvedad de cuota (auditoría 2026-12-08, fila 26): el total «nacional» es la
suma de los 31 gobiernos estatales que difunde la EFIPEM (no incluye a la
Ciudad de México, CVE 09) e INCLUYE al propio estado, así que R = total /
estado = 1 / cuota del estado.

Control de autocorrelación (el del corpus, `code/snt_utils_v32.py`):
`fit_powerlaw` (Durbin-Watson, rho = 1 - DW/2; p de la pendiente con error
estándar Newey-West/HAC) y `corregir_corpus` (n_eff de Bartlett; significancia
con cota inferior y superior AR(1), gate n_eff >= 3).

Uso:
  python reconstruction_real/code/efipem_ajuste.py \
      --zip reconstruction_real/data/efipem/efipem_estatal_anual_1989_2025.zip \
      --salida reconstruction_real/data/efipem
"""
import argparse
import io
import logging
import os
import sys
import zipfile

import numpy as np
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "code"))
from snt import ajuste_loglog, configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402
from snt_utils_v32 import corregir_corpus, fit_powerlaw  # noqa: E402

log = logging.getLogger("efipem_ajuste")

SHA_ZIP = "c1d00984c1eb244805f2f3af20be291c90a4076ca3bd5f4302b96ab4e61a4cac"
PREFIJO_CIFRAS = "efipem_estatal_anual_tr_cifra_"
TEMAS = ["Ingresos", "Egresos"]


def leer_zip(ruta):
    digest = sha256(ruta)
    if digest != SHA_ZIP:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: abortando." % (ruta, digest, SHA_ZIP))
    log.info("zip verificado: %s sha256=%s", ruta, digest)
    with zipfile.ZipFile(ruta) as z:
        nombres = sorted(n for n in z.namelist() if os.path.basename(n).startswith(PREFIJO_CIFRAS))
        partes = [pd.read_csv(io.BytesIO(z.read(n))) for n in nombres]
    df = pd.concat(partes, ignore_index=True)
    log.info("archivos de cifras: %d; filas: %d; años %d-%d; entidades: %d",
             len(nombres), len(df), df.ANIO.min(), df.ANIO.max(), df.CVE_ENT.nunique())
    log.info("filas por CATEGORIA: %s", df.CATEGORIA.value_counts().to_dict())
    tema = df[df.CATEGORIA == "Tema"].pivot_table(index=["ANIO", "CVE_ENT"], columns="TEMA",
                                                  values="VALOR", aggfunc="sum")
    log.info("nivel Tema: Total de ingresos == Total de egresos en %d de %d entidad-años",
             int((tema["Ingresos"] == tema["Egresos"]).sum()), len(tema))
    return df


def ajustar(df, receta):
    """(ajustes, series): la receta del script original sobre df."""
    if receta == "solo_tema":
        df = df[df.CATEGORIA == "Tema"]
    agg = df.groupby(["ANIO", "CVE_ENT", "TEMA"])["VALOR"].sum().reset_index()
    ajustes, series = [], []
    for tema in TEMAS:
        sub = agg[agg["TEMA"] == tema]
        nat = sub.groupby("ANIO")["VALOR"].sum().reset_index(name="nat")
        sub = sub.merge(nat, on="ANIO")
        sub["R"] = sub["nat"] / sub["VALOR"]
        for ent, s in sub.groupby("CVE_ENT"):
            s = s.sort_values("ANIO")
            t = s["ANIO"].values
            t_norm = t - t.min() + 1
            y = s["R"].values
            mask = y > 0
            if mask.sum() < 3:
                continue
            b, loga, _ = ajuste_loglog(t_norm[mask], y[mask])
            ajustes.append({"CVE_ENT": ent, "TEMA": tema, "b": b, "a": np.exp(loga), "n": mask.sum()})
            series.append((ent, tema, t_norm[mask], y[mask]))
    return pd.DataFrame(ajustes), series


def autocorrelacion(series):
    filas = []
    for ent, tema, t, y in series:
        f = fit_powerlaw(t, y)
        filas.append({"CVE_ENT": ent, "TEMA": tema, "b": f["b"], "n": f["n"], "se_b": f["se_b"],
                      "p_exacto": f["p_exacto"], "dw": f["dw"], "p_newey_west": f["p_ar1"]})
    out, resumen = corregir_corpus(filas)
    tabla = pd.DataFrame(out)
    tabla["sig_nominal"] = tabla["p_exacto"] < 0.05
    tabla["sig_newey_west"] = tabla["p_newey_west"] < 0.05
    cols = ["CVE_ENT", "TEMA", "b", "n", "se_b", "p_exacto", "sig_nominal", "dw", "rho_ar1", "n_eff",
            "estimable", "p_ar1", "sig_ar1", "sig_ar1_solo_gl", "p_newey_west", "sig_newey_west"]
    return tabla[cols], resumen


def resumen_b(res):
    b = res["b"]
    return {"n": len(res), "media": round(float(b.mean()), 3), "mediana": round(float(b.median()), 3),
            "b<0": int((b < 0).sum()), "0<=b<1": int(((b >= 0) & (b < 1)).sum()), "b>=1": int((b >= 1).sum()),
            "media_Ingresos": round(float(b[res.TEMA == "Ingresos"].mean()), 3),
            "media_Egresos": round(float(b[res.TEMA == "Egresos"].mean()), 3)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--zip", required=True)
    ap.add_argument("--salida", required=True, help="directorio de salida")
    args = ap.parse_args(argv)
    global log
    log = configurar_log(nombre="efipem_ajuste", log_dir=args.salida, log_file="efipem_ajuste_log.txt")
    log.info("script sha256=%s", sha256(os.path.abspath(__file__)))
    df = leer_zip(args.zip)
    for receta, sufijo in (("original", ""), ("solo_tema", "_solo_tema")):
        res, series = ajustar(df, receta)
        ruta = os.path.join(args.salida, "efipem_snt_fit%s.csv" % sufijo)
        res.to_csv(ruta, index=False, lineterminator="\n")
        log.info("receta %s: %s -> %s sha256=%s", receta, resumen_b(res), ruta, sha256(ruta))
        tabla, resumen = autocorrelacion(series)
        ruta_ac = os.path.join(args.salida, "efipem_autocorrelacion%s.csv" % sufijo)
        tabla.to_csv(ruta_ac, index=False, lineterminator="\n")
        log.info("receta %s, AR(1): series=%d rho_ar1 mediana=%.3f n_eff mediano=%.2f estimables=%d "
                 "sig nominal=%d sig AR(1) cota inf=%d cota sup=%d sig Newey-West=%d -> %s sha256=%s",
                 receta, len(tabla), tabla.rho_ar1.median(), tabla.n_eff.median(), resumen["n_estimables"],
                 int(tabla.sig_nominal.sum()), resumen["n_sig_ar1"], resumen["n_sig_ar1_solo_gl"],
                 int(tabla.sig_newey_west.sum()),
                 ruta_ac, sha256(ruta_ac))
    return 0


if __name__ == "__main__":
    sys.exit(main())
