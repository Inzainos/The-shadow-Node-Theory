#!/usr/bin/env python3
"""Prueba de conmensurabilidad del polo E3/E4 (EXPLORATORIA).

Protocolo: `docs/PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md` (commit
cbe8c0a, anterior a cualquier cálculo).

Pregunta: ¿el «polo sin fricción» (E3 COVID, E4 mpox; R = casos ACUMULADOS en
los 60 días de arranque, b ≥ 0 por construcción) sobrevive cuando las
epidemias y los dominios institucionales se miden de forma conmensurable?

Entran en la regla (ventanas móviles sobre la serie completa):
  C3  nivel de incidencia del nodo (E3, E4): casos nuevos, media de 7 días;
  C2  nivel del nodo (Energía TWh, EFIPEM deflactado con el INPC, Finanzas-mundo
      NPL %, B PIB per cápita, A2 población).
Descriptivos con sesgo declarado: C1 (acumulado hub/nodo, hub fijo), la R
original y la ventana de arranque de 60 días (umbral 100 y 1000), C2 en el
período completo, EFIPEM nominal y la R original de Energía, Finanzas-mundo y B
en ventanas.

Regla (§4): firma = mediana de b ≥ 0.25 y % b < 0 ≤ 10 %. Condición 1: E3 y E4
cumplen la firma con C3, cada una. Condición 2: ningún dominio institucional la
cumple con C2. Real = las dos; artefacto = ninguna; mixto = una.

Uso (desde la raíz del repo):
    python reconstruction_real/code/conmensurabilidad_polo.py

Salidas en reconstruction_real/data/conmensurabilidad_polo/:
    ajustes.csv.gz, resumen.csv, por_ventana.csv, arranque_vs_resto.csv, nodos_por_umbral.csv,
    resultado.json, conmensurabilidad_polo_log.txt
"""
import gzip
import io
import json
import logging
import os
import sys
import zipfile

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

import comercio_maddison  # noqa: E402
import efipem_ajuste  # noqa: E402
import energia_h3e_prueba as energia  # noqa: E402

SALIDA = os.path.join(RAIZ, "reconstruction_real", "data", "conmensurabilidad_polo")
log = logging.getLogger("CONMENSURABILIDAD-POLO")

INSUMOS = {
    "covid": ("data/owid_covid_casos_totales.csv.gz",
              "21869b75d0e466f3e4a7d1bfc370fa1705e64e51bfb8739d561efaaa62e1473d"),
    "mpox": ("data/owid_mpox_casos_totales.csv.gz",
             "bc7d9ca5476448d62fd201e07a2af5e7519cda227730e38c0c0f2bd41b3c41c0"),
    "e3": ("reconstruction_real/data/dominio_E3_series_crudas.csv",
           "d3d1100c55d57b44810871c4461efeae70a338bf8e6c8401233db70b7c806177"),
    "sep27": ("reconstruction_real/data/friccion_dominios_nuevos_casos.csv",
              "a6577637b9e9187ee286c64d0dcf1eace817f3065ad443170c53c2a91cdccedf"),
    "owid_energy": ("reconstruction_real/data/energia/owid_energy.csv",
                    "9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de"),
    "energia_b": ("reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv",
                  "5e9667e98dc2672919184e1cdb8f1b22c3f2d367713983c56a55e4547aedcab6"),
    "energia_det": ("reconstruction_real/data/energia/h3e/resultado_2026-12-14_detalle_principal.csv",
                    "cf55a8841bd870e95178b53fb36bd65cda86fcf771099abd347e6ad00f081338"),
    "efipem_zip": ("reconstruction_real/data/efipem/efipem_estatal_anual_1989_2025.zip",
                   "c1d00984c1eb244805f2f3af20be291c90a4076ca3bd5f4302b96ab4e61a4cac"),
    "finanzas": ("reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-valores.csv",
                 "7b8d843d0ba96b215b1f0e626cb81f66f9b516428bbb8fdf4eb26879f897e18b"),
    "wb_npl": ("reconstruction_real/data/corpus_v7/wb_FB.AST.NPER.ZS_2010_2024_2026-12-14.json.gz",
               "13451cb8bc22d843060c98f681d3756ef8172969649dd857edf2272b9eac7c23"),
    "wb_paises": ("reconstruction_real/data/corpus_v7/wb_paises_2026-12-14.json.gz",
                  "44ac615da80ab54c5b0bbbba5bf9a5320cfc472bcf318fcfcb4c0510cac1cba7"),
    "maddison": ("data/maddison_mpd2020.csv",
                 "1c0b15ae4b78d54134d3c781e361784ee06c8519762ca6ceb45ef65fc31d54c0"),
    "b_pares": ("reconstruction_real/data/dominio_B_corregido_ar1_v32.csv",
                "28f76810af93962790449a180402009251bcbc285b3d386f2d83d2f4c63c642d"),
    "wup": ("data/wup2018_aglomeraciones_1950_2018.csv.gz",
            "8eb47691607e7e9a3cafb0c3049d3dff51b4c6bd8c1927c8eb11398baf2d0665"),
    "inpc": ("reconstruction_real/data/conmensurabilidad_polo/inegi_inpc_indicador_mensual_csv_2026-12-14.zip",
             "dc1aeb86aed8bfcbbc4661a3da385b67fb074f8d5c62bd53df22752d54ae24af"),
}

