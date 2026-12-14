#!/usr/bin/env python3
"""Prueba confirmatoria H3-E (dominio Energía, nivel país, OWID).

Implementa lo fijado en
  reconstruction_real/preregistro/PREREGISTRO_ENERGIA_2026-12-14.md (§2.1, §3)
  reconstruction_real/preregistro/ADENDA0_ENERGIA_PANEL_2026-12-14.md (panel)
y en las adendas 1 (estructura, exclusiones, panel y SHA-256 de este script)
y 2 (b congelados).

H3-E: el signo de b del ajuste R(t) = a·t^b, congelado con la serie anual
hasta 2019, predice la dirección de R(2024) - R(2019). b > 0 predice que R
sube; b < 0, que R baja.

Modos, en este orden (preregistro §2.1):
  estructura  Solo disponibilidad: lee `country`, `iso_code`, `year` y si la
              celda de `electricity_generation_twh` está vacía o no. NUNCA
              convierte una celda a número. Escribe la lista de entidades
              (país / excluida y motivo) y la pertenencia a cada panel.
  congelar    Lee valores SOLO hasta 2019 (las celdas de 2020-2024 no se
              convierten: solo cuenta su disponibilidad, para el panel).
              Calcula b por país en cada análisis, marca el top-5 de
              generadores de 2019 dentro del panel principal y escribe
              <salida>_b_congelados.csv. Ese CSV se registra con su SHA-256 en
              la adenda 2 ANTES de correr `probar`.
  probar      Exige --b y --sha-b (el de la adenda 2); aborta si no coincide.
              Lee hasta 2024 y calcula dirección observada, líneas base, nulo
              AR(1), IC95 y veredicto en cada análisis y sensibilidad.
  hindcast    Exploratorio, solo después de `probar` (adenda 1): b ajustados
              con datos hasta 2014 contra la dirección 2014->2019 y
              2014->2024. Sin valor de contraste.

Entidades (adenda 1): cuenta como país toda fila cuyo `iso_code` es un código
ISO 3166-1 alfa-3 (tres letras mayúsculas). Se excluyen las filas con
`iso_code` vacío (agregados y entidades históricas) y cualquier otro código.

Análisis (adenda 0):
  principal           panel P = países con dato en todos los años 2000-2024;
                      R_c(t) = X_c(t) / (T_P(t) - X_c(t)), t >= 2000;
                      ajuste 2000-2019, t = año - 1999.
  panel_1985          panel con dato en todos los años 1985-2024; t >= 1985;
                      ajuste 1985-2019, t = año - 1984 (sensibilidad).
  total_con_entradas  T(t) = suma sobre todos los países con dato en t,
                      t >= 2000; ajuste 2000-2019, t = año - 1999 (sensibilidad).
  sin_top5_2019       el principal sin los cinco mayores generadores de 2019
                      del panel principal (se quitan de la población; T_P no
                      cambia). La ponderada por X_c(2019) va en el principal.
Celdas vacías quedan vacías; no se interpola. Solo R > 0 entra al ajuste.
Ajuste log-log por mínimos cuadrados, n >= 10.

Líneas base, nulo AR(1) (k pasos, phi en [0; 0.995], 2000 réplicas) e IC95
(bootstrap sobre países, 10000 réplicas): mismo procedimiento que H3-BIS
(`bis_h3_prueba.analizar`), semilla 20261210. Persistencia: dirección de
R(2019) - R(2014); si falta R(2014), no predice y cuenta como fallo.

Criterio: el de BIS/Estado (`estado_h3_prueba.veredicto`); si da «no
concluyente» y el límite superior del IC95 queda por debajo de la mejor línea
base, se reporta «no concluyente — por debajo de la línea base».
"""
import argparse
import csv
import json
import logging
import os
import re
import sys

import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, SCRIPT_DIR)
from snt import configurar_log as _configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402
import estado_h3_prueba as base  # noqa: E402  (veredicto)
import bis_h3_prueba as bis  # noqa: E402  (analizar: líneas base, bootstrap, nulo AR(1))

log = logging.getLogger("energia_h3e_prueba")

