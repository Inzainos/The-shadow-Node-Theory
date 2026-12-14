#!/usr/bin/env python3
"""Corpus v7 (EXPLORATORIO): armado desde fuentes versionadas y análisis (1)–(4).

Protocolo: `docs/PROTOCOLO_CORPUS_V7_2026-12-14.md` (commit 5bf6fc8, previo a
cualquier cálculo). Nada de lo que produce este script es confirmatorio.

Composición (§1): corpus v6 intacto (721) + A2, B-comercio, D2, E4 (prueba
2026-09-27, mismos b) + Energía (192, b congelados de la ADENDA 2) + EFIPEM
(31, receta «solo Tema») + Finanzas-mundo (143) + BIS retro (206). Ningún b se
recalcula para entrar al corpus; las series solo se usan para DW/AR(1)/NW y
para el LOO de forma, y solo si reproducen el b publicado (§4.1).

Análisis, v6 y v7 lado a lado:
  (1) bandas de b por dominio con DW, AR(1) (cotas de `corregir_corpus`) y
      Newey-West;
  (2) Spearman fricción–b por dominio (media de b; sensibilidades mediana,
      EFIPEM = 3 y sin COVID), p por permutación exacta de las asignaciones
      distintas de fricción;
  (3) LOO forma → dominio (rasgos de `tela_cimatica.rasgos`, centroide más
      cercano) contra la clase mayoritaria;
  (4) polo E3/E4: Spearman por caso (descriptivo), E3/E4 lado a lado y
      Spearman por dominio sin el polo.

Finanzas-mundo (§5): re-descarga del indicador FB.AST.NPER.ZS del Banco
Mundial (versionada en `data/corpus_v7/`); entra en (1) y (3) solo si
reproduce los 143 países, sus b a 3 decimales y las bandas 81 / 58 / 4.

Uso (desde la raíz del repo):
    python reconstruction_real/code/corpus_v7.py

Salidas:
    reconstruction_real/data/snt_corpus_v7.csv
    reconstruction_real/data/corpus_v7/{bandas,friccion_dominio,friccion_caso,
        loo_forma,loo_forma_por_dominio,finanzas_reproduccion}.csv
    reconstruction_real/data/corpus_v7/resultado.json
    reconstruction_real/data/corpus_v7/corpus_v7_log.txt
"""
import gzip
import itertools
import json
import logging
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "code"))
sys.path.insert(0, SCRIPT_DIR)

from snt import configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402
from snt_utils_v32 import corregir_corpus, fit_powerlaw  # noqa: E402

RR = os.path.join(RAIZ, "reconstruction_real", "data")
SALIDA = os.path.join(RR, "corpus_v7")
os.makedirs(SALIDA, exist_ok=True)
log = logging.getLogger("CORPUS-V7")

import comercio_maddison  # noqa: E402
import efipem_ajuste  # noqa: E402
import energia_h3e_prueba as energia  # noqa: E402
import prueba_friccion_dominios_nuevos as pfn  # noqa: E402
import tela_cimatica  # noqa: E402