# --------------------------------------------------------------- parámetros (§2)
VENTANA_DIAS, PASO_DIAS, MIN_DIAS = 60, 30, 30
UMBRAL_PRINCIPAL, UMBRAL_SENS = 100, 1000
HUBS = {("E3", 100): ("China", "2020-01-19"), ("E3", 1000): ("China", "2020-01-26"),
        ("E4", 100): ("Canada", "2022-05-23"), ("E4", 1000): ("United States", "2022-06-27")}
AGREGADOS = {"E3": {"European Union (27)", "High-income countries", "Low-income countries",
                    "Lower-middle-income countries", "Upper-middle-income countries"},
             "E4": {"World"}}
NO_PAIS = {"World"}
INSTITUCIONALES = ["Energia", "EFIPEM", "Finanzas-mundo", "B", "A2"]
VENTANAS_ANIO = {  # dominio: (ventana, paso, primer inicio, último año, mínimo de años)
    "Energia": (10, 5, 2000, 2024, 7),
    "EFIPEM": (10, 5, 2003, 2023, 7),
    "Finanzas-mundo": (8, 3, 2010, 2024, 6),
    "A2": (20, 10, 1950, 2018, 14),
}
B_VENTANA, B_PASO, B_MIN = 20, 10, 14
FIRMA_MEDIANA, FIRMA_PCT_NEG = 0.25, 10.0


def ruta(clave):
    return os.path.join(RAIZ, INSUMOS[clave][0])


def verificar_insumos():
    for clave, (rel, esperado) in INSUMOS.items():
        dig = sha256(ruta(clave))
        if dig != esperado:
            raise SystemExit(f"SHA-256 de {rel} = {dig}, esperado {esperado}: abortando.")
        log.info("insumo %-12s %s sha256=%s", clave, rel, dig)


# --------------------------------------------------------------- ajuste
FILAS = []


def ajustar(dominio, construccion, esquema, nodo, ventana, t, y, minimo):
    """MCO log-log sobre los puntos positivos; registra el ajuste si es válido."""
    t = np.asarray(t, float)
    y = np.asarray(y, float)
    m = (t > 0) & (y > 0) & np.isfinite(y)
    if m.sum() < minimo:
        return
    t, y = t[m], y[m]
    if np.ptp(np.log(y)) == 0:
        b = 0.0
    else:
        b = float(stats.linregress(np.log(t), np.log(y)).slope)
    f = fit_powerlaw(t, y)
    FILAS.append({"dominio": dominio, "construccion": construccion, "esquema": esquema,
                  "nodo": nodo, "ventana": ventana, "n": int(m.sum()), "b": b,
                  "se_b": f["se_b"], "dw": f["dw"], "p_exacto": f["p_exacto"],
                  "p_newey_west": f["p_ar1"]})


def ventanas_anuales(dominio, construccion, nodo, serie):
    """serie: {año: valor}. Ventanas de VENTANAS_ANIO[dominio]."""
    w, paso, ini, fin, minimo = VENTANAS_ANIO[dominio]
    for inicio in range(ini, fin - w + 2, paso):
        anios = np.arange(inicio, inicio + w)
        y = np.array([serie.get(a, np.nan) for a in anios], float)
        ajustar(dominio, construccion, "ventanas", nodo, f"{inicio}-{inicio + w - 1}",
                anios - inicio + 1, y, minimo)