SHA_OWID = "9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de"
VARIABLE = "electricity_generation_twh"
ANIO_DISP_INI = 1980          # disponibilidad que se registra en `estructura`
ANIO_VALORES_INI = 1985       # primer año cuyo valor se convierte a número
ANIO_AJUSTE = 2019
ANIO_PRUEBA = 2024
N_MIN = 10
SEMILLA = 20261210
REPLICAS_NULO = 2000
REPLICAS_BOOT = 10000
PERFIL = {"ajuste": 2019, "base": 2019, "prueba": 2024, "previo": 2014}
HINDCAST = {"h2014_2019": {"ajuste": 2014, "base": 2014, "prueba": 2019, "previo": 2009},
            "h2014_2024": {"ajuste": 2014, "base": 2014, "prueba": 2024, "previo": 2004}}
ANALISIS = {
    "principal": {"panel": (2000, 2024), "ini": 2000, "origen": 1999},
    "panel_1985": {"panel": (1985, 2024), "ini": 1985, "origen": 1984},
    "total_con_entradas": {"panel": None, "ini": 2000, "origen": 1999},
}
ISO3 = re.compile(r"[A-Z]{3}")
POR_DEBAJO = "no concluyente — por debajo de la línea base"


def _a_numero(celda):
    """Única conversión de una celda de la variable a número."""
    return float(celda)


def clasificar(iso):
    """(es_pais, motivo de exclusión)."""
    if ISO3.fullmatch(iso or ""):
        return True, ""
    if not iso:
        return False, "iso_code vacío (agregado o entidad histórica)"
    return False, "código no ISO 3166-1 alfa-3"


def leer_owid(ruta, max_anio_valores=None, sha_esperado=None):
    """Lee el CSV de OWID verificando su SHA-256.

    Devuelve (meta, disponible, valores, stats):
      meta       columnas, {iso_code: country} y etiquetas sin código.
      disponible {iso: set(años)} con celda no vacía, años 1980..2024.
      valores    {iso: {año: float}} solo si max_anio_valores no es None, y solo
                 para años 1985..max_anio_valores; ninguna otra celda se
                 convierte a número.
    """
    sha_esperado = sha_esperado or SHA_OWID
    digest = sha256(ruta)
    if digest != sha_esperado:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: abortando." % (ruta, digest, sha_esperado))
    log.info("OWID verificado: %s sha256=%s", ruta, digest)
    entidades, sin_codigo, disponible, valores = {}, set(), {}, {}
    stats = {"filas": 0, "fuera_rango": 0, "vacias": 0, "con_dato": 0, "valores_leidos": 0,
             "celdas_no_convertidas": 0, "duplicadas": 0}
    vistos = set()
    with open(ruta, newline="", encoding="utf-8") as fh:
        lector = csv.DictReader(fh)
        columnas = lector.fieldnames
        for f in lector:
            stats["filas"] += 1
            iso, nombre, anio = f["iso_code"].strip(), f["country"].strip(), int(f["year"])
            if iso:
                entidades[iso] = nombre
            else:
                sin_codigo.add(nombre)
            if anio < ANIO_DISP_INI or anio > ANIO_PRUEBA:
                stats["fuera_rango"] += 1
                continue
            clave = (iso or nombre, anio)
            if clave in vistos:
                stats["duplicadas"] += 1
            vistos.add(clave)
            celda = f[VARIABLE]
            if not celda.strip():
                stats["vacias"] += 1
                continue
            stats["con_dato"] += 1
            if not iso:
                continue
            disponible.setdefault(iso, set()).add(anio)
            if max_anio_valores is not None and ANIO_VALORES_INI <= anio <= max_anio_valores:
                valores.setdefault(iso, {})[anio] = _a_numero(celda)
                stats["valores_leidos"] += 1
            else:
                stats["celdas_no_convertidas"] += 1
    log.info("lectura (max_anio_valores=%s): %s", max_anio_valores, stats)
    return {"columnas": columnas, "entidades": entidades, "sin_codigo": sorted(sin_codigo)}, \
        disponible, valores, stats


def paises(entidades):
    return sorted(iso for iso in entidades if clasificar(iso)[0])


def panel_constante(disponible, lista_paises, ini, fin):
    anios = set(range(ini, fin + 1))
    return sorted(c for c in lista_paises if anios <= disponible.get(c, set()))


def miembros(analisis, disponible, lista):
    cfg = ANALISIS[analisis]
    if cfg["panel"] is None:
        return lista
    return panel_constante(disponible, lista, *cfg["panel"])