# ------------------------------------------------------------------ insumos (§1)
INSUMOS = {
    "v6": "reconstruction_real/data/snt_corpus_REAL_v6.csv",
    "sep27": "reconstruction_real/data/friccion_dominios_nuevos_casos.csv",
    "mpox": "data/owid_mpox_casos_totales.csv.gz",
    "statcounter": "data/statcounter_2009_2024.csv.gz",
    "wup": "data/wup2018_aglomeraciones_1950_2018.csv.gz",
    "bcom": "reconstruction_real/data/dominio_B_hub_comercio.csv",
    "maddison": "data/maddison_mpd2020.csv",
    "tela_exogena": "reconstruction_real/data/tela_exogena_series.csv",
    "tela": "reconstruction_real/data/tela_de_incertidumbre.csv",
    "energia_b": "reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv",
    "energia_det": "reconstruction_real/data/energia/h3e/resultado_2026-12-14_detalle_principal.csv",
    "owid_energy": "reconstruction_real/data/energia/owid_energy.csv",
    "efipem_b": "reconstruction_real/data/efipem/efipem_snt_fit_solo_tema.csv",
    "efipem_zip": "reconstruction_real/data/efipem/efipem_estatal_anual_1989_2025.zip",
    "finanzas": "reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-valores.csv",
    "bis": "reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv",
    "wb_npl": "reconstruction_real/data/corpus_v7/wb_FB.AST.NPER.ZS_2010_2024_2026-12-14.json.gz",
    "wb_paises": "reconstruction_real/data/corpus_v7/wb_paises_2026-12-14.json.gz",
}
SHA = {
    "v6": "9f380d1cd1c70685136192fd13f632da6f2dae55949e14a1c7913a263c3d38f1",
    "sep27": "a6577637b9e9187ee286c64d0dcf1eace817f3065ad443170c53c2a91cdccedf",
    "mpox": "bc7d9ca5476448d62fd201e07a2af5e7519cda227730e38c0c0f2bd41b3c41c0",
    "statcounter": "851ed4eedcff152724af3e3c84325810f2211712361ac72b3282c6b9f223a118",
    "wup": "8eb47691607e7e9a3cafb0c3049d3dff51b4c6bd8c1927c8eb11398baf2d0665",
    "bcom": "465e8906b30e8be7e9475674ac9f8efba972bc35b530be95299c56ff9028f791",
    "maddison": "1c0b15ae4b78d54134d3c781e361784ee06c8519762ca6ceb45ef65fc31d54c0",
    "tela_exogena": "e22f9387af008fc5bf8fd21e31e18780b421229537363eae415aac6f15c9529a",
    "tela": "efcd97568a5f79663083e148033d47e1aa5b1e32425224df46f08fabd062e2b3",
    "energia_b": "5e9667e98dc2672919184e1cdb8f1b22c3f2d367713983c56a55e4547aedcab6",
    "energia_det": "cf55a8841bd870e95178b53fb36bd65cda86fcf771099abd347e6ad00f081338",
    "owid_energy": "9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de",
    "efipem_b": "0299152599adddcdff83705abfbf55b86dc90b1e18f7113f692c521878ecc7fc",
    "efipem_zip": "c1d00984c1eb244805f2f3af20be291c90a4076ca3bd5f4302b96ab4e61a4cac",
    "finanzas": "7b8d843d0ba96b215b1f0e626cb81f66f9b516428bbb8fdf4eb26879f897e18b",
    "bis": "76fe604d4e1395435a7ab6c4d90098e72fac97855b81b22ba251261165397cd8",
    "wb_npl": "13451cb8bc22d843060c98f681d3756ef8172969649dd857edf2272b9eac7c23",
    "wb_paises": "44ac615da80ab54c5b0bbbba5bf9a5320cfc472bcf318fcfcb4c0510cac1cba7",
}

# ------------------------------------------------------------------ fricción (§2)
FRICCION = {"A": 2, "A2": 2, "B": 3, "B-comercio": 3, "C": 3, "D": 1, "D2": 1,
            "E1": 0, "E2": 3, "E3": 0, "E4": 0,
            "Energia": 3, "Finanzas-mundo": 3, "BIS": 3, "EFIPEM": 2}
FRICCION_SENS = dict(FRICCION, EFIPEM=3)
DOMINIOS_V6 = ["A", "B", "C", "D", "E1", "E2", "E3", "F1", "F2", "F3"]
NUEVOS_SEP = ["A2", "B-comercio", "D2", "E4"]
NUEVOS_DIC = ["Energia", "EFIPEM", "Finanzas-mundo", "BIS"]
COVID = ["E1", "E3"]
POLO = ["E3", "E4"]
TOTAL_PREVISTO = 3176


def ruta(clave):
    return os.path.join(RAIZ, INSUMOS[clave])


def verificar_insumos():
    for clave, rel in INSUMOS.items():
        dig = sha256(ruta(clave))
        if dig != SHA[clave]:
            raise SystemExit(f"SHA-256 de {rel} = {dig}, esperado {SHA[clave]}: abortando.")
        log.info("insumo %-13s %s sha256=%s", clave, rel, dig)


def tolerancia(decimales):
    """Media unidad del último decimal publicado; 1e-9 con precisión completa."""
    return 1e-9 if decimales >= 10 else 0.5 * 10.0 ** (-decimales) + 1e-12


def decimales_max(textos):
    return max(len(s.split(".")[1]) if "." in s else 0 for s in textos)


# ------------------------------------------------------------------ componentes
def fila(id_, dominio, componente, caso, b, n, clave, decimales):
    return {"id": id_, "dominio": dominio, "componente": componente, "caso": caso,
            "b": float(b), "n": n, "friccion": FRICCION.get(dominio, np.nan),
            "friccion_sens": FRICCION_SENS.get(dominio, np.nan),
            "fuente": INSUMOS[clave], "fuente_sha256": SHA[clave],
            "b_tolerancia": tolerancia(decimales)}


