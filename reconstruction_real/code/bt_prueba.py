#!/usr/bin/env python3
"""Preregistro b(t) — «b como variable de estado».

Implementa `reconstruction_real/preregistro/PREREGISTRO_BT_2026-12-14.md`.

Modos:
- `estructura`: solo disponibilidad (celdas vacías o llenas, periodos, nodos).
  No convierte ni lee ningún valor (preregistro §7, paso 2). Escribe la tabla
  de nodos con su disponibilidad y una cota superior de las ventanas que
  podrían cumplir los mínimos.
- `correr`: la corrida única (§7, paso 4). Exige el DOI del release v2.9.0 de
  Zenodo, verifica el SHA-256 de cada entrada y escribe resultados y log.

Toda conversión de un valor pasa por `Celda.valor()`; la prueba
`test_bt_prueba.py` la intercepta para comprobar que `estructura` no convierte
ninguna celda. Los números de los JSON se cargan como texto
(`parse_float=str`, `parse_int=str`).
"""
import argparse
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import logging
import math
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.normpath(os.path.join(AQUI, "..", "data", "bt"))
FUENTES = os.path.join(DATOS, "fuentes")

SEMILLA = 20261214
REPLICAS = 2000
PERMUTACIONES = 2000
UMBRAL_CASOS = 100
MIN_VENTANAS = 3
# (ancho, paso, mínimo de puntos con dato) — preregistro §1.3
VENTANAS = {"semanal": (9, 4, 7), "anual": (10, 5, 7)}
ALFA = 0.05
# Umbral calibrado de H-bt1 por dominio (adenda 1c): el mayor α ≤ 0.05 con
# rechazo ≤ 5 % bajo el nulo en el peor AR(1) de {0.3, 0.5, 0.8}. Lo calcula
# `bt_calibracion_alfa.py` solo con la disponibilidad de los nodos.
ALFA_DOMINIO = {"gripe_h1n1": 0.013, "ebola": 0.0035, "colera_yemen": 0.004, "internet": 0.0015,
                "movil": 0.004, "pib_eeuu": 0.001, "pib_brasil": 0.0015}

# Número, clave, nombre, tipo — preregistro §3 (orden = desempate de H-bt2).
DOMINIOS = [
    (1, "gripe_h1n1", "Gripe pandémica A(H1N1)pdm09", "semanal"),
    (2, "ebola", "Ébola, África Occidental", "semanal"),
    (3, "colera_yemen", "Cólera, Yemen", "semanal"),
    (4, "internet", "Usuarios de internet (%)", "anual"),
    (5, "movil", "Suscripciones móviles", "anual"),
    (6, "pib_eeuu", "PIB real por estado, EE.UU.", "anual"),
    (7, "pib_brasil", "PIB real por estado, Brasil", "anual"),
]
# Semanas ISO (adenda 0 §2): (año, semana) inicial y final.
PERIODO_SEMANAL = {"gripe_h1n1": ((2009, 1), (2010, 52)), "ebola": ((2014, 1), (2016, 13)),
                   "colera_yemen": ((2017, 14), (2018, 52))}
# Fuentes que publican acumulados por fecha de informe (adenda 0 §3).
ACUMULADOS = {"ebola", "colera_yemen"}

# Entradas versionadas: ruta relativa a FUENTES -> SHA-256.
ENTRADAS = {
    "bea": ("bea/SAGDP9__ALL_AREAS_1997_2025.csv.gz",
            "e58e7e16aa0dce432bfff70c66e712f84471e8c1058dc6022e1918e075fb9d8b"),
    "wb_internet": ("bancomundial/wb_IT.NET.USER.ZS_1960_2025_2026-12-14.json.gz",
                    "48b7bac963d7e400589fca22d6ddd947cfd21aaa8998f9538c90fd747b2f9095"),
    "wb_movil": ("bancomundial/wb_IT.CEL.SETS_1960_2025_2026-12-14.json.gz",
                 "38ae6f880e83a8386b4b8d4728a7147888cfaa7425835b5f66dd6dbaf6c431d3"),
    "wb_paises": ("bancomundial/wb_paises_2026-12-14.json.gz",
                  "eabe1f6f99afb9fed543a0143b294b54e0e90961d378c2198ef8b1f7b5c3657a"),
    "ibge_pib": ("ibge/ibge_5938_v37_N3_2026-12-14.json",
                 "aa5693cc62117fb4cff8172ab0923a721f7ea25199c40c74a0c56b8fb8fe700d"),
    "ibge_deflactor": ("ibge/ibge_6784_v9811_N1_2026-12-14.json",
                       "e505eb8f0c01b96dbdcc9ac00d82dcba6d76a1992c2684214e788fee7eba7710"),
    "flunet": ("flunet/flunet_VIW_FNT_2009_2010_2026-12-14.csv",
               "1b5f94adfce08e2d3aae7c03b58e6be0eccc856782eb3136fd9a48bd11b584d7"),
    "ebola": ("ebola/rowca_data_ebola_public_2026-12-14.xlsx",
              "2d679a31a66f912da93fe0bd73da82a3c36b0d1143b1fcc298bc921d5f28f9f2"),
    "colera_yemen": ("colera_yemen/yemen_colera_gobernacion_2026-12-14.csv",
                     "c894bd043c2d2d92b613c9a05b34dbdb5aaa7582b5145e6ed8a568d3c94aff13"),
}
# Entradas que no se redistribuyen (términos de datos de la OMS; adenda 1 §2):
# se versiona solo su SHA-256 y la consulta exacta para volver a descargarlas.
SOLO_SHA = {"flunet": "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"
                      "&$filter=ISO_YEAR ge 2009 and ISO_YEAR le 2010"}
