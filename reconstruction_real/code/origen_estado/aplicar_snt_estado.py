#!/usr/bin/env python3
"""Aplicación SNT al dominio Estado (Paraguay) — Fractal Core Research.

Sigue el molde de aplicar_snt_finanzas_mundo.py (misma aritmética, datos de Estado).

NODOS: entidades compradoras del Estado paraguayo (buyer DNCP, id DNCP-SICP-CODE,
estable entre archivos; 339/342 buyers de 2025 están en el bulk 2022). El buyer es
el nodo correcto: cuando buyer != procuringEntity, la segunda es una UOC
(Unidad Operativa de Contratación) del primero (p. ej. "Comando en Jefe UOC 1"
compra para el MDN; "Facultad de Ingeniería" para la UNA).
FLUJO: fondos públicos contratados.
  - Serie PRIMARIA (R-análogo): valor LICITADO (tender value) por buyer y anio de
    PUBLICACIÓN del tender (records.csv bulk 2010-2022 + main.csv 2025/2026), PYG,
    status complete/active (se excluyen cancelled/unsuccessful: no hubo flujo).
    El buyer viene en la fila: sin joins, sin atribución perdida. Ventana de
    ajuste 2012-2025 (t-origen 2012, t = anio-2011); 2026 es parcial (releases
    ene-ago) y queda fuera del ajuste, como observación. 2010-2011 pre-ventana
    (registro ralo: 5 y 6 procesos en el bulk).
  - Serie SECUNDARIA (contraste): valor ADJUDICADO por buyer y anio de adjudicación
    (awards.csv, con join al tender: bulk por compiledRelease/id, 2025/2026 por
    main_ocid; 100% en ambos). Los awards 2023/2024 NO se pueden atribuir a buyer
    (sus tenders no están en ningún archivo: 0 joins por OCID ni por main_id; su
    buyer_name cubre solo 0.4% del valor 2023 y 8.0% del 2024): aportan solo al
    TOTAL del sistema. Cobertura de atribución del valor adjudicado por anio:
    2012: 83%, 2013: 51%, 2014: 59%, 2015: 68%, 2016: 70%, 2017: 81%, 2018: 75%,
    2019: 70%, 2020: 71%, 2021: 56%, 2022: 68%, 2023: 61%, 2024: 62%, 2025-2026: 100%.
    El campo awards.buyer/id NO es el comprador (vacío en 24,113/24,215 del bulk y
    no coincide con el buyer del tender en 16,545/16,545 en 2025): no se usa.
  - PGN (MEF API v1): vigente/ejecutado por entidad 2023-2026 (430 filas); 4 años,
    SIN ajuste b (n<5). Niveles y ejecución.
  - COBERTURA: los archivos son snapshots por anio de release, disjuntos por OCID
    (solape 0 entre bulk/2025/2026). El bulk 2010-2022 es parcial (29,607 procesos
    para 13 anios; el registro OCP totaliza 246,686 licitaciones 2011-2026). Los
    anios 2023-2024 son DELGADOS en la serie licitada (1,253 y 1,765 procesos vs
    8,695 en 2025: no hay main.csv 2023/2024): se reporta el ajuste con y sin
    esos anios (sensibilidad).
MONEDA: solo PYG. Los montos en USD se EXCLUYEN y se reportan aparte: 262 awards
  en USD suman USD 3,795.25 billones (absurdo: PIB PY ~USD 45 mil M; top:
  USD 504,411,573,875 con buyer vacío) = corrupción de etiqueta de moneda, no flujo
  real. Tendidos USD 2025: USD 1,114,586,569 (54) y 2026: USD 1,856,517,466 (63),
  mismo tratamiento.
R-ANÁLOGO: R_entidad(t) = licitado_entidad(t) / (licitado_total(t) - entidad(t)),
  misma forma parte/resto que la R(t) de Ueno (fondos en el hub / fondos en el resto).
  Ajuste log-log R(t)=a·t^b, valores > 0, n>=5 ajuste, n>=8 reporte (convenciones
  del análisis de decaimiento / Finanzas-mundo).
BANDAS tipo Roche desde la serie propia de cada entidad, umbrales de concentración
  del propio dominio (NO se transfiere el 0.10 de Ueno mecánicamente): alerta R>0.10
  (cuota > 9.09% del total licitado), crisis R>0.25 (cuota > 20%).
LUZ (Estado, Elán): licitar, rendir cuentas, dejar trazabilidad. Umbrales de trabajo
  del análisis (declarados, no ley): competitiva por valor <50% alerta / <25% crisis;
  oferente único en competitivas >50% alerta / >75% crisis; ejecución PGN <70%
  alerta / <50% crisis.
HUB (Elán): IPS, MEF, Itaipú. MEF no compra por DNCP (es el Tesoro; sí está en PGN
  como 12-6, Gs 22.93 billones vigente 2025). Itaipú/Yacyretá EXCLUIDAS del registro
  DNCP (tratados) y ausentes del PGN (binacionales): invisibles en ambos datasets.
SOMBRA (Elán): fideicomiso, fondo, empresa pública que no licita como tal,
  consultora que ejecuta. Medible por observables: cuota no-competitiva, oferente
  único, ausencia en DNCP con PGN grande.
PUENTE (Elán): funcionario que mueve fondos y cobra por saber dónde están — NO
  medible con estos datos (gap).
"""
import csv, json, math, re, unicodedata
from collections import Counter, defaultdict
import numpy as np