def cargar_componentes():
    filas = []
    v6 = pd.read_csv(ruta("v6"), dtype={"b": str})
    d = decimales_max(v6.b)
    log.info("v6: %d casos; b con hasta %d decimales", len(v6), d)
    for r in v6.itertuples():
        filas.append(fila(r.id, r.dominio, "v6", r.descripcion, r.b, r.n, "v6", d))

    sep = pd.read_csv(ruta("sep27"), dtype={"b": str})
    sep = sep[sep.dominio.isin(NUEVOS_SEP)]
    d = decimales_max(sep.b)
    log.info("prueba 2026-09-27: %s; b con %d decimales",
             sep.dominio.value_counts().to_dict(), d)
    for dom, g in sep.groupby("dominio", sort=False):
        for k, r in enumerate(g.itertuples(), 1):
            filas.append(fila(f"{dom}_{k:04d}", dom, "prueba_2026-09-27", r.caso, r.b,
                              int(r.n), "sep27", d))

    eb = pd.read_csv(ruta("energia_b"), dtype={"b": str})
    eb = eb[eb.analisis == "principal"]
    det = pd.read_csv(ruta("energia_det"))
    excl = set(det.loc[det.obs.astype(str).str.startswith("EXCLUIDA"), "cp_iso3"])
    log.info("Energía: %d b congelados del panel principal; excluido como en H3-E: %s",
             len(eb), sorted(excl))
    eb = eb[~eb.iso_code.isin(excl)]
    for r in eb.itertuples():
        filas.append(fila(f"Energia_{r.iso_code}", "Energia", "energia_h3e", r.country, r.b,
                          int(r.n), "energia_b", 17))

    ef = pd.read_csv(ruta("efipem_b"), dtype={"b": str})
    ef = ef[ef.TEMA == "Ingresos"]
    for r in ef.itertuples():
        filas.append(fila(f"EFIPEM_{int(r.CVE_ENT):02d}", "EFIPEM", "efipem_solo_tema",
                          f"entidad {int(r.CVE_ENT):02d}", r.b, int(r.n), "efipem_b", 17))

    fm = pd.read_csv(ruta("finanzas"), dtype={"b_R_analogo": str})
    d = decimales_max(fm.b_R_analogo)
    for r in fm.itertuples():
        filas.append(fila(f"Finanzas-mundo_{r.pais_iso3}", "Finanzas-mundo", "finanzas_mundo",
                          r.pais_nombre, r.b_R_analogo, int(r.b_R_n), "finanzas", d))

    bis = pd.read_csv(ruta("bis"), dtype={"b": str})
    d = decimales_max(bis.b)
    log.info("BIS retro: %d contrapartes; b con %d decimales", len(bis), d)
    for r in bis.itertuples():
        filas.append(fila(f"BIS_{r.cp_iso3}", "BIS", "bis_retro", r.cp_iso3, r.b, int(r.n),
                          "bis", d))

    C = pd.DataFrame(filas)
    log.info("corpus v7: %d casos en %d dominios (previsto %d en 18)", len(C),
             C.dominio.nunique(), TOTAL_PREVISTO)
    if len(C) != TOTAL_PREVISTO or C.id.duplicated().any():
        log.warning("DIFERENCIA con la composición prevista: %d casos, %d ids duplicados",
                    len(C), int(C.id.duplicated().sum()))
    return C


# ------------------------------------------------------------------ series (§4.1)
def series_v6():
    T = pd.read_csv(ruta("tela_exogena"))
    T = T[T.dominio.isin(["B", "E3"])]
    return {cid: (g.t.to_numpy(float), g.R.to_numpy(float))
            for cid, g in T.sort_values(["id", "t"]).groupby("id")}


def _positivas(y):
    y = np.asarray(y, float)
    y = y[(y > 0) & np.isfinite(y)]
    return np.arange(1, len(y) + 1, dtype=float), y