# Marcas de celda sin dato en las fuentes (BEA, IBGE, Banco Mundial).
VACIOS = {"", "..", "...", "-", "X", "(D)", "(NA)", "(NM)", "(L)", "(X)", "(S)"}

log = logging.getLogger("bt_prueba")


# ---------------------------------------------------------------- celdas

class Celda:
    """Celda de una fuente. Se puede saber si está vacía; el valor solo sale
    por `valor()`, que es el único punto de conversión del script."""

    __slots__ = ("_t",)

    def __init__(self, texto):
        self._t = texto

    def vacia(self):
        t = self._t
        return t is None or (isinstance(t, str) and t.strip() in VACIOS)

    no_numericas = 0  # celdas no vacías que no son un número: faltante (adenda 1 §4)

    def valor(self):
        try:
            return float(str(self._t).replace(",", "").strip())
        except ValueError:
            Celda.no_numericas += 1
            return float("nan")

    def __float__(self):
        raise TypeError("el valor de una celda solo sale por Celda.valor()")

    __int__ = __float__
    __index__ = __float__

    def __repr__(self):
        return "Celda(vacia=%s)" % self.vacia()

    __str__ = __repr__


class Suma:
    """Varias celdas del mismo nodo y periodo (FluNet: una fila por origen de
    la muestra). Vacía si todas lo están; el valor es la suma de las no vacías."""

    __slots__ = ("partes",)

    def __init__(self, partes):
        self.partes = list(partes)

    def vacia(self):
        return all(c.vacia() for c in self.partes)

    def valor(self):
        return sum(c.valor() for c in self.partes if not c.vacia())  # NaN si alguna no es número

    __float__ = Celda.__float__
    __int__ = __float__
    __index__ = __float__

    def __repr__(self):
        return "Suma(vacia=%s)" % self.vacia()

    __str__ = __repr__


# ---------------------------------------------------------------- entradas

def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as fh:
        for bloque in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloque)
    return h.hexdigest()


def ruta_entrada(clave):
    return os.path.join(FUENTES, ENTRADAS[clave][0])


def verificar_entradas(claves):
    for c in claves:
        r = ruta_entrada(c)
        if not os.path.exists(r) and c in SOLO_SHA:
            raise SystemExit("falta %s (no se redistribuye); descárgalo de %s" % (r, SOLO_SHA[c]))
        got = sha256(r)
        if got != ENTRADAS[c][1]:
            raise SystemExit("SHA-256 distinto en %s: %s" % (r, got))
        log.info("sha256 ok %s %s", ENTRADAS[c][0], got)


def _texto(ruta):
    if ruta.endswith(".gz"):
        with gzip.open(ruta, "rb") as fh:
            return fh.read().decode("utf-8")
    with open(ruta, "rb") as fh:
        return fh.read().decode("utf-8")


def _json(ruta):
    return json.loads(_texto(ruta), parse_float=str, parse_int=str)


def _nodo(nombre):
    return {"nombre": nombre, "celdas": {}}


def leer_bancomundial(clave_indicador):
    """Países (sin agregados) -> {año: Celda}. Agregados por la metadata del
    Banco Mundial (región «Aggregates»)."""
    paises = _json(ruta_entrada("wb_paises"))[1]
    agregados = {p["id"] for p in paises if p["region"]["value"].strip() == "Aggregates"}
    filas = _json(ruta_entrada(clave_indicador))[1]
    nodos, excluidos = {}, {}
    for f in filas:
        iso = (f.get("countryiso3code") or "").strip()
        nombre = f["country"]["value"]
        if not iso or iso in agregados:
            excluidos[iso or nombre] = "agregado del Banco Mundial" if iso else "sin código ISO3"
            continue
        n = nodos.setdefault(iso, _nodo(nombre))
        n["celdas"][int(f["date"])] = Celda(f.get("value"))
    return nodos, excluidos


def leer_bea():
    """Estados + DC, línea 1 (All industry total), dólares encadenados de 2017."""
    texto = _texto(ruta_entrada("bea"))
    r = csv.reader(io.StringIO(texto))
    cab = next(r)
    anios = [(i, int(c)) for i, c in enumerate(cab) if c.strip().isdigit()]
    nodos, excluidos = {}, {}
    for fila in r:
        if len(fila) < len(cab) or fila[4].strip() != "1":
            continue
        fips = fila[0].strip().strip('"').strip()
        nombre = fila[1].strip()
        codigo = int(fips)
        if codigo == 0 or codigo >= 90000 or codigo % 1000 != 0:
            excluidos[fips] = "agregado (EE.UU. o región BEA)"
            continue
        n = nodos.setdefault(fips, _nodo(nombre))
        for i, a in anios:
            n["celdas"][a] = Celda(fila[i])
    return nodos, excluidos