def periodo_completo(dominio, construccion, nodo, serie, ini, fin, minimo=3):
    anios = np.arange(ini, fin + 1)
    y = np.array([serie.get(a, np.nan) for a in anios], float)
    ajustar(dominio, construccion, "periodo_completo", nodo, f"{ini}-{fin}",
            anios - ini + 1, y, minimo)


# --------------------------------------------------------------- epidemias
def cargar_epidemia(clave):
    M = pd.read_csv(ruta(clave), parse_dates=["date"])
    series = {}
    for loc, g in M.groupby("location"):
        g = g.sort_values("date")
        fechas = pd.DatetimeIndex(g.date)
        if len(fechas) > 1 and not (np.diff(fechas.values).astype("timedelta64[D]").astype(int) == 1).all():
            log.warning("%s: %s tiene fechas no consecutivas", clave, loc)
        acum = pd.Series(g.total_cases.ffill().fillna(0).values, index=fechas)
        nuevos = acum.diff()
        nuevos[nuevos < 0] = np.nan
        series[loc] = (acum, nuevos.rolling(7, min_periods=7).mean())
    return M, series


def verificar_hub(dominio, M, umbral):
    hub, fecha = HUBS[(dominio, umbral)]
    M = M[~M.location.isin(AGREGADOS[dominio] | NO_PAIS)]
    M = M[~M.iso_code.astype(str).str.startswith("OWID_") | (M.location == "Kosovo")]
    primeros = {}
    for loc, g in M.groupby("location"):
        g = g.sort_values("date")
        ok = g.total_cases.ffill().fillna(0).values >= umbral
        if ok.any():
            primeros[loc] = g.date.values[ok.argmax()]
    orden = sorted(primeros.items(), key=lambda kv: (kv[1], kv[0]))
    obtenido = (orden[0][0], str(orden[0][1])[:10])
    if obtenido != (hub, fecha) or orden[1][1] == orden[0][1]:
        raise SystemExit(f"hub de {dominio} con umbral {umbral}: declarado {(hub, fecha)}, "
                         f"datos {obtenido} (segundo {orden[1]}): abortando.")
    log.info("hub %s umbral %d: %s (%s), confirmado; segundo %s (%s)", dominio, umbral, hub,
             fecha, orden[1][0], str(orden[1][1])[:10])
    return hub


def epidemia(dominio, clave, nodos_corpus):
    M, series = cargar_epidemia(clave)
    hub100 = verificar_hub(dominio, M, UMBRAL_PRINCIPAL)
    hub1000 = verificar_hub(dominio, M, UMBRAL_SENS)
    faltan = sorted(n for n in nodos_corpus if n not in series)
    if faltan:
        raise SystemExit(f"{dominio}: nodos sin serie {faltan}")
    conteo = []
    for umbral, hub in ((UMBRAL_PRINCIPAL, hub100), (UMBRAL_SENS, hub1000)):
        nodos = [n for n in nodos_corpus if n != hub and n not in AGREGADOS[dominio]]
        acum_h = series[hub][0]
        quedan = 0
        for nodo in nodos:
            acum, nuevos = series[nodo]
            idx = np.where(acum.values >= umbral)[0]
            if len(idx) == 0 or idx[0] + VENTANA_DIAS > len(acum):
                continue
            quedan += 1
            s = idx[0]
            sl = slice(s, s + VENTANA_DIAS)
            t = np.arange(1, VENTANA_DIAS + 1)
            esquema = f"arranque_{umbral}"
            hub_en = acum_h.reindex(acum.index[sl]).values
            ajustar(dominio, "C1", esquema, nodo, "k0", t, hub_en / acum.values[sl], MIN_DIAS)
            ajustar(dominio, "R_original", esquema, nodo, "k0", t, acum.values[sl], MIN_DIAS)
            ajustar(dominio, "C3", esquema, nodo, "k0", t, nuevos.values[sl], MIN_DIAS)
            if umbral != UMBRAL_PRINCIPAL:
                continue
            k = 0
            while s + PASO_DIAS * k + VENTANA_DIAS <= len(acum):
                a = s + PASO_DIAS * k
                sl = slice(a, a + VENTANA_DIAS)
                hub_en = acum_h.reindex(acum.index[sl]).values
                ajustar(dominio, "C3", "ventanas", nodo, f"k{k}", t, nuevos.values[sl], MIN_DIAS)
                ajustar(dominio, "C1", "ventanas", nodo, f"k{k}", t, hub_en / acum.values[sl], MIN_DIAS)
                ajustar(dominio, "R_original", "ventanas", nodo, f"k{k}", t, acum.values[sl],
                        MIN_DIAS)
                k += 1
        conteo.append({"dominio": dominio, "umbral": umbral, "hub": hub,
                       "nodos_candidatos": len(nodos), "nodos_con_60_dias": quedan})
        log.info("%s umbral %d (hub %s): %d nodos candidatos, %d con los 60 días", dominio,
                 umbral, hub, len(nodos), quedan)
    return conteo