def construir_R(valores, miembros_, ini):
    """({c: {año: R}}, {c: {año: X}}), años >= ini, T(t) = suma sobre miembros con dato en t."""
    X = {c: {a: v for a, v in valores[c].items() if a >= ini} for c in miembros_ if c in valores}
    T = {}
    for s in X.values():
        for a, v in s.items():
            T[a] = T.get(a, 0.0) + v
    R = {}
    for c, s in X.items():
        for a, v in s.items():
            resto = T[a] - v
            if v > 0 and resto > 0:
                R.setdefault(c, {})[a] = v / resto
    return R, X


def ajustar_b(serie, ini, fin, origen):
    """(b, r2, n) del ajuste log-log R = a·t^b, t = año - origen, años ini..fin; None si n < 10."""
    pts = [(a - origen, r) for a, r in sorted(serie.items()) if ini <= a <= fin and r > 0]
    if len(pts) < N_MIN:
        return None
    x = np.log([t for t, _ in pts])
    y = np.log([r for _, r in pts])
    A = np.vstack([x, np.ones(len(x))]).T
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    yh = A @ coef
    ss_res = float(np.sum((y - yh) ** 2))
    ss_tot = float(np.sum((y - y.mean()) ** 2))
    return float(coef[0]), (1 - ss_res / ss_tot if ss_tot > 0 else 0.0), len(pts)


def veredicto(res):
    v = base.veredicto(res)
    mejor = max(res["base_i"], res["base_ii"])
    if v == "no concluyente" and res["ic95_acc_b"][1] < mejor:
        return POR_DEBAJO
    return v


def poblacion(b_cong, R, X, perfil, excluir=()):
    filas, excluidas = [], []
    for c, b in sorted(b_cong.items()):
        if c in excluir:
            continue
        s = R.get(c, {})
        if perfil["base"] not in s or perfil["prueba"] not in s:
            excluidas.append((c, "sin R > 0 en %d o %d" % (perfil["base"], perfil["prueba"])))
            continue
        obs = bis._signo(s[perfil["prueba"]] - s[perfil["base"]])
        if obs == 0:
            excluidas.append((c, "sin dirección"))
            continue
        filas.append({"cp_iso3": c, "b": b, "R_previo": s.get(perfil["previo"]), "R_base": s[perfil["base"]],
                      "R_prueba": s[perfil["prueba"]], "obs": obs, "X_base": X[c][perfil["base"]],
                      "serie": {a: r for a, r in s.items() if a <= perfil["ajuste"]}})
    return filas, excluidas


def correr(filas, ex, perfil, etiqueta):
    res = bis.analizar(filas, ex, perfil, etiqueta, semilla=SEMILLA,
                       replicas_boot=REPLICAS_BOOT, replicas_nulo=REPLICAS_NULO)
    res["veredicto_regla"] = res["veredicto"]
    res["veredicto"] = veredicto(res)
    res["excluidas_detalle"] = [{"iso_code": c, "motivo": m} for c, m in ex]
    if res["nulo_ar1"]["n"] != res["n"]:
        log.warning("%s: n_pob=%d distinto de n_nulo=%d", etiqueta, res["n"], res["nulo_ar1"]["n"])
    log.info("%s: n_pob=%d n_nulo=%d excluidas=%d sube/baja=%d/%d acc_b=%.4f balanceada=%.4f "
             "ponderada_X_base=%.4f base_i=%.4f base_ii=%.4f IC95=%s p_AR1=%s -> %s",
             etiqueta, res["n"], res["nulo_ar1"]["n"], res["excluidas"], res["n_obs_sube"],
             res["n_obs_baja"], res["acc_b"], res["acc_b_balanceada"], res["acc_b_ponderada_X_base"],
             res["base_i"], res["base_ii"], res["ic95_acc_b"], res["nulo_ar1"]["p"], res["veredicto"])
    return res