def series_sep(C):
    """A2, D2 y E4 con la receta de prueba_friccion_dominios_nuevos.py; B-comercio de Maddison."""
    por_caso = {}
    M = pd.read_csv(ruta("mpox"), parse_dates=["date"])
    M = M[~M.iso_code.astype(str).str.startswith("OWID_")]
    for pais, g in M.groupby("location"):
        ac = g.sort_values("date").total_cases.ffill().fillna(0).values
        idx = np.where(ac >= pfn.UMBRAL_E)[0]
        if len(idx) == 0 or idx[0] + pfn.VENTANA_E > len(ac):
            continue
        por_caso[("E4", f"{pais} mpox 2022")] = _positivas(ac[idx[0]:idx[0] + pfn.VENTANA_E])
    S = pd.read_csv(ruta("statcounter"))
    for cat, g in S.groupby("categoria"):
        W = g.pivot_table(index="Date", columns="entidad", values="cuota",
                          aggfunc="first").sort_index()
        W = W[W.sum(axis=1) > 0]
        W = W.drop(columns=[c for c in W.columns if c.strip().lower() in ("other", "unknown")])
        ini = W.iloc[:12].mean()
        hub = ini.idxmax()
        for e in [e for e, v in ini.items() if e != hub and v >= 1.0]:
            ok = (W[hub] > 0) & (W[e] > 0)
            if ok.sum() >= 24:
                por_caso[("D2", f"{cat}: {hub}/{e}")] = _positivas((W[hub] / W[e])[ok].values)
    L = pd.read_csv(ruta("wup"))
    for pais, g in L.groupby("pais"):
        W = g.pivot_table(index="anio", columns="ciudad", values="pob_miles",
                          aggfunc="first").sort_index()
        if W.shape[1] < 2:
            continue
        hub = W.loc[1950].idxmax()
        for c in W.columns:
            if c != hub:
                por_caso[("A2", f"{pais}: {hub}/{c}")] = _positivas((W[hub] / W[c]).values)
    _, pib = comercio_maddison.cargar_pib(log)
    X = pd.read_csv(ruta("bcom"))
    X = X[X.estado == "ok"]
    for r in X.itertuples():
        if r.hub not in pib.columns or r.nodo not in pib.columns:
            continue
        m = pib.loc[(pib.index >= r.year_min) & (pib.index <= r.year_max), [r.hub, r.nodo]].dropna()
        por_caso[("B-comercio", f"{r.hub}/{r.nodo}")] = (
            np.arange(1, len(m) + 1, dtype=float), (m[r.hub] / m[r.nodo]).to_numpy(float))
    out = {}
    for r in C[C.componente == "prueba_2026-09-27"].itertuples():
        s = por_caso.get((r.dominio, r.caso))
        if s is not None:
            out[r.id] = s
    return out


def series_energia():
    meta, disponible, valores, _ = energia.leer_owid(ruta("owid_energy"),
                                                     max_anio_valores=energia.ANIO_AJUSTE)
    lista = energia.paises(meta["entidades"])
    cfg = energia.ANALISIS["principal"]
    R, _ = energia.construir_R(valores, energia.miembros("principal", disponible, lista), cfg["ini"])
    out = {}
    for c, s in R.items():
        pts = [(a - cfg["origen"], r) for a, r in sorted(s.items())
               if cfg["ini"] <= a <= energia.ANIO_AJUSTE and r > 0]
        out[f"Energia_{c}"] = (np.array([p[0] for p in pts], float),
                               np.array([p[1] for p in pts], float))
    return out


def series_efipem():
    df = efipem_ajuste.leer_zip(ruta("efipem_zip"))
    _, series = efipem_ajuste.ajustar(df, "solo_tema")
    return {f"EFIPEM_{int(ent):02d}": (np.asarray(t, float), np.asarray(y, float))
            for ent, tema, t, y in series if tema == "Ingresos"}