BASE = "/home/hatch/workspace/snt-taxonomia/datasets-nuevos-dominios/estado"
SLIM = f"{BASE}/slim"
MEF = f"{BASE}/mef-api/salida"
OUT_CSV = "/home/hatch/workspace/snt-taxonomia/estado-snt-valores.csv"
OUT_JSON = "/home/hatch/workspace/snt-taxonomia/estado-snt-verificacion.json"

VENTANA_INI, VENTANA_FIN = 2012, 2025
T_ORIGEN = 2011  # t = anio - 2011; t=1 en 2012
ANIOS_DELGADOS = (2023, 2024)

def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x)
    if n < 3: return None
    A = np.vstack([x, np.ones(n)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    p, ic = coef
    yh = p * x + ic
    ss_res = float(((y - yh) ** 2).sum()); ss_tot = float(((y - y.mean()) ** 2).sum())
    return p, ic, (1 - ss_res / ss_tot if ss_tot > 0 else 0.0), n

def loglog_b(anios, vals):
    x = np.asarray(anios, float) - T_ORIGEN
    y = np.asarray(vals, float)
    m = (y > 0) & (x > 0)
    x, y = x[m], y[m]
    if len(x) < 5: return None
    r = ols(np.log(x), np.log(y))
    return (r[0], r[2], len(x)) if r else None

def year_of(s):
    if not s: return None
    m = re.match(r"(\d{4})", s.strip())
    return int(m.group(1)) if m else None

def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").upper())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

COMP = {"Licitación Pública Nacional", "Licitación Pública Internacional",
        "Licitación pública internacional", "Concurso de Ofertas",
        "Subasta a la baja electrónica nacional", "Subasta a la baja electrónica internacional",
        "BID - Licitación Internacional", "BID - Concurso de Ofertas (CO/CP)",
        "BID - Licitación Pública Nacional", "BM - Licitación Pública Internacional - LPI"}
NONC = {"Contratación Directa", "Contratación por Excepción", "Menor cuantía nacional",
        "Menor cuantía internacional", "Locación de Inmuebles", "CVE con difusión previa",
        "BID - Contratación Directa (CD/SD)"}

def mod_class(d):
    if d in COMP: return "competitiva"
    if d in NONC: return "no_competitiva"
    return "otra"

def tipo_entidad(nombre):
    n = norm(nombre)
    if n.startswith("MUNICIPALIDAD"): return "municipalidad"
    if n.startswith("GOBIERNO DEPARTAMENTAL"): return "gobernacion"
    if n.startswith("UNIVERSIDAD"): return "universidad"
    if n.startswith("MINISTERIO"): return "ministerio"
    if n.startswith("CORTE SUPREMA") or n.startswith("CONGRESO") or n.startswith("PRESIDENCIA"): return "poder_del_estado"
    return "ente_descentralizado_o_empresa"

# ============ 1. TENDERS: serie primaria (licitado por buyer y anio publicación) ============
ten_specs = [
    (f"{SLIM}/dncp_2022/records.csv", "compiledRelease/tender/datePublished",
     "compiledRelease/tender/value/amount", "compiledRelease/tender/value/currency",
     "compiledRelease/tender/procurementMethodDetails", "compiledRelease/tender/numberOfTenderers",
     "compiledRelease/tender/status", "compiledRelease/buyer/id", "compiledRelease/buyer/name"),
    (f"{SLIM}/dncp_2025/main.csv", "tender_datePublished", "tender_value_amount", "tender_value_currency",
     "tender_procurementMethodDetails", "tender_numberOfTenderers", "tender_status", "buyer_id", "buyer_name"),
    (f"{SLIM}/dncp_2026/main.csv", "tender_datePublished", "tender_value_amount", "tender_value_currency",
     "tender_procurementMethodDetails", "tender_numberOfTenderers", "tender_status", "buyer_id", "buyer_name"),
]
ten = defaultdict(lambda: defaultdict(float))       # buyer -> anio -> Gs licitado PYG (complete/active)
ten_n = defaultdict(lambda: defaultdict(int))
ten_usd = defaultdict(float)
ten_excl = defaultdict(float)  # valor excluido por status (cancelled/unsuccessful) PYG
mod_val = defaultdict(lambda: defaultdict(float))   # anio -> clase -> Gs
comp1 = defaultdict(lambda: [0, 0])                 # anio -> [n_1_oferente, n_con_dato] competitivas
buyer_name = {}
ten_files_rows = 0
for path, ycol, vcol, ccol, dcol, ncol, scol, bcol, bncol in ten_specs:
    for r in read(path):
        ten_files_rows += 1
        y = year_of(r[ycol])
        if y is None or y < 2010 or y > 2026: continue
        if not r[vcol]: continue
        bid = r[bcol]
        if bid and r[bncol]:
            buyer_name.setdefault(bid, r[bncol])
        if r[ccol] == "PYG":
            if r[scol] in ("complete", "active"):
                ten[bid][y] += float(r[vcol]); ten_n[bid][y] += 1
                mod_val[y][mod_class(r[dcol])] += float(r[vcol])
                if mod_class(r[dcol]) == "competitiva" and r[ncol] != "":
                    comp1[y][1] += 1
                    if r[ncol] == "1": comp1[y][0] += 1
            else:
                ten_excl[y] += float(r[vcol])
        elif r[ccol] == "USD":
            ten_usd[y] += float(r[vcol])
total_ten_py = {y: sum(g[y] for g in ten.values()) for y in range(2010, 2027)}
total_ten_py = {y: v for y, v in total_ten_py.items() if v > 0}
total_ten_n = {y: sum(g[y] for g in ten_n.values()) for y in range(2010, 2027)}
total_ten_n = {y: v for y, v in total_ten_n.items() if v > 0}

# ============ 2. AWARDS: serie secundaria (adjudicado, join al tender) ============
# tender por OCID / por compiledRelease/id -> buyer
rec = read(f"{SLIM}/dncp_2022/records.csv")
rec_by_id = {r["compiledRelease/id"]: (r["compiledRelease/buyer/id"], r["compiledRelease/buyer/name"]) for r in rec}
oc2buyer = {}
for r in rec: oc2buyer[r["compiledRelease/ocid"]] = (r["compiledRelease/buyer/id"], r["compiledRelease/buyer/name"])
for yr in ("2025", "2026"):
    for r in read(f"{SLIM}/dncp_{yr}/main.csv"):
        oc2buyer[r["ocid"]] = (r["buyer_id"], r["buyer_name"])
aw_specs = [
    (f"{SLIM}/dncp_2022/awards.csv", "compiledRelease/awards/0/date", "compiledRelease/awards/0/value/amount",
     "compiledRelease/awards/0/value/currency", "compiledRelease/awards/0/id", "compiledRelease/id", None),
    (f"{SLIM}/dncp_2023/awards.csv", "date", "value_amount", "value_currency", "id", None, "main_ocid"),
    (f"{SLIM}/dncp_2024/awards.csv", "date", "value_amount", "value_currency", "id", None, "main_ocid"),
    (f"{SLIM}/dncp_2025/awards.csv", "date", "value_amount", "value_currency", "id", None, "main_ocid"),
    (f"{SLIM}/dncp_2026/awards.csv", "date", "value_amount", "value_currency", "id", None, "main_ocid"),
]
awd = defaultdict(lambda: defaultdict(float))   # buyer -> anio -> Gs adjudicado PYG (atribuido)
awd_n = defaultdict(lambda: defaultdict(int))
awd_tot = defaultdict(float)                    # total sistema por anio (atribuido + no atribuido)
awd_tot_n = Counter()
awd_usd = defaultdict(float)
seen_aw = set()
n_aw_files = 0
for path, dcol, vcol, ccol, icol, idcol, occol in aw_specs:
    for r in read(path):
        n_aw_files += 1
        aid = r[icol]
        if aid in seen_aw: continue
        seen_aw.add(aid)
        y = year_of(r[dcol])
        if y is None or y < 2010 or y > 2026: continue
        if not r[vcol]: continue
        if r[ccol] == "USD":
            awd_usd[y] += float(r[vcol]); continue
        if r[ccol] != "PYG": continue
        v = float(r[vcol])
        awd_tot[y] += v; awd_tot_n[y] += 1
        if idcol:
            j = rec_by_id.get(r[idcol])
        else:
            j = oc2buyer.get(r[occol])
        if j is None: continue
        bid, bn = j
        if bid:
            buyer_name.setdefault(bid, bn)
            awd[bid][y] += v; awd_n[bid][y] += 1
total_awd_attr = {y: sum(g[y] for g in awd.values()) for y in range(2010, 2027)}
total_awd_attr = {y: v for y, v in total_awd_attr.items() if v > 0}

# ============ 3. PGN MEF ============
pgn = read(f"{MEF}/mef_pgn_presupuestapp.csv")
pgn_e = defaultdict(dict)
for r in pgn:
    key = (r["codigoNivel"], r["codigoEntidad"])
    pgn_e[key][int(r["anio"])] = (float(r["montoVigente"] or 0), float(r["montoEjecutado"] or 0), r["descripcionEntidad"])
pgn_tot = {}
for anio in (2023, 2024, 2025, 2026):
    g = [r for r in pgn if int(r["anio"]) == anio]
    vig = sum(float(r["montoVigente"] or 0) for r in g)
    eje = sum(float(r["montoEjecutado"] or 0) for r in g)
    pgn_tot[anio] = (len(g), vig, eje, eje / vig * 100 if vig else None)

bname_norm = {norm(n): bid for bid, n in buyer_name.items()}
def match_pgn(desc):
    nm = norm(re.sub(r"^\d+-", "", desc))
    if nm in bname_norm: return bname_norm[nm]
    cands = [(len(k), bid) for k, bid in bname_norm.items() if nm in k or k in nm]
    if not cands: return None
    cands.sort(reverse=True)
    return cands[0][1]
pgn_match = {}
for key in pgn_e:
    desc = next(iter(pgn_e[key].values()))[2]
    pgn_match[key] = match_pgn(desc)

# ============ 4. DEUDA ============
deuda = read(f"{MEF}/mef_deuda_saldo_2026-10-21.csv")
deuda_tot = sum(float(r["montoSaldoUSD"] or 0) for r in deuda)
deuda_ext = sum(float(r["montoSaldoUSD"] or 0) for r in deuda if r["fuenteDeuda"] == "EXTERNA")
deuda_int = sum(float(r["montoSaldoUSD"] or 0) for r in deuda if r["fuenteDeuda"] == "INTERNA")

# ============ 5. R-análogo por entidad ============
def serie_R(serie, total):
    anios, R = [], []
    for y in sorted(total):
        if y in serie and total[y] > serie[y] > 0:
            anios.append(y); R.append(serie[y] / (total[y] - serie[y]))
    return anios, R

def cruce(anios, R, umbral):
    for a, r in zip(anios, R):
        if r > umbral: return a
    return ""

filas = []
for bid in sorted(ten):
    anios, R = serie_R(ten[bid], total_ten_py)
    anios_v = [a for a in anios if VENTANA_INI <= a <= VENTANA_FIN]
    R_v = [r for a, r in zip(anios, R) if VENTANA_INI <= a <= VENTANA_FIN]
    bb = loglog_b(anios_v, R_v)
    b_r, r2_r, n_fit = bb if bb else (None, None, None)
    # sensibilidad: sin anios delgados 2023-2024
    anios_s = [a for a in anios_v if a not in ANIOS_DELGADOS]
    R_s = [r for a, r in zip(anios_v, R_v) if a not in ANIOS_DELGADOS]
    bb_s = loglog_b(anios_s, R_s)
    b_s, r2_s, n_s = bb_s if bb_s else (None, None, None)
    # serie secundaria adjudicado
    anios_a, R_a = serie_R(awd.get(bid, {}), total_awd_attr)
    anios_av = [a for a in anios_a if VENTANA_INI <= a <= VENTANA_FIN]
    R_av = [r for a, r in zip(anios_a, R_a) if VENTANA_INI <= a <= VENTANA_FIN]
    bb_a = loglog_b(anios_av, R_av)
    b_a, r2_a, n_a = bb_a if bb_a else (None, None, None)
    if b_r is None:
        clasif = "sin ajuste"
    elif b_r < 0: clasif = "convergencia/leapfrog (b<0)"
    elif b_r < 1: clasif = "deriva 0<=b<1"
    else: clasif = "banda descriptiva b>=1 (sin clasificar)"
    cuota25 = (ten[bid].get(2025, 0) / total_ten_py[2025] * 100) if 2025 in total_ten_py else None
    if cuota25 is None: nivel = ""
    elif cuota25 >= 10: nivel = "N0 Macro-Hub (>=10%)"
    elif cuota25 >= 3: nivel = "N1 Atractor (3-10%)"
    elif cuota25 >= 1: nivel = "N2 Bypass (1-3%)"
    else: nivel = "N3 Nodo (<1%)"
    filas.append({
        "entidad_id": bid, "entidad_nombre": buyer_name.get(bid, ""),
        "tipo_entidad": tipo_entidad(buyer_name.get(bid, "")),
        "n_anios_licitado": len(anios),
        "ventana_ajuste": f"{VENTANA_INI}-{VENTANA_FIN}",
        "R_primero": round(R_v[0], 4) if R_v else "",
        "R_primero_anio": anios_v[0] if anios_v else "",
        "R_ultimo": round(R_v[-1], 4) if R_v else "",
        "R_ultimo_anio": anios_v[-1] if anios_v else "",
        "R_2026_parcial": round([r for a, r in zip(anios, R) if a == 2026][0], 4) if 2026 in anios else "",
        "licitado_primero_Gs": round(ten[bid][anios_v[0]], 0) if anios_v else "",
        "licitado_ultimo_Gs": round(ten[bid][anios_v[-1]], 0) if anios_v else "",
        "licitado_total_ventana_Gs": round(sum(ten[bid][a] for a in anios_v), 0) if anios_v else "",
        "cuota_licitada_2025_pct": round(cuota25, 2) if cuota25 is not None else "",
        "nivel_hub_2025": nivel,
        "b_R_licitado": round(b_r, 3) if b_r is not None else "",
        "b_R_r2": round(r2_r, 3) if r2_r is not None else "",
        "b_R_n": n_fit if n_fit is not None else "",
        "clasificacion_b": clasif,
        "b_R_sin_2023_2024": round(b_s, 3) if b_s is not None else "",
        "b_R_sin_2023_2024_r2": round(r2_s, 3) if r2_s is not None else "",
        "b_R_sin_2023_2024_n": n_s if n_s is not None else "",
        "cruce_alerta_R01_anio": cruce(anios_v, R_v, 0.10),
        "cruce_crisis_R025_anio": cruce(anios_v, R_v, 0.25),
        "b_R_adjudicado": round(b_a, 3) if b_a is not None else "",
        "b_R_adjudicado_r2": round(r2_a, 3) if r2_a is not None else "",
        "b_R_adjudicado_n": n_a if n_a is not None else "",
        "n_anios_adjudicado": len(anios_a),
    })

# luz por entidad (ventana + 2025)
luz_val = defaultdict(lambda: defaultdict(float))
luz_val25 = defaultdict(lambda: defaultdict(float))
luz_1 = defaultdict(lambda: [0, 0])
luz_1_25 = defaultdict(lambda: [0, 0])
for path, ycol, vcol, ccol, dcol, ncol, scol, bcol, bncol in ten_specs:
    for r in read(path):
        y = year_of(r[ycol])
        if y is None or r[ccol] != "PYG" or not r[vcol]: continue
        if r[scol] not in ("complete", "active"): continue
        bid = r[bcol]
        c = mod_class(r[dcol])
        if VENTANA_INI <= y <= VENTANA_FIN:
            luz_val[bid][c] += float(r[vcol])
            if c == "competitiva" and r[ncol] != "":
                luz_1[bid][1] += 1
                if r[ncol] == "1": luz_1[bid][0] += 1
        if y == 2025:
            luz_val25[bid][c] += float(r[vcol])
            if c == "competitiva" and r[ncol] != "":
                luz_1_25[bid][1] += 1
                if r[ncol] == "1": luz_1_25[bid][0] += 1

def pct_comp(d):
    tot = d.get("competitiva", 0) + d.get("no_competitiva", 0)
    return round(d.get("competitiva", 0) / tot * 100, 1) if tot > 0 else ""

def pct_1(d):
    return round(d[0] / d[1] * 100, 1) if d[1] > 0 else ""

pgn_por_buyer = {}
for key, bid in pgn_match.items():
    if bid is None: continue
    d = pgn_e[key]
    if 2025 in d:
        vig25, eje25, _ = d[2025]
        pgn_por_buyer.setdefault(bid, []).append((key, vig25, eje25))
for f in filas:
    bid = f["entidad_id"]
    f["competitiva_valor_pct_ventana"] = pct_comp(luz_val.get(bid, {}))
    f["competitiva_valor_pct_2025"] = pct_comp(luz_val25.get(bid, {}))
    f["oferente_unico_pct_ventana"] = pct_1(luz_1.get(bid, [0, 0]))
    f["oferente_unico_pct_2025"] = pct_1(luz_1_25.get(bid, [0, 0]))
    f["oferente_unico_n_2025"] = luz_1_25.get(bid, [0, 0])[1]
    pg = pgn_por_buyer.get(bid, [])
    if pg:
        vig = sum(v for _, v, _ in pg); eje = sum(e for _, _, e in pg)
        f["PGN_vigente_2025_Gs"] = round(vig, 0)
        f["PGN_ejecutado_2025_Gs"] = round(eje, 0)
        f["PGN_ejecucion_2025_pct"] = round(eje / vig * 100, 1) if vig else ""
        f["PGN_entidades_matcheadas"] = ";".join(f"{k[0]}-{k[1]}" for k, _, _ in pg)
    else:
        f["PGN_vigente_2025_Gs"] = ""; f["PGN_ejecutado_2025_Gs"] = ""
        f["PGN_ejecucion_2025_pct"] = ""; f["PGN_entidades_matcheadas"] = ""

for f in filas:
    s = 0; det = []
    cv = f["competitiva_valor_pct_ventana"]
    if cv != "" and cv < 50: s += 1; det.append("no-competitiva>50% valor")
    ou = f["oferente_unico_pct_ventana"]
    if ou != "" and ou > 50: s += 1; det.append("oferente unico>50%")
    if f["b_R_licitado"] != "" and f["b_R_licitado"] >= 1: s += 1; det.append("b>=1")
    if f["cruce_crisis_R025_anio"] != "": s += 1; det.append("cruce crisis")
    ej = f["PGN_ejecucion_2025_pct"]
    if ej != "" and ej < 70: s += 1; det.append("ejecucion PGN<70%")
    f["senales_sombra_n"] = s
    f["senales_sombra_detalle"] = "; ".join(det)

ausentes = []
for key, bid in pgn_match.items():
    if bid is None:
        d = pgn_e[key]
        vig25 = d.get(2025, (0, 0, ""))[0]
        ausentes.append((key, d.get(2025, (0, 0, ""))[2], vig25))
ausentes.sort(key=lambda t: -t[2])

# ============ 6. titulares y verificación ============
from collections import Counter as Ctr
rep = [f for f in filas if f["b_R_n"] != "" and f["b_R_n"] >= 8]
clasif_c = Ctr(f["clasificacion_b"] for f in rep)
cruce_a = sum(1 for f in rep if f["cruce_alerta_R01_anio"] != "")
cruce_c = sum(1 for f in rep if f["cruce_crisis_R025_anio"] != "")
top25 = sorted(rep, key=lambda f: -(f["cuota_licitada_2025_pct"] if f["cuota_licitada_2025_pct"] != "" else 0))[:10]
top_b = sorted([f for f in rep if f["b_R_licitado"] != ""], key=lambda f: -f["b_R_licitado"])[:10]
top_sen = sorted(rep, key=lambda f: -f["senales_sombra_n"])[:12]
niveles = Ctr(f["nivel_hub_2025"] for f in rep if f["nivel_hub_2025"] != "")
# acuerdo licitado vs adjudicado (entidades con ambos b)
pares = [(f["b_R_licitado"], f["b_R_adjudicado"]) for f in rep
         if f["b_R_licitado"] != "" and f["b_R_adjudicado"] != ""]
acuerdo = None
if len(pares) >= 5:
    import numpy as _np
    a = _np.array([p[0] for p in pares]); b = _np.array([p[1] for p in pares])
    acuerdo = {"n": len(pares), "corr_pearson": round(float(_np.corrcoef(a, b)[0, 1]), 3),
               "dif_media_abs": round(float(_np.abs(a - b).mean()), 3)}

verificacion = {
    "serie_primaria": "licitado PYG por buyer y anio de publicacion (records.csv bulk + main.csv 2025/2026, status complete/active)",
    "serie_secundaria": "adjudicado PYG por buyer y anio de adjudicacion (awards.csv, join al tender)",
    "ventana_ajuste": f"{VENTANA_INI}-{VENTANA_FIN}", "t_origen": T_ORIGEN,
    "anios_delgados_sensibilidad": list(ANIOS_DELGADOS),
    "tenders_filas_leidas": ten_files_rows,
    "tenders_usd_excluidos_total_USD": round(sum(ten_usd.values()), 2),
    "tenders_excluidos_status_Gs_por_anio": {str(y): round(v, 0) for y, v in sorted(ten_excl.items())},
    "awards_archivos_filas": n_aw_files, "awards_unicos": len(seen_aw),
    "awards_usd_excluidos_n": sum(1 for _ in []),
    "awards_usd_excluidos_total_USD": round(sum(awd_usd.values()), 2),
    "awards_usd_por_anio_USD": {str(y): round(v, 2) for y, v in sorted(awd_usd.items())},
    "total_licitado_PYG_Gs_por_anio": {str(y): round(v, 0) for y, v in sorted(total_ten_py.items())},
    "n_procesos_licitado_por_anio": {str(y): v for y, v in sorted(total_ten_n.items())},
    "total_adjudicado_PYG_Gs_por_anio_sistema": {str(y): round(v, 0) for y, v in sorted(awd_tot.items())},
    "total_adjudicado_PYG_Gs_por_anio_atribuido": {str(y): round(v, 0) for y, v in sorted(total_awd_attr.items())},
    "modalidad_valor_PYG_Gs_por_anio": {str(y): {k: round(v, 0) for k, v in sorted(d.items())} for y, d in sorted(mod_val.items())},
    "oferente_unico_competitivas_por_anio": {str(y): {"n_1": a, "n_con_dato": b} for y, (a, b) in sorted(comp1.items())},
    "PGN_totales": {str(a): {"n_entidades": n, "vigente_Gs": round(v, 0), "ejecutado_Gs": round(e, 0),
                             "ejecucion_pct": round(p, 1) if p is not None else None} for a, (n, v, e, p) in sorted(pgn_tot.items())},
    "PGN_match_DNCP": {"entidades_PGN_2025": sum(1 for k in pgn_e if 2025 in pgn_e[k]),
                       "con_match_DNCP": sum(1 for k, b in pgn_match.items() if b is not None and 2025 in pgn_e[k]),
                       "sin_match_DNCP": sum(1 for k, b in pgn_match.items() if b is None and 2025 in pgn_e[k])},
    "deuda_2026_10_21": {"total_USD": round(deuda_tot, 2), "externa_USD": round(deuda_ext, 2),
                         "interna_USD": round(deuda_int, 2), "n_tramos": len(deuda)},
    "R_analogo_n_entidades_ajustadas": len(rep),
    "R_analogo_n_entidades_con_serie": len(filas),
    "R_analogo_clasificacion_b": dict(clasif_c),
    "R_analogo_cruce_alerta_n": cruce_a, "R_analogo_cruce_crisis_n": cruce_c,
    "niveles_hub_2025": dict(niveles),
    "acuerdo_b_licitado_vs_adjudicado": acuerdo,
    "top10_cuota_2025": [(f["entidad_id"], f["entidad_nombre"], f["cuota_licitada_2025_pct"],
                          f["b_R_licitado"], f["b_R_sin_2023_2024"], f["b_R_adjudicado"],
                          f["senales_sombra_n"]) for f in top25],
    "top10_b_R": [(f["entidad_id"], f["entidad_nombre"], f["b_R_licitado"], f["b_R_r2"],
                   f["b_R_n"], f["cuota_licitada_2025_pct"]) for f in top_b],
    "top_senales_sombra": [(f["entidad_id"], f["entidad_nombre"], f["senales_sombra_n"],
                            f["senales_sombra_detalle"], f["cuota_licitada_2025_pct"]) for f in top_sen],
    "ausentes_DNCP_con_PGN_2025_top": [(f"{k[0]}-{k[1]}", d, round(v, 0)) for k, d, v in ausentes[:12]],
    "ausentes_DNCP_con_PGN_2025_n": len(ausentes),
    "ausentes_DNCP_con_PGN_2025_vigente_total_Gs": round(sum(v for _, _, v in ausentes), 0),
}

with open(OUT_CSV, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
    w.writeheader(); w.writerows(filas)
with open(OUT_JSON, "w") as f:
    json.dump(verificacion, f, indent=2, ensure_ascii=False)

print(json.dumps({k: v for k, v in verificacion.items()
                  if k not in ("modalidad_valor_PYG_Gs_por_anio", "total_licitado_PYG_Gs_por_anio",
                               "total_adjudicado_PYG_Gs_por_anio_sistema",
                               "total_adjudicado_PYG_Gs_por_anio_atribuido")}, indent=2, ensure_ascii=False))
print("entidades con serie:", len(filas), "| ajustadas n>=8:", len(rep))