# ----------------------------------------------------------------- estructura
def modo_estructura(args):
    meta, disponible, _, stats = leer_owid(args.owid)
    lista = paises(meta["entidades"])
    paneles = {a: set(miembros(a, disponible, lista)) for a in ("principal", "panel_1985")}
    ruta = args.salida + "_entidades.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["iso_code", "country", "es_pais", "motivo_exclusion", "anios_con_dato_1980_2024",
                    "primer_anio_con_dato", "panel_2000_2024", "panel_1985_2024"])
        for iso in sorted(meta["entidades"]):
            es, motivo = clasificar(iso)
            d = disponible.get(iso, set())
            w.writerow([iso, meta["entidades"][iso], int(es), motivo, len(d), min(d) if d else "",
                        int(iso in paneles["principal"]), int(iso in paneles["panel_1985"])])
        for nom in meta["sin_codigo"]:
            w.writerow(["", nom, 0, clasificar("")[1], "", "", 0, 0])
    por_anio = {a: sum(1 for c in lista if a in disponible.get(c, ())) for a in range(ANIO_DISP_INI, ANIO_PRUEBA + 1)}
    log.info("columnas del archivo: %d; usadas: country, iso_code, year, %s", len(meta["columnas"]), VARIABLE)
    log.info("entidades con código: %d (países ISO3: %d); etiquetas sin código: %d",
             len(meta["entidades"]), len(lista), len(meta["sin_codigo"]))
    log.info("países con celda no vacía por año: %s", por_anio)
    log.info("panel 2000-2024: %d países; panel 1985-2024: %d países",
             len(paneles["principal"]), len(paneles["panel_1985"]))
    log.info("entidades -> %s sha256=%s", ruta, sha256(ruta))
    print(json.dumps({"columnas": len(meta["columnas"]), "variable_presente": VARIABLE in meta["columnas"],
                      "entidades_con_codigo": len(meta["entidades"]), "paises_iso3": len(lista),
                      "etiquetas_sin_codigo": len(meta["sin_codigo"]),
                      "panel_2000_2024": len(paneles["principal"]), "panel_1985_2024": len(paneles["panel_1985"]),
                      "lectura": stats, "archivo": ruta, "sha256": sha256(ruta)},
                     indent=2, ensure_ascii=False))
    return 0


# ------------------------------------------------------------------- congelar
def b_por_analisis(valores, disponible, lista, fin):
    """{analisis: (R, X, {c: (b, r2, n)})} con ajuste hasta `fin`."""
    out = {}
    for analisis, cfg in ANALISIS.items():
        R, X = construir_R(valores, miembros(analisis, disponible, lista), cfg["ini"])
        bs = {}
        for c in sorted(R):
            aj = ajustar_b(R[c], cfg["ini"], fin, cfg["origen"])
            if aj is None:
                log.info("%s: %s sin b (n < %d)", analisis, c, N_MIN)
            else:
                bs[c] = aj
        out[analisis] = (R, X, bs)
    return out


def modo_congelar(args):
    meta, disponible, valores, _ = leer_owid(args.owid, max_anio_valores=ANIO_AJUSTE)
    lista = paises(meta["entidades"])
    res = b_por_analisis(valores, disponible, lista, ANIO_AJUSTE)
    _, Xp, _ = res["principal"]
    top5 = sorted(Xp, key=lambda c: Xp[c][2019], reverse=True)[:5]
    log.info("top-5 de generadores 2019 dentro del panel principal: %s", top5)
    ruta = args.salida + "_b_congelados.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["analisis", "iso_code", "country", "b", "r2", "n", "top5_2019"])
        for analisis, (_, _, bs) in res.items():
            for c, (b, r2, n) in bs.items():
                w.writerow([analisis, c, meta["entidades"][c], repr(b), repr(r2), n,
                            int(analisis == "principal" and c in top5)])
            vals = [v[0] for v in bs.values()]
            log.info("%s: %d países con b (b>0: %d, b<0: %d)", analisis, len(vals),
                     sum(v > 0 for v in vals), sum(v < 0 for v in vals))
    log.info("b congelados -> %s sha256=%s", ruta, sha256(ruta))
    print(ruta, sha256(ruta))
    return 0