def leer_ibge():
    d = _json(ruta_entrada("ibge_pib"))[0]
    nodos = {}
    for s in d["resultados"][0]["series"]:
        loc = s["localidade"]
        n = nodos.setdefault(loc["id"], _nodo(loc["nome"]))
        for a, v in s["serie"].items():
            n["celdas"][int(a)] = Celda(v)
    return nodos, {}


def leer_deflactor_ibge():
    """Índice del deflactor implícito nacional, 2002 = 1 (preregistro §3)."""
    d = _json(ruta_entrada("ibge_deflactor"))[0]
    serie = d["resultados"][0]["series"][0]["serie"]
    var = {int(a): Celda(v) for a, v in serie.items()}
    indice = {2002: 1.0}
    a = 2003
    while a in var and not var[a].vacia():
        indice[a] = indice[a - 1] * (1.0 + var[a].valor() / 100.0)
        a += 1
    return indice


def semana_iso(fecha):
    a, s, _ = fecha.isocalendar()
    return (a, s)


def leer_flunet():
    """Muestras positivas a A(H1N1)pdm09 por país y semana ISO. Los códigos que
    empiezan por X son naciones del Reino Unido (subnacionales): fuera."""
    r = csv.DictReader(io.StringIO(_texto(ruta_entrada("flunet"))))
    partes, nombres, excluidos = {}, {}, {}
    for f in r:
        iso = f["COUNTRY_CODE"].strip()
        if len(iso) != 3 or iso.startswith("X"):
            excluidos[iso] = "subnacional (%s)" % f["COUNTRY_AREA_TERRITORY"].strip()
            continue
        nombres[iso] = f["COUNTRY_AREA_TERRITORY"].strip()
        p = (int(f["ISO_YEAR"]), int(f["ISO_WEEK"]))
        partes.setdefault(iso, {}).setdefault(p, []).append(Celda(f["AH1N12009"]))
    nodos = {iso: {"nombre": nombres[iso], "celdas": {p: Suma(cs) for p, cs in ps.items()}}
             for iso, ps in partes.items()}
    return nodos, excluidos


def _xlsx_filas(ruta, hoja):
    """Filas de una hoja como texto (sin convertir números)."""
    import xml.etree.ElementTree as ET
    import zipfile
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rel = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    with zipfile.ZipFile(ruta) as z:
        comp = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
                comp.append("".join(t.text or "" for t in si.iter("{%s}t" % ns["m"])))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rid = [h.get(rel) for h in wb.find("m:sheets", ns) if h.get("name") == hoja][0]
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        destino = [x.get("Target") for x in rels if x.get("Id") == rid][0]
        hoja_xml = z.read("xl/" + destino.lstrip("/").replace("xl/", "", 1))
    filas = []
    for row in ET.fromstring(hoja_xml).find("m:sheetData", ns):
        fila = {}
        for c in row:
            col = "".join(ch for ch in c.get("r") if ch.isalpha())
            v = c.find("m:v", ns)
            if c.get("t") == "s" and v is not None:
                fila[col] = comp[int(v.text)]
            elif c.get("t") == "inlineStr":
                fila[col] = "".join(t.text or "" for t in c.iter("{%s}t" % ns["m"]))
            else:
                fila[col] = v.text if v is not None else None
        filas.append(fila)
    return filas


def _fecha_excel(texto):
    return (dt.datetime(1899, 12, 30) + dt.timedelta(days=float(texto))).date()


def _norm_localidad(texto):
    import unicodedata
    t = unicodedata.normalize("NFKD", " ".join(str(texto).split()))
    return "".join(ch for ch in t if not unicodedata.combining(ch)).lower()


# Localidades que no son un solo distrito o están mal asignadas (adenda 1 §3).
EBOLA_PAISES = ("Guinea", "Liberia", "Sierra Leone")
EBOLA_FUERA = {"national": "total nacional", "western area": "agregado (Western Area Rural + Urban)",
               "freetown": "ambigua con Western Area Urban", "port": "etiqueta truncada",
               "lofa county@Guinea": "condado de Liberia asignado a Guinea"}


def _acumulado_semanal(registros):
    """registros: [(fecha, orden, Celda)] -> {semana ISO: Celda del último informe}."""
    out = {}
    for fecha, _, c in sorted(registros, key=lambda x: (x[0], x[1])):
        out[semana_iso(fecha)] = c
    return out