def finanzas_reproduccion(C):
    """Regla de §5: misma receta sobre la re-descarga del Banco Mundial."""
    with gzip.open(ruta("wb_paises"), "rt", encoding="utf-8") as fh:
        paises_wb = json.load(fh)[1]
    agregados = {p["id"] for p in paises_wb if p["region"]["value"].strip() == "Aggregates"}
    with gzip.open(ruta("wb_npl"), "rt", encoding="utf-8") as fh:
        cab, datos = json.load(fh)
    log.info("Banco Mundial FB.AST.NPER.ZS: %d observaciones, lastupdated %s; %d agregados excluidos",
             len(datos), cab.get("lastupdated"), len(agregados))
    por_pais = {}
    for d in datos:
        iso = d["countryiso3code"]
        if not iso or iso in agregados or d["value"] is None or int(d["date"]) < 2010:
            continue
        por_pais.setdefault(iso, []).append((int(d["date"]), float(d["value"])))
    series, filas = {}, []
    for iso, s in sorted(por_pais.items()):
        s.sort()
        if len(s) < 8:
            continue
        anios = np.array([a for a, _ in s], float)
        rnpl = np.array([v / (100.0 - v) for _, v in s])
        x = anios - 2009.0
        m = (rnpl > 0) & (x > 0)
        if m.sum() < 5:
            continue
        b = stats.linregress(np.log(x[m]), np.log(rnpl[m])).slope
        series[f"Finanzas-mundo_{iso}"] = (x[m], rnpl[m])
        filas.append({"pais_iso3": iso, "b_reproducido": b, "n_reproducido": int(m.sum())})
    rep = pd.DataFrame(filas)
    pub = C[C.dominio == "Finanzas-mundo"][["id", "b", "n"]].copy()
    pub["pais_iso3"] = pub.id.str.replace("Finanzas-mundo_", "", regex=False)
    T = pub.merge(rep, on="pais_iso3", how="outer", indicator=True)
    T["b_3dec_igual"] = np.isclose(T.b_reproducido.round(3), T.b, rtol=0, atol=1e-9)
    T["n_igual"] = T.n == T.n_reproducido

    def bandas(b):
        b = b.dropna()
        return [int((b < 0).sum()), int(((b >= 0) & (b < 1)).sum()), int((b >= 1).sum())]

    bandas_rep = bandas(T.loc[T._merge != "left_only", "b_reproducido"])
    solo_pub = sorted(T.loc[T._merge == "left_only", "pais_iso3"])
    solo_rep = sorted(T.loc[T._merge == "right_only", "pais_iso3"])
    ambos = T[T._merge == "both"]
    difieren = sorted(ambos.loc[~ambos.b_3dec_igual, "pais_iso3"])
    reproduce = (not solo_pub and not solo_rep and not difieren and bandas_rep == [81, 58, 4])
    log.info("Finanzas-mundo: publicados 143; re-descarga %d países; solo publicados %d %s; "
             "solo re-descarga %d %s; b a 3 decimales distinto en %d de %d %s; bandas %s "
             "(publicadas 81/58/4) -> %s", len(rep), len(solo_pub), solo_pub, len(solo_rep),
             solo_rep, len(difieren), len(ambos), difieren, bandas_rep,
             "REPRODUCE: opción (a)" if reproduce else "NO REPRODUCE: opción (b)")
    T.drop(columns="_merge").to_csv(os.path.join(SALIDA, "finanzas_reproduccion.csv"), index=False)
    resumen = {"paises_redescarga": len(rep), "solo_publicados": solo_pub,
               "solo_redescarga": solo_rep, "b_distinto": difieren,
               "n_comparables": int(len(ambos)), "bandas_redescarga": bandas_rep,
               "n_distinto": int((~ambos.n_igual).sum()), "reproduce": reproduce,
               "lastupdated_wb": cab.get("lastupdated")}
    return (series if reproduce else {}), resumen


# ------------------------------------------------------------------ (1) autocorrelación
def diagnosticos(C, series):
    """Ajuste con serie: reproduce b → fit_powerlaw + corregir_corpus."""
    filas, no_reproduce = [], []
    for r in C.itertuples():
        s = series.get(r.id)
        if s is None:
            continue
        t, y = s
        m = (t > 0) & (y > 0) & np.isfinite(t) & np.isfinite(y)
        t, y = t[m], y[m]
        if len(t) < 3:
            no_reproduce.append((r.id, "n < 3"))
            continue
        b = stats.linregress(np.log(t), np.log(y)).slope
        if abs(b - r.b) > r.b_tolerancia:
            no_reproduce.append((r.id, f"b serie {b:.6g} vs publicado {r.b:.6g}"))
            continue
        f = fit_powerlaw(t, y)
        filas.append({"id": r.id, "b": b, "n": f["n"], "se_b": f["se_b"], "dw": f["dw"],
                      "p_exacto": f["p_exacto"], "p_newey_west": f["p_ar1"]})
    out, _ = corregir_corpus(filas)
    D = pd.DataFrame(out)[["id", "dw", "rho_ar1", "n_eff", "p_exacto", "p_newey_west",
                           "estimable", "sig_ar1", "sig_ar1_solo_gl"]]
    D["serie_reproduce_b"] = True
    D["sig_nominal"] = D.p_exacto < 0.05
    D["sig_newey_west"] = D.p_newey_west < 0.05
    por_dom = pd.Series([i for i, _ in no_reproduce], dtype=str).str.rsplit("_", n=1).str[0]
    log.info("series que NO reproducen b: %d (%s)", len(no_reproduce),
             por_dom.value_counts().to_dict() if len(no_reproduce) else {})
    for i, motivo in no_reproduce[:40]:
        log.info("   %s: %s", i, motivo)
    return D, no_reproduce