# --------------------------------------------------------------- institucionales
def institucional_energia():
    eb = pd.read_csv(ruta("energia_b"))
    det = pd.read_csv(ruta("energia_det"))
    excl = set(det.loc[det.obs.astype(str).str.startswith("EXCLUIDA"), "cp_iso3"])
    nodos = sorted(set(eb.loc[eb.analisis == "principal", "iso_code"]) - excl)
    meta, disponible, valores, _ = energia.leer_owid(ruta("owid_energy"), max_anio_valores=2024)
    lista = energia.paises(meta["entidades"])
    R, X = energia.construir_R(valores, energia.miembros("principal", disponible, lista), 2000)
    for c in nodos:
        ventanas_anuales("Energia", "C2", c, X[c])
        ventanas_anuales("Energia", "R_original", c, R.get(c, {}))
        periodo_completo("Energia", "C2", c, X[c], 2000, 2024)
    log.info("Energía: %d nodos", len(nodos))


def inpc_anual():
    with zipfile.ZipFile(ruta("inpc")) as z:
        nombre = [n for n in z.namelist() if n.endswith("conjunto_de_datos_inpc_mensual.csv")][0]
        d = pd.read_csv(io.BytesIO(z.read(nombre)), encoding="latin1")
    d = d[d.CONCEPTO.str.endswith("Precios al Consumidor (INPC)")]
    d["anio"] = d.FECHA.str[:4].astype(int)
    meses = d.groupby("anio").size()
    completos = meses[meses == 12].index
    anual = d[d.anio.isin(completos)].groupby("anio").VALOR.mean()
    log.info("INPC: %d meses (%s a %s); años completos %d-%d", len(d), d.FECHA.min(),
             d.FECHA.max(), completos.min(), completos.max())
    return anual


def institucional_efipem():
    df = efipem_ajuste.leer_zip(ruta("efipem_zip"))
    t = df[(df.CATEGORIA == "Tema") & (df.TEMA == "Ingresos")]
    nominal = t.groupby(["CVE_ENT", "ANIO"]).VALOR.sum()
    inpc = inpc_anual()
    ents = sorted(nominal.index.get_level_values(0).unique())
    for e in ents:
        s = nominal.loc[e].to_dict()
        real = {a: v / (inpc[a] / 100.0) for a, v in s.items() if a in inpc.index}
        nodo = f"{int(e):02d}"
        ventanas_anuales("EFIPEM", "C2", nodo, real)
        periodo_completo("EFIPEM", "C2", nodo, real, 2003, 2023)
        periodo_completo("EFIPEM", "C2_nominal", nodo, s, 1989, 2025)
    log.info("EFIPEM: %d estados", len(ents))


def institucional_finanzas():
    nodos = set(pd.read_csv(ruta("finanzas")).pais_iso3)
    with gzip.open(ruta("wb_npl"), "rt", encoding="utf-8") as fh:
        datos = json.load(fh)[1]
    npl = {}
    for d in datos:
        if d["countryiso3code"] in nodos and d["value"] is not None:
            npl.setdefault(d["countryiso3code"], {})[int(d["date"])] = float(d["value"])
    for c in sorted(nodos):
        s = npl.get(c, {})
        ventanas_anuales("Finanzas-mundo", "C2", c, s)
        ventanas_anuales("Finanzas-mundo", "R_original", c,
                         {a: v / (100.0 - v) for a, v in s.items()})
        periodo_completo("Finanzas-mundo", "C2", c, s, 2010, 2024)
    log.info("Finanzas-mundo: %d nodos", len(nodos))