def leer_ebola():
    """Acumulado «Cases» (confirmados + probables + sospechosos) por distrito."""
    filas = _xlsx_filas(ruta_entrada("ebola"), "ROWCA Ebola All Sec Review")
    cab = filas[0]
    col = {cab[k]: k for k in cab}
    reg, nombres, excluidos = {}, {}, {}
    for i, f in enumerate(filas[1:]):
        pais = (f.get(col["Country"]) or "").strip()
        if pais not in EBOLA_PAISES or (f.get(col["Category"]) or "").strip() != "Cases":
            continue
        loc = _norm_localidad(f.get(col["Localite"]) or "")
        motivo = EBOLA_FUERA.get(loc) or EBOLA_FUERA.get(loc + "@" + pais)
        if not motivo and (loc.startswith("(") or "," in loc or " and " in loc):
            motivo = "varios distritos juntos"
        if motivo:
            excluidos[pais + ": " + loc] = motivo
            continue
        if not f.get(col["Date"]):
            excluidos["%s: fila %d" % (pais, i + 2)] = "sin fecha"
            continue
        fecha = _fecha_excel(f[col["Date"]])
        cod = pais + ": " + loc
        nombres[cod] = cod
        reg.setdefault(cod, []).append((fecha, i, Celda(f.get(col["Value"]))))
    nodos = {c: {"nombre": nombres[c], "celdas": _acumulado_semanal(r), "acumulado": True}
             for c, r in reg.items()}
    return nodos, excluidos


def leer_colera_yemen():
    """Acumulado de casos sospechosos desde el 27-04-2017 por gobernación (código
    COD; Moklla y Say'on, sin código, quedan con su etiqueta)."""
    r = csv.DictReader(io.StringIO(_texto(ruta_entrada("colera_yemen"))))
    reg, nombres = {}, {}
    for i, f in enumerate(r):
        pc = f["COD Gov Pcode"].strip()
        cod = ("YE" + pc) if pc and pc != "#N/A" else f["Governorate"].strip()
        nombres.setdefault(cod, f["COD Gov English"].strip() if pc != "#N/A" else cod)
        fecha = dt.date.fromisoformat(f["Date"].strip())
        reg.setdefault(cod, []).append((fecha, i, Celda(f["Cases"])))
    nodos = {c: {"nombre": nombres[c], "celdas": _acumulado_semanal(r), "acumulado": True}
             for c, r in reg.items()}
    return nodos, {}


LECTORES = {
    "internet": lambda: leer_bancomundial("wb_internet"),
    "movil": lambda: leer_bancomundial("wb_movil"),
    "pib_eeuu": leer_bea,
    "pib_brasil": leer_ibge,
    "gripe_h1n1": leer_flunet,
    "ebola": leer_ebola,
    "colera_yemen": leer_colera_yemen,
}
ENTRADAS_DOMINIO = {
    "internet": ["wb_internet", "wb_paises"],
    "movil": ["wb_movil", "wb_paises"],
    "pib_eeuu": ["bea"],
    "pib_brasil": ["ibge_pib", "ibge_deflactor"],
    "gripe_h1n1": ["flunet"], "ebola": ["ebola"], "colera_yemen": ["colera_yemen"],
}


# ---------------------------------------------------------------- calendario

def calendario_iso(ini, fin):
    d = dt.date.fromisocalendar(ini[0], ini[1], 1)
    ult = dt.date.fromisocalendar(fin[0], fin[1], 1)
    cal = []
    while d <= ult:
        cal.append(semana_iso(d))
        d += dt.timedelta(days=7)
    return cal


def calendario(dominio, tipo, nodos):
    if tipo == "semanal":
        return calendario_iso(*PERIODO_SEMANAL[dominio])
    con_dato = [p for n in nodos.values() for p, c in n["celdas"].items() if not c.vacia()]
    if not con_dato:
        return []
    return list(range(min(con_dato), max(con_dato) + 1))


# ---------------------------------------------------------------- estructura

def ventanas_posibles(disponible, ancho, paso, minimo):
    """Ventanas completas con ≥ mínimo de celdas no vacías, con t = 1 en el
    primer periodo disponible (cota superior: el nacimiento real exige valores)."""
    if not any(disponible):
        return 0
    i0 = disponible.index(True)
    resto = disponible[i0:]
    k, n = 0, 0
    while k * paso + ancho <= len(resto):
        if sum(resto[k * paso:k * paso + ancho]) >= minimo:
            n += 1
        k += 1
    return n


def disponibilidad(n, cal):
    """Periodos con dato posible (sin leer valores). En fuentes acumuladas la
    incidencia exige informe en la semana y en la anterior."""
    disp = [(p in n["celdas"] and not n["celdas"][p].vacia()) for p in cal]
    if n.get("acumulado"):
        disp = [False] + [a and b for a, b in zip(disp[:-1], disp[1:])]
    return disp