def bandas(C, version):
    filas = []
    for dom, g in C.groupby("dominio", sort=False):
        b = g.b
        con = g[g.serie_reproduce_b == True]  # noqa: E712
        est = con[con.estimable == True]  # noqa: E712
        filas.append({
            "version": version, "dominio": dom, "friccion": g.friccion.iloc[0], "n": len(g),
            "b<0": int((b < 0).sum()), "0<=b<1": int(((b >= 0) & (b < 1)).sum()),
            "b>=1": int((b >= 1).sum()), "b_media": b.mean(), "b_mediana": b.median(),
            "con_serie": len(con), "dw_mediana": con.dw.median() if len(con) else np.nan,
            "rho_mediana": con.rho_ar1.median() if len(con) else np.nan,
            "sig_nominal": int(con.sig_nominal.sum()) if len(con) else np.nan,
            "estimables_ar1": len(est),
            "sig_ar1_cota_inf": int(est.sig_ar1.sum()) if len(con) else np.nan,
            "sig_ar1_cota_sup": int(est.sig_ar1_solo_gl.sum()) if len(con) else np.nan,
            "sig_newey_west": int(con.sig_newey_west.sum()) if len(con) else np.nan,
        })
    return pd.DataFrame(filas)


# ------------------------------------------------------------------ (2) permutación exacta
def asignaciones_distintas(etiquetas):
    """Todas las asignaciones distintas del multiconjunto `etiquetas` a sus posiciones.

    Devuelve (M, valores): M[i, j] es el código (índice en `valores`) asignado a
    la posición j en la asignación i. Cada asignación distinta aparece una vez.
    """
    k = len(etiquetas)
    valores, cuentas = np.unique(etiquetas, return_counts=True)
    ultimo = len(valores) - 1
    estados = [(np.full(k, -1, np.int8), tuple(range(k)))]
    for j in range(max(ultimo - 1, 0)):
        nuevos = []
        for arr, libres in estados:
            for pos in itertools.combinations(libres, cuentas[j]):
                a = arr.copy()
                a[list(pos)] = j
                nuevos.append((a, tuple(q for q in libres if q not in pos)))
        estados = nuevos
    if ultimo >= 1:
        j = ultimo - 1
        bloques = []
        for arr, libres in estados:
            comb = np.array(list(itertools.combinations(libres, cuentas[j])))
            B = np.repeat(arr[None, :], len(comb), axis=0)
            B[np.arange(len(comb))[:, None], comb] = j
            bloques.append(B)
        M = np.concatenate(bloques)
    else:
        M = estados[0][0][None, :]
    M[M == -1] = ultimo
    return M, valores


def spearman_exacto(friccion, b):
    friccion, b = np.asarray(friccion, float), np.asarray(b, float)
    rho_obs = stats.spearmanr(friccion, b).statistic
    M, valores = asignaciones_distintas(friccion)
    rango_f = stats.rankdata(friccion)
    rango_de_valor = np.array([rango_f[friccion == v][0] for v in valores])
    rf = rango_de_valor[M]
    rb = stats.rankdata(b)
    rf_c = rf - rf.mean(axis=1, keepdims=True)
    rb_c = rb - rb.mean()
    rho = (rf_c @ rb_c) / (np.sqrt((rf_c ** 2).sum(axis=1)) * np.sqrt((rb_c ** 2).sum()))
    obs = np.isclose(rf, rango_f[None, :]).all(axis=1)
    if not np.isclose(rho[obs][0], rho_obs):
        raise SystemExit("la enumeración no reproduce el rho observado")
    p1 = float(np.mean(rho <= rho_obs + 1e-12))
    p2 = float(np.mean(np.abs(rho) >= abs(rho_obs) - 1e-12))
    return float(rho_obs), p1, p2, len(M)


def etiqueta(rho, p1, p2):
    if rho < 0 and p1 < 0.05:
        return "en la dirección de SNT (exploratorio)"
    if rho > 0 and p2 < 0.05:
        return "contraria (exploratorio)"
    return "sin asociación detectable"


def friccion_dominio(C, version, variantes):
    filas = []
    for nombre, (estad, col_f, excluir) in variantes.items():
        g = C[C[col_f].notna() & ~C.dominio.isin(excluir)]
        agg = g.groupby("dominio").agg(f=(col_f, "first"), b=("b", estad))
        rho, p1, p2, n_asig = spearman_exacto(agg.f.values, agg.b.values)
        filas.append({"version": version, "variante": nombre, "estadistico": estad,
                      "dominios": len(agg), "lista": " ".join(agg.index), "rho": rho,
                      "p_una_cola": p1, "p_dos_colas": p2, "asignaciones": n_asig,
                      "lectura": etiqueta(rho, p1, p2)})
        log.info("(2) %s %-22s %2d dominios rho=%+.3f p1=%.4f p2=%.4f (%d asignaciones) %s",
                 version, nombre, len(agg), rho, p1, p2, n_asig, etiqueta(rho, p1, p2))
    return filas