def institucional_B():
    P = pd.read_csv(ruta("b_pares"))
    _, pib = comercio_maddison.cargar_pib(log)
    for r in P.itertuples():
        nodo_s = pib[r.nodo].dropna().to_dict()
        ratio = (pib[r.hub] / pib[r.nodo]).dropna().to_dict()
        inicio = r.year_min
        while inicio + B_VENTANA - 1 <= r.year_max:
            anios = np.arange(inicio, inicio + B_VENTANA)
            tt = anios - inicio + 1
            etiqueta = f"{inicio}-{inicio + B_VENTANA - 1}"
            ajustar("B", "C2", "ventanas", r.id, etiqueta, tt,
                    [nodo_s.get(a, np.nan) for a in anios], B_MIN)
            ajustar("B", "R_original", "ventanas", r.id, etiqueta, tt,
                    [ratio.get(a, np.nan) for a in anios], B_MIN)
            inicio += B_PASO
        periodo_completo("B", "C2", r.id, nodo_s, r.year_min, r.year_max)
    log.info("B: %d pares", len(P))


def institucional_A2():
    sep = pd.read_csv(ruta("sep27"))
    casos = set(sep.loc[sep.dominio == "A2", "caso"])
    L = pd.read_csv(ruta("wup"))
    vistos = 0
    for pais, g in L.groupby("pais"):
        W = g.pivot_table(index="anio", columns="ciudad", values="pob_miles",
                          aggfunc="first").sort_index()
        if W.shape[1] < 2:
            continue
        hub = W.loc[1950].idxmax()
        for c in W.columns:
            caso = f"{pais}: {hub}/{c}"
            if c == hub or caso not in casos:
                continue
            vistos += 1
            s = W[c].dropna().to_dict()
            ventanas_anuales("A2", "C2", caso, s)
            periodo_completo("A2", "C2", caso, s, 1950, 2018)
    log.info("A2: %d de %d pares del corpus", vistos, len(casos))
    if vistos != len(casos):
        raise SystemExit("A2: no se reconstruyeron todos los pares del corpus")


# --------------------------------------------------------------- resumen y regla
def resumen(F):
    filas = []
    for (dom, cons, esq), g in F.groupby(["dominio", "construccion", "esquema"], sort=False):
        est = g[g.estimable == True]  # noqa: E712
        filas.append({"dominio": dom, "construccion": cons, "esquema": esq, "ajustes": len(g),
                      "nodos": g.nodo.nunique(), "b_mediana": g.b.median(),
                      "pct_b_neg": 100 * (g.b < 0).mean(), "pct_b_ge1": 100 * (g.b >= 1).mean(),
                      "dw_mediana": g.dw.median(), "rho_mediana": g.rho_ar1.median(),
                      "sig_nominal": int((g.p_exacto < 0.05).sum()), "estimables_ar1": len(est),
                      "sig_ar1_cota_inf": int(est.sig_ar1.sum()),
                      "sig_ar1_cota_sup": int(est.sig_ar1_solo_gl.sum()),
                      "sig_newey_west": int((g.p_newey_west < 0.05).sum())})
    S = pd.DataFrame(filas)
    S["firma_polo"] = (S.b_mediana >= FIRMA_MEDIANA) & (S.pct_b_neg <= FIRMA_PCT_NEG)
    return S


def por_ventana(F):
    V = F[F.esquema == "ventanas"]
    return (V.groupby(["dominio", "construccion", "ventana"], sort=False)
            .agg(ajustes=("b", "size"), b_mediana=("b", "median"),
                 pct_b_neg=("b", lambda b: 100 * (b < 0).mean()))
            .reset_index())


def arranque_vs_resto(F):
    """Epidemias en ventanas móviles: ventana k0 (arranque) frente a k >= 1."""
    V = F[(F.esquema == "ventanas") & F.dominio.isin(["E3", "E4"])].copy()
    V["tramo"] = np.where(V.ventana == "k0", "k0", "k>=1")
    return (V.groupby(["dominio", "construccion", "tramo"], sort=False)
            .agg(ajustes=("b", "size"), b_mediana=("b", "median"),
                 pct_b_neg=("b", lambda b: 100 * (b < 0).mean()))
            .reset_index())