def modo_estructura(args):
    os.makedirs(os.path.dirname(os.path.abspath(args.salida)) or ".", exist_ok=True)
    log.info("script sha256 %s", sha256(os.path.abspath(__file__)))
    filas, resumen = [], {}
    for num, clave, nombre, tipo in DOMINIOS:
        if clave not in args.dominios:
            continue
        verificar_entradas(ENTRADAS_DOMINIO[clave])
        nodos, excluidos = LECTORES[clave]()
        cal = calendario(clave, tipo, nodos)
        ancho, paso, minimo = VENTANAS[tipo]
        aptos = 0
        for cod in sorted(nodos):
            n = nodos[cod]
            disp = disponibilidad(n, cal)
            idx = [i for i, x in enumerate(disp) if x]
            nv = ventanas_posibles(disp, ancho, paso, minimo)
            aptos += nv >= MIN_VENTANAS
            filas.append({
                "dominio": clave, "nodo": cod, "nombre": n["nombre"],
                "celdas_con_dato": len(idx),
                "primer_periodo": _etq(cal[idx[0]]) if idx else "",
                "ultimo_periodo": _etq(cal[idx[-1]]) if idx else "",
                "ventanas_posibles_cota": nv,
                "apto_cota": int(nv >= MIN_VENTANAS),
            })
        resumen[clave] = {
            "nodos": len(nodos), "excluidos": len(excluidos),
            "aptos_cota_superior": aptos,
            "calendario": [_etq(cal[0]), _etq(cal[-1])] if cal else [],
            "periodos": len(cal),
        }
        for cod, motivo in sorted(excluidos.items()):
            filas.append({"dominio": clave, "nodo": cod, "nombre": "", "celdas_con_dato": "",
                          "primer_periodo": "", "ultimo_periodo": "",
                          "ventanas_posibles_cota": "", "apto_cota": "excluido: " + motivo})
    campos = ["dominio", "nodo", "nombre", "celdas_con_dato", "primer_periodo",
              "ultimo_periodo", "ventanas_posibles_cota", "apto_cota"]
    with open(args.salida + "_nodos.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    info = {"modo": "estructura", "dominios": resumen, "lectura": {"valores_leidos": 0}}
    print(json.dumps(info, ensure_ascii=False, indent=1))
    log.info("valores_leidos: 0")
    return 0


def _etq(p):
    return "%d-SE%02d" % p if isinstance(p, tuple) else str(p)


# ---------------------------------------------------------------- series

def serie_semanal(n, cal, acumulado=False):
    """Incidencia semanal en el calendario del dominio (NaN = faltante)."""
    x = np.full(len(cal), np.nan)
    for i, p in enumerate(cal):
        c = n["celdas"].get(p)
        if c is not None and not c.vacia():
            x[i] = c.valor()
    if acumulado:
        inc = np.full(len(cal), np.nan)
        inc[1:] = x[1:] - x[:-1]  # NaN si falta cualquiera de las dos semanas
        with np.errstate(invalid="ignore"):
            inc[inc < 0] = np.nan
        return inc, x
    return x, np.nancumsum(np.where(np.isfinite(x) & (x > 0), x, 0.0))


def nacimiento_semanal(inc, acum):
    """Primera semana con incidencia > 0 en la que el acumulado del periodo
    llega a ≥ 100 (preregistro §1.2; adenda 1). En fuentes acumuladas, el
    acumulado es el de la fuente."""
    with np.errstate(invalid="ignore"):
        ok = (acum >= UMBRAL_CASOS) & np.isfinite(inc) & (inc > 0)
    idx = np.nonzero(ok)[0]
    return int(idx[0]) if idx.size else None


def serie_anual(n, cal, deflactor=None):
    x = np.full(len(cal), np.nan)
    for i, a in enumerate(cal):
        c = n["celdas"].get(a)
        if c is not None and not c.vacia():
            v = c.valor()
            if deflactor is not None:
                v = v / deflactor[a] if a in deflactor else np.nan
            x[i] = v
    return x


def nacimiento_anual(x):
    idx = np.nonzero(np.isfinite(x) & (x > 0))[0]
    return int(idx[0]) if idx.size else None


def recortar(x, i0):
    """Desde el nacimiento hasta el final del calendario: t = 1, 2, …; log(nivel)
    con NaN donde falta o el valor es ≤ 0."""
    y = x[i0:].astype(float)
    with np.errstate(divide="ignore", invalid="ignore"):
        logy = np.where(np.isfinite(y) & (y > 0), np.log(y), np.nan)
    t = np.arange(1, len(y) + 1, dtype=float)
    return t, logy, int(np.sum(np.isfinite(y) & (y <= 0)))


# ---------------------------------------------------------------- ajustes

def pesos_pendiente(x):
    """w tal que la pendiente OLS de y contra x es w·y."""
    xc = x - x.mean()
    return xc / np.sum(xc ** 2)


def disenio(t, logy, tipo):
    """Ventanas válidas y pesos lineales: b_k = W[k]·y_validos, d = c·b."""
    ancho, paso, minimo = VENTANAS[tipo]
    valido = np.isfinite(logy)
    pos = np.nonzero(valido)[0]
    lt = np.log(t)
    ks, filas = [], []
    k = 0
    while k * paso + ancho <= len(t):
        lo, hi = k * paso, k * paso + ancho  # índices [lo, hi)
        sel = pos[(pos >= lo) & (pos < hi)]
        if sel.size >= minimo:
            w = np.zeros(pos.size)
            w[np.searchsorted(pos, sel)] = pesos_pendiente(lt[sel])
            ks.append(k)
            filas.append(w)
        k += 1
    return pos, np.array(ks, dtype=float), (np.array(filas) if filas else np.zeros((0, pos.size)))


def ajuste_completo(t, logy):
    v = np.isfinite(logy)
    x, y = np.log(t[v]), logy[v]
    beta = float(pesos_pendiente(x) @ y)
    alfa = float(y.mean() - beta * x.mean())
    return alfa, beta, y - (alfa + beta * x)


def bloques(rng, n, replicas):
    """Índices de bootstrap de bloques móviles: (replicas, n)."""
    L = max(2, int(round(n ** (1.0 / 3.0))))
    L = min(L, n)
    nb = -(-n // L)
    ini = rng.integers(0, n - L + 1, size=(replicas, nb))
    idx = (ini[:, :, None] + np.arange(L)[None, None, :]).reshape(replicas, nb * L)
    return idx[:, :n], L


def aic_gauss(rss, n, k):
    return n * math.log(rss / n) + 2 * k if rss > 0 else -math.inf


def aic_logistica(t, logy):
    """Exploratorio §5.1: logística en espacio log; NaN si no converge."""
    from scipy.optimize import curve_fit
    v = np.isfinite(logy)
    x, y = t[v], logy[v]

    def f(tt, lk, r, t0):
        return lk - np.logaddexp(0.0, -r * (tt - t0))

    try:
        p, _ = curve_fit(f, x, y, p0=(y.max(), 0.1, np.median(x)), maxfev=20000)
        return aic_gauss(float(np.sum((y - f(x, *p)) ** 2)), y.size, 3)
    except Exception:  # noqa: BLE001 — exploratorio: se reporta como no convergió
        return float("nan")


def d_y_nulo(rng, t, logy, pos, ks, W, replicas):
    """d observado del nodo y sus réplicas bajo el nulo de ley de potencia
    constante (preregistro §4): y* = ajuste + residuos por bloques móviles."""
    y = logy[pos]
    b = W @ y
    c = pesos_pendiente(ks)
    d = float(c @ b)
    alfa, beta, res = ajuste_completo(t, logy)
    idx, L = bloques(rng, y.size, replicas)
    wd = c @ W
    d_star = wd @ (y - res) + res[idx] @ wd
    return y, b, d, alfa, beta, res, L, d_star


def p_dominio(d_obs, d_rep):
    """Mediana de d del dominio y p unilateral: fracción de réplicas cuya
    mediana (misma réplica para todos los nodos) es ≤ la observada."""
    if not d_obs:
        return float("nan"), float("nan")
    med = float(np.median(d_obs))
    return med, float(np.mean(np.median(np.vstack(d_rep), axis=0) <= med))


# ---------------------------------------------------------------- pruebas

def prueba_signos(d):
    d = np.asarray(d)
    d = d[d != 0]
    n, k = d.size, int(np.sum(d < 0))
    p = sum(math.comb(n, i) for i in range(k, n + 1)) / 2.0 ** n if n else float("nan")
    return n, k, p


def exactitud_balanceada(etq, pred, clases):
    rec = [np.mean(pred[etq == c] == c) for c in clases if np.any(etq == c)]
    return float(np.mean(rec))


def loo_centroide(x, etq, clases):
    """Leave-one-out con centroide más cercano; empates -> menor número de dominio."""
    x = np.asarray(x, dtype=float)
    pred = np.empty_like(etq)
    suma = {c: x[etq == c].sum() for c in clases}
    cuenta = {c: int(np.sum(etq == c)) for c in clases}
    for i in range(x.size):
        mejor, dist = None, math.inf
        for c in clases:  # en el orden de §3
            s, m = suma[c], cuenta[c]
            if etq[i] == c:
                s, m = s - x[i], m - 1
            if m == 0:
                continue
            dd = abs(x[i] - s / m)
            if dd < dist:
                mejor, dist = c, dd
        pred[i] = mejor
    return pred


# ---------------------------------------------------------------- corrida

def serie_nodo(tipo, n, cal, deflactor=None, acumulado=False):
    """Nivel del nodo en todo el calendario y el índice de nacimiento."""
    if tipo == "semanal":
        x, acum = serie_semanal(n, cal, acumulado=acumulado)
        return x, nacimiento_semanal(x, acum)
    x = serie_anual(n, cal, deflactor)
    return x, nacimiento_anual(x)


def preparar_nodo(tipo, x, i0, cal):
    if i0 is None:
        return None, "sin nacimiento"
    t, logy, no_pos = recortar(x, i0)
    pos, ks, W = disenio(t, logy, tipo)
    if ks.size < MIN_VENTANAS:
        return None, "ventanas válidas %d < %d" % (ks.size, MIN_VENTANAS)
    return {"t": t, "logy": logy, "pos": pos, "ks": ks, "W": W, "nacimiento": _etq(cal[i0]),
            "no_positivos": no_pos}, ""


def d_de(t, logy, tipo):
    """d de una serie (o NaN si no hay ≥ 3 ventanas válidas)."""
    pos, ks, W = disenio(t, logy, tipo)
    if ks.size < MIN_VENTANAS:
        return float("nan"), ks.size
    return float(pesos_pendiente(ks) @ (W @ logy[pos])), ks.size


def cociente_hub(tipo, x_hub, x, i0):
    """§5.2: b del cociente hub/nodo en las ventanas del nodo (t desde su nacimiento)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        r = x_hub[i0:] / x[i0:]
    t, logy, _ = recortar(r, 0)
    return d_de(t, logy, tipo)


def _mediana(v):
    v = [x for x in v if np.isfinite(x)]
    return float(np.median(v)) if v else float("nan")


def modo_correr(args):
    if not args.doi or not args.doi.startswith("10.5281/zenodo."):
        raise SystemExit("la corrida exige el DOI de Zenodo del release v2.9.0 (--doi)")
    os.makedirs(args.salida, exist_ok=True)
    fh = logging.FileHandler(os.path.join(args.salida, "corrida_log.txt"), mode="w", encoding="utf-8")
    fh.setFormatter(logging.Formatter("%(asctime)s | %(levelname)-7s | %(message)s"))
    log.addHandler(fh)
    log.info("DOI del release sellado: %s", args.doi)
    log.info("script sha256 %s", sha256(os.path.abspath(__file__)))
    claves = [c for _, c, _, _ in DOMINIOS]
    verificar_entradas(sorted({e for c in claves for e in ENTRADAS_DOMINIO[c]}))
    deflactor = leer_deflactor_ibge()
    Celda.no_numericas = 0

    rng = np.random.default_rng(SEMILLA)
    por_nodo, por_ventana, resumen = [], [], []
    etiquetas, d_todos, beta_todos = [], [], []
    for num, clave, nombre, tipo in DOMINIOS:
        nodos, excluidos = LECTORES[clave]()
        cal = calendario(clave, tipo, nodos)
        antes = Celda.no_numericas
        series = {}
        for cod in sorted(nodos):
            n = nodos[cod]
            series[cod] = serie_nodo(tipo, n, cal, deflactor if clave == "pib_brasil" else None,
                                     acumulado=n.get("acumulado", False))
        con_dato = [c for c in sorted(series) if np.any(np.isfinite(series[c][0]))]
        # §5.2: hub = mayor suma del nivel en el periodo (empate: código menor)
        hub = max(con_dato, key=lambda c: (float(np.nansum(series[c][0])), [-ord(ch) for ch in c]),
                  default=None)
        d_obs, d_rep, pref_log, d_cociente = [], [], [], []
        for cod in sorted(nodos):
            n = nodos[cod]
            x, i0 = series[cod]
            prep, motivo = preparar_nodo(tipo, x, i0, cal)
            fila = {"dominio": clave, "nodo": cod, "nombre": n["nombre"],
                    "con_dato": int(cod in con_dato), "es_hub": int(cod == hub)}
            if prep is None:
                fila.update({"excluido": motivo})
                por_nodo.append(fila)
                continue
            t, logy, pos, ks, W = prep["t"], prep["logy"], prep["pos"], prep["ks"], prep["W"]
            y, b, d, alfa, beta, res, L, d_star = d_y_nulo(rng, t, logy, pos, ks, W, REPLICAS)
            d_obs.append(d)
            d_rep.append(d_star)
            etiquetas.append(clave)
            d_todos.append(d)
            beta_todos.append(beta)
            aic_pl = aic_gauss(float(np.sum(res ** 2)), y.size, 2)
            aic_lg = aic_logistica(t, logy)
            pref = int(np.isfinite(aic_lg) and aic_lg < aic_pl)
            pref_log.append(pref)
            if cod != hub and hub is not None:
                d_hub, v_hub = cociente_hub(tipo, series[hub][0], x, i0)
            else:
                d_hub, v_hub = float("nan"), 0
            d_cociente.append(d_hub)
            fila.update({
                "excluido": "", "nacimiento": prep["nacimiento"], "puntos_validos": y.size,
                "no_positivos": prep["no_positivos"], "ventanas_validas": ks.size, "bloque": L,
                "d": d, "beta": beta, "alfa": alfa,
                "aic_potencia": aic_pl, "aic_logistica": aic_lg, "prefiere_logistica": pref,
                "d_cociente_hub": d_hub, "ventanas_cociente_hub": v_hub,
            })
            por_nodo.append(fila)
            for k, bk in zip(ks, b):
                por_ventana.append({"dominio": clave, "nodo": cod, "k": int(k), "b_k": float(bk)})
        for cod, motivo in sorted(excluidos.items()):
            por_nodo.append({"dominio": clave, "nodo": cod, "nombre": "", "excluido": motivo})
        med, p = p_dominio(d_obs, d_rep)
        alfa_c = ALFA_DOMINIO[clave]
        betas = [f["beta"] for f in por_nodo if f["dominio"] == clave and not f.get("excluido")]
        motivos = [f["excluido"] for f in por_nodo if f["dominio"] == clave and f.get("excluido")]
        dd, pl = np.array(d_obs), np.array(pref_log, dtype=bool)
        resumen.append({
            "num": num, "dominio": clave, "nodos_leidos": len(nodos), "nodos_con_dato": len(con_dato),
            "nodos_con_d": len(d_obs), "nodos_excluidos": len(motivos),
            "excluidos_sin_nacimiento": sum(m == "sin nacimiento" for m in motivos),
            "excluidos_ventanas": sum(m.startswith("ventanas") for m in motivos),
            "excluidos_lector": len(excluidos),
            "celdas_no_numericas": Celda.no_numericas - antes,
            "mediana_d": med, "pct_d_neg": 100.0 * float(np.mean(dd < 0)) if d_obs else float("nan"),
            "p_hbt1": p, "alfa_calibrado": alfa_c, "sig": int(p < alfa_c) if d_obs else 0,
            "mediana_beta": float(np.median(betas)) if betas else float("nan"),
            "pct_prefiere_logistica": 100.0 * float(np.mean(pl)) if d_obs else float("nan"),
            "mediana_d_prefiere_logistica": _mediana(dd[pl]) if d_obs else float("nan"),
            "mediana_d_prefiere_potencia": _mediana(dd[~pl]) if d_obs else float("nan"),
            "hub": hub or "", "mediana_d_cociente_hub": _mediana(d_cociente),
        })
        log.info("%s: nodos con d %d, mediana d %.4f, p %.4f", clave, len(d_obs), med, p)

    n_s, k_s, p_s = prueba_signos(d_todos)
    sig = sum(r["sig"] for r in resumen)
    acelera = sum(1 for r in resumen if r["mediana_d"] > 0)
    hbt1 = {
        "dominios_sig": sig, "regla_dominios": ">= 5 de 7 con p < alfa calibrado del dominio (adenda 1c)",
        "alfa_calibrado": dict(ALFA_DOMINIO),
        "signos": {"n": n_s, "d_neg": k_s, "p": p_s},
        "respaldada": bool(sig >= 5 and p_s < ALFA),
        "crecimiento_que_acelera": bool(acelera >= 4), "dominios_mediana_d_pos": acelera,
    }

    clases = [c for _, c, _, _ in DOMINIOS]
    etq = np.array(etiquetas, dtype=object)
    ba_d = exactitud_balanceada(etq, loo_centroide(d_todos, etq, clases), clases)
    ba_b = exactitud_balanceada(etq, loo_centroide(beta_todos, etq, clases), clases)
    rng_p = np.random.default_rng(SEMILLA)
    perm = []
    for _ in range(PERMUTACIONES):
        e = rng_p.permutation(etq)
        perm.append(exactitud_balanceada(e, loo_centroide(d_todos, e, clases), clases))
    p_perm = float(np.mean(np.array(perm) >= ba_d))
    pred = loo_centroide(d_todos, etq, clases)
    confusion = {c: {c2: int(np.sum((etq == c) & (pred == c2))) for c2 in clases} for c in clases}
    hbt2 = {
        "exactitud_balanceada_d": ba_d, "exactitud_balanceada_beta": ba_b,
        "azar": 1.0 / len(clases), "p_permutacion": p_perm, "confusion_d": confusion,
        "respaldada": bool(ba_d > ba_b and ba_d > 1.0 / len(clases) and p_perm < ALFA),
    }

    _csv(os.path.join(args.salida, "por_nodo.csv"), por_nodo)
    _csv(os.path.join(args.salida, "por_ventana.csv"), por_ventana)
    _csv(os.path.join(args.salida, "resumen_dominios.csv"), resumen)
    res = {"doi_release": args.doi, "semilla": SEMILLA, "replicas": REPLICAS,
           "permutaciones": PERMUTACIONES, "H_bt1": hbt1, "H_bt2": hbt2,
           "celdas_no_numericas": Celda.no_numericas,
           "entradas": {k: v[1] for k, v in ENTRADAS.items()}}
    with open(os.path.join(args.salida, "resultado.json"), "w", encoding="utf-8") as fh2:
        json.dump(res, fh2, ensure_ascii=False, indent=1, sort_keys=True)
        fh2.write("\n")
    log.info("H-bt1 respaldada: %s; H-bt2 respaldada: %s", hbt1["respaldada"], hbt2["respaldada"])
    return 0


def _csv(ruta, filas):
    campos = []
    for f in filas:
        for k in f:
            if k not in campos:
                campos.append(k)
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        for f in filas:
            w.writerow({k: (repr(v) if isinstance(v, float) else v) for k, v in f.items()})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="modo", required=True)
    e = sub.add_parser("estructura")
    e.add_argument("--salida", required=True)
    e.add_argument("--dominios", nargs="+", default=[c for _, c, _, _ in DOMINIOS])
    c = sub.add_parser("correr")
    c.add_argument("--salida", required=True)
    c.add_argument("--doi", required=True)
    args = ap.parse_args(argv)
    if not log.handlers:
        logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-7s | %(message)s")
    log.setLevel(logging.INFO)
    return modo_estructura(args) if args.modo == "estructura" else modo_correr(args)


if __name__ == "__main__":
    sys.exit(main())