# ------------------------------------------------------------------ (3) LOO de forma
def rasgos_tela(ids_v6):
    df = tela_cimatica.cargar_tela()
    df = df[df.id.isin(ids_v6)]
    trajs = tela_cimatica.trayectorias(df)
    return {cid: (dom, tela_cimatica.rasgos(v["lm"])) for (dom, cid), v in trajs.items()}


def rasgos_series(C, series):
    """Misma construcción que la tela: m = R, τ = (t - t_min)/(t_max - t_min); sin redondear m."""
    filas = []
    dom = C.set_index("id").dominio
    for cid, (t, y) in series.items():
        m = (t > 0) & (y > 0)
        t, y = t[m], y[m]
        if len(t) < 2 or t.max() <= t.min():
            continue
        tau = np.round((t - t.min()) / (t.max() - t.min()), 4)
        filas.append(pd.DataFrame({"id": cid, "dominio": dom[cid], "fuente": "serie_cruda",
                                   "tau": tau, "m": y}))
    trajs = tela_cimatica.trayectorias(pd.concat(filas, ignore_index=True))
    return {cid: (d, tela_cimatica.rasgos(v["lm"])) for (d, cid), v in trajs.items()}


def loo(rasgos, version):
    ids = sorted(rasgos)
    dom = np.array([rasgos[i][0] for i in ids])
    X = np.array([rasgos[i][1] for i in ids], float)
    mu, sd = X.mean(axis=0), X.std(axis=0)
    sd[sd == 0] = 1.0
    Z = (X - mu) / sd
    grupos = sorted(set(dom))
    idx = np.array([grupos.index(d) for d in dom])
    n_g = np.bincount(idx, minlength=len(grupos)).astype(float)
    S = np.stack([Z[idx == k].sum(axis=0) for k in range(len(grupos))])
    cent = S / n_g[:, None]
    D = np.linalg.norm(Z[:, None, :] - cent[None, :, :], axis=2)
    propio = n_g[idx] > 1
    c_propio = np.where(propio[:, None], (S[idx] - Z) / np.maximum(n_g[idx] - 1, 1)[:, None], np.nan)
    D[np.arange(len(ids)), idx] = np.where(propio, np.linalg.norm(Z - c_propio, axis=1), np.inf)
    pred = D.argmin(axis=1)
    ev = propio
    acierto = pred[ev] == idx[ev]
    cuentas = pd.Series(dom[ev]).value_counts()
    recall = {g: float(np.mean(pred[ev & (idx == k)] == k)) for k, g in enumerate(grupos)
              if (ev & (idx == k)).any()}
    res = {"version": version, "casos": len(ids), "evaluables": int(ev.sum()),
           "dominios_evaluables": len(recall), "exactitud": float(acierto.mean()),
           "clase_mayoritaria": cuentas.index[0],
           "exactitud_mayoritaria": float(cuentas.iloc[0] / ev.sum()),
           "exactitud_balanceada": float(np.mean(list(recall.values())))}
    log.info("(3) %s: %d casos, %d evaluables, exactitud %.3f; mayoritaria (%s) %.3f; "
             "balanceada %.3f", version, res["casos"], res["evaluables"], res["exactitud"],
             res["clase_mayoritaria"], res["exactitud_mayoritaria"], res["exactitud_balanceada"])
    por_dom = [{"version": version, "dominio": g, "n": int(cuentas.get(g, 0)), "recall": r}
               for g, r in recall.items()]
    return res, por_dom


# ------------------------------------------------------------------ (4) por caso
def spearman_caso(C, version, nombre, excluir):
    g = C[C.friccion.notna() & ~C.dominio.isin(excluir)]
    rho = stats.spearmanr(g.friccion, g.b).statistic
    log.info("(4a) %s %-28s n=%4d rho=%+.3f (descriptivo)", version, nombre, len(g), rho)
    return {"version": version, "variante": nombre, "n": len(g), "rho": float(rho)}