def veredicto(S):
    def fila(dom, cons):
        r = S[(S.dominio == dom) & (S.construccion == cons) & (S.esquema == "ventanas")]
        return r.iloc[0]
    epid = {d: fila(d, "C3") for d in ("E3", "E4")}
    inst = {d: fila(d, "C2") for d in INSTITUCIONALES}
    c1 = all(bool(r.firma_polo) for r in epid.values())
    c2 = not any(bool(r.firma_polo) for r in inst.values())
    v = "real" if (c1 and c2) else ("artefacto" if not (c1 or c2) else "mixto")
    for d, r in {**epid, **inst}.items():
        log.info("regla %-15s %s mediana %+.3f %%b<0 %.1f firma=%s (%d ajustes)", d,
                 r.construccion, r.b_mediana, r.pct_b_neg, bool(r.firma_polo), r.ajustes)
    log.info("condición 1 (C3, E3 y E4 con firma): %s | condición 2 (C2, ningún institucional "
             "con firma): %s -> VEREDICTO: %s", c1, c2, v.upper())
    return {"condicion_1": c1, "condicion_2": c2, "veredicto": v,
            "epidemias_C3": {d: {"b_mediana": r.b_mediana, "pct_b_neg": r.pct_b_neg,
                                 "ajustes": int(r.ajustes), "firma": bool(r.firma_polo)}
                             for d, r in epid.items()},
            "institucionales_C2": {d: {"b_mediana": r.b_mediana, "pct_b_neg": r.pct_b_neg,
                                       "ajustes": int(r.ajustes), "firma": bool(r.firma_polo)}
                                   for d, r in inst.items()}}


def main():
    global log
    os.makedirs(SALIDA, exist_ok=True)
    log = configurar_log("CONMENSURABILIDAD-POLO", log_dir=SALIDA,
                         log_file="conmensurabilidad_polo_log.txt")
    log.info("=" * 78)
    log.info("CONMENSURABILIDAD DEL POLO (EXPLORATORIO) — docs/PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md")
    verificar_insumos()

    e3 = list(pd.read_csv(ruta("e3")).pais)
    sep = pd.read_csv(ruta("sep27"))
    e4 = [c[:-len(" mpox 2022")] for c in sep.loc[sep.dominio == "E4", "caso"]]
    conteo = epidemia("E3", "covid", e3) + epidemia("E4", "mpox", e4)
    institucional_energia()
    institucional_efipem()
    institucional_finanzas()
    institucional_B()
    institucional_A2()

    filas, _ = corregir_corpus(FILAS)
    F = pd.DataFrame(filas)[["dominio", "construccion", "esquema", "nodo", "ventana", "n", "b",
                             "se_b", "dw", "rho_ar1", "n_eff", "p_exacto", "p_newey_west",
                             "estimable", "sig_ar1", "sig_ar1_solo_gl"]]
    F.to_csv(os.path.join(SALIDA, "ajustes.csv.gz"), index=False,
             compression={"method": "gzip", "mtime": 0})
    S = resumen(F)
    S.to_csv(os.path.join(SALIDA, "resumen.csv"), index=False)
    por_ventana(F).to_csv(os.path.join(SALIDA, "por_ventana.csv"), index=False)
    arranque_vs_resto(F).to_csv(os.path.join(SALIDA, "arranque_vs_resto.csv"), index=False)
    pd.DataFrame(conteo).to_csv(os.path.join(SALIDA, "nodos_por_umbral.csv"), index=False)
    for r in S.itertuples():
        log.info("%-15s %-11s %-17s ajustes %5d nodos %4d | mediana %+.3f b<0 %5.1f%% b>=1 %5.1f%% | "
                 "DW %.2f rho %.2f | nominal %d AR1 [%d, %d] de %d NW %d | firma=%s", r.dominio,
                 r.construccion, r.esquema, r.ajustes, r.nodos, r.b_mediana, r.pct_b_neg,
                 r.pct_b_ge1, r.dw_mediana, r.rho_mediana, r.sig_nominal, r.sig_ar1_cota_inf,
                 r.sig_ar1_cota_sup, r.estimables_ar1, r.sig_newey_west, r.firma_polo)
    res = veredicto(S)
    res.update({"protocolo": "docs/PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md",
                "estado": "EXPLORATORIO", "ajustes": len(F), "nodos_por_umbral": conteo})
    with open(os.path.join(SALIDA, "resultado.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=2, default=float)
    log.info("salidas en %s", os.path.relpath(SALIDA, RAIZ))
    return 0


if __name__ == "__main__":
    sys.exit(main())