# --------------------------------------------------------------------- probar
def leer_b(ruta, sha_esperado):
    digest = sha256(ruta)
    if digest != sha_esperado:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: los b no son los congelados." % (ruta, digest, sha_esperado))
    b, top5 = {a: {} for a in ANALISIS}, set()
    with open(ruta, newline="", encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            b[f["analisis"]][f["iso_code"]] = float(f["b"])
            if f["top5_2019"] == "1":
                top5.add(f["iso_code"])
    return b, top5


def modo_probar(args):
    if not args.b or not args.sha_b:
        raise SystemExit("el modo probar exige --b y --sha-b (el de la adenda 2).")
    b_cong, top5 = leer_b(args.b, args.sha_b)
    meta, disponible, valores, stats = leer_owid(args.owid, max_anio_valores=ANIO_PRUEBA)
    lista = paises(meta["entidades"])
    salida = {"sha256_owid": SHA_OWID, "sha256_b": args.sha_b, "sha256_script": sha256(os.path.abspath(__file__)),
              "semilla": SEMILLA, "perfil": PERFIL, "lectura": stats, "top5_2019": sorted(top5)}
    variantes = [(a, a, ()) for a in ANALISIS] + [("sin_top5_2019", "principal", top5)]
    for etiqueta, analisis, excl in variantes:
        cfg = ANALISIS[analisis]
        m = miembros(analisis, disponible, lista)
        R, X = construir_R(valores, m, cfg["ini"])
        filas, ex = poblacion(b_cong[analisis], R, X, PERFIL, excluir=excl)
        res = correr(filas, ex, PERFIL, etiqueta)
        res["miembros_denominador"] = len(m)
        salida[etiqueta] = res
        bis.escribir_detalle("%s_detalle_%s.csv" % (args.salida, etiqueta), filas, ex)
    # Claves distintas de las de los análisis (en la corrida 1 «panel_1985» pisó su resultado; adenda 3).
    salida["miembros_panel_principal"] = miembros("principal", disponible, lista)
    salida["miembros_panel_1985"] = miembros("panel_1985", disponible, lista)
    with open(args.salida + "_resultado.json", "w", encoding="utf-8") as fh:
        json.dump(salida, fh, indent=2, ensure_ascii=False)
    log.info("veredicto de H3-E (análisis principal): %s", salida["principal"]["veredicto"])
    print(json.dumps({e: salida[e]["veredicto"] for e, _, _ in variantes}, ensure_ascii=False))
    return 0


# ------------------------------------------------------------------ hindcast
def modo_hindcast(args):
    meta, disponible, valores, stats = leer_owid(args.owid, max_anio_valores=ANIO_PRUEBA)
    lista = paises(meta["entidades"])
    salida = {"exploratorio": True, "sha256_owid": SHA_OWID, "sha256_script": sha256(os.path.abspath(__file__)),
              "semilla": SEMILLA, "lectura": stats}
    for nombre, perfil in HINDCAST.items():
        res_b = b_por_analisis(valores, disponible, lista, perfil["ajuste"])
        for analisis in ("principal", "panel_1985"):
            R, X, bs = res_b[analisis]
            filas, ex = poblacion({c: v[0] for c, v in bs.items()}, R, X, perfil)
            etiqueta = "%s_%s" % (nombre, analisis)
            salida[etiqueta] = dict(correr(filas, ex, perfil, etiqueta), perfil=perfil)
    with open(args.salida + "_resultado.json", "w", encoding="utf-8") as fh:
        json.dump(salida, fh, indent=2, ensure_ascii=False)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("modo", choices=["estructura", "congelar", "probar", "hindcast"])
    ap.add_argument("--owid", required=True, help="reconstruction_real/data/energia/owid_energy.csv")
    ap.add_argument("--salida", required=True, help="prefijo de salida (el log va a <prefijo>_log.txt)")
    ap.add_argument("--b", help="CSV de b congelados (modo probar)")
    ap.add_argument("--sha-b", help="SHA-256 del CSV de b registrado en la adenda 2 (modo probar)")
    args = ap.parse_args(argv)
    global log
    log = _configurar_log(nombre="energia_h3e_prueba", log_dir=os.path.dirname(os.path.abspath(args.salida)),
                          log_file=os.path.basename(args.salida) + "_log.txt")
    log.info("modo=%s script_sha256=%s semilla=%d", args.modo, sha256(os.path.abspath(__file__)), SEMILLA)
    modos = {"estructura": modo_estructura, "congelar": modo_congelar, "probar": modo_probar,
             "hindcast": modo_hindcast}
    return modos[args.modo](args)


if __name__ == "__main__":
    sys.exit(main())