# ------------------------------------------------------------------ main
def main():
    global log
    log = configurar_log("CORPUS-V7", log_dir=SALIDA, log_file="corpus_v7_log.txt")
    log.info("=" * 78)
    log.info("CORPUS v7 (EXPLORATORIO) — protocolo docs/PROTOCOLO_CORPUS_V7_2026-12-14.md")
    verificar_insumos()
    C = cargar_componentes()

    series = {}
    series.update(series_v6())
    series.update(series_sep(C))
    series.update(series_energia())
    series.update(series_efipem())
    s_fin, res_fin = finanzas_reproduccion(C)
    series.update(s_fin)
    log.info("series disponibles para casos del corpus: %d",
             sum(1 for i in C.id if i in series))

    D, no_rep = diagnosticos(C, series)
    C = C.merge(D, on="id", how="left")
    C["serie_reproduce_b"] = C.serie_reproduce_b.fillna(False).astype(bool)
    C.drop(columns="b_tolerancia").to_csv(os.path.join(RR, "snt_corpus_v7.csv"), index=False)
    log.info("snt_corpus_v7.csv: %d filas sha256=%s", len(C),
             sha256(os.path.join(RR, "snt_corpus_v7.csv")))

    V = {"v6": C[C.componente == "v6"], "v7": C}

    # (1)
    tb = pd.concat([bandas(V["v6"], "v6"), bandas(V["v7"], "v7")], ignore_index=True)
    tb.to_csv(os.path.join(SALIDA, "bandas.csv"), index=False)
    for r in tb[tb.version == "v7"].itertuples():
        log.info("(1) %-15s n=%4d bandas %4d/%4d/%3d media %+.3f mediana %+.3f | serie %4d "
                 "DW %.2f rho %.2f nominal %s AR1 [%s, %s] de %d NW %s", r.dominio, r.n,
                 r._5, r._6, r._7, r.b_media, r.b_mediana, r.con_serie, r.dw_mediana,
                 r.rho_mediana, r.sig_nominal, r.sig_ar1_cota_inf, r.sig_ar1_cota_sup,
                 r.estimables_ar1, r.sig_newey_west)

    # (2) y (4c)
    var6 = {"principal (media)": ("mean", "friccion", []),
            "(a) mediana": ("median", "friccion", []),
            "(c) sin COVID E1 E3": ("mean", "friccion", COVID),
            "(4c) sin polo E3": ("mean", "friccion", ["E3"])}
    var7 = {"principal (media)": ("mean", "friccion", []),
            "(a) mediana": ("median", "friccion", []),
            "(b) EFIPEM = 3": ("mean", "friccion_sens", []),
            "(c) sin COVID E1 E3": ("mean", "friccion", COVID),
            "(4c) sin polo E3 E4": ("mean", "friccion", POLO)}
    tf = pd.DataFrame(friccion_dominio(V["v6"], "v6", var6) + friccion_dominio(V["v7"], "v7", var7))
    tf.to_csv(os.path.join(SALIDA, "friccion_dominio.csv"), index=False)

    # (3)
    ids_v6 = set(V["v6"].id)
    r6 = rasgos_tela(ids_v6)
    log.info("(3) v6: %d de %d casos con trayectoria en la tela", len(r6), len(ids_v6))
    nuevos = {i: s for i, s in series.items()
              if i in set(C.loc[(C.componente != "v6") & C.serie_reproduce_b, "id"])}
    r7 = dict(r6)
    r7.update(rasgos_series(C, nuevos))
    l6, d6 = loo(r6, "v6")
    l7, d7 = loo(r7, "v7")
    pd.DataFrame([l6, l7]).to_csv(os.path.join(SALIDA, "loo_forma.csv"), index=False)
    pd.DataFrame(d6 + d7).to_csv(os.path.join(SALIDA, "loo_forma_por_dominio.csv"), index=False)

    # (4a)
    tc = [spearman_caso(V["v6"], "v6", "todos con fricción", []),
          spearman_caso(V["v6"], "v6", "control README: sin D", ["D"]),
          spearman_caso(V["v6"], "v6", "control README: sin D ni E3", ["D", "E3"]),
          spearman_caso(V["v6"], "v6", "sin polo E3", ["E3"]),
          spearman_caso(V["v7"], "v7", "todos con fricción", []),
          spearman_caso(V["v7"], "v7", "sin polo E3 E4", POLO)]
    pd.DataFrame(tc).to_csv(os.path.join(SALIDA, "friccion_caso.csv"), index=False)

    resultado = {
        "protocolo": "docs/PROTOCOLO_CORPUS_V7_2026-12-14.md",
        "estado": "EXPLORATORIO",
        "casos": {"v6": len(V["v6"]), "v7": len(C)},
        "dominios": {"v6": int(V["v6"].dominio.nunique()), "v7": int(C.dominio.nunique())},
        "series_no_reproducen_b": len(no_rep),
        "finanzas_mundo": res_fin,
        "loo": {"v6": l6, "v7": l7},
    }
    with open(os.path.join(SALIDA, "resultado.json"), "w", encoding="utf-8") as fh:
        json.dump(resultado, fh, ensure_ascii=False, indent=2, default=str)
    log.info("salidas en %s", os.path.relpath(SALIDA, RAIZ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
