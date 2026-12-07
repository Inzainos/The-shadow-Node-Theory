#!/usr/bin/env python3
"""Construye las dos tablas de Estado para los scripts del PR #114 (SNT).

Replica EXACTAMENTE la lógica de lectura y filtrado de
~/workspace/snt-taxonomia/aplicar_snt_estado.py §1 (serie primaria licitado):
  - archivos, en orden: slim/dncp_2022/records.csv, slim/dncp_2025/main.csv,
    slim/dncp_2026/main.csv
  - año = primeros 4 dígitos de la fecha de publicación; 2010<=anio<=2026
  - monto no vacío; buyer_name = primer nombre visto por buyer_id (setdefault)
  - solo PYG; status complete/active suma a licitado; resto excluido
  - R_entidad(anio) = licitado_entidad / (licitado_total - licitado_entidad),
    solo si total > entidad > 0 (serie_R del script original)
Regla R=0 2026 (adenda 2 §3 + docstring de estado_h3_prueba.py):
  - buyer con tenders publicados en 2026 (en el release 2026) pero todos fuera
    por estado o moneda -> fila 2026 con R = 0 explícito
  - buyer sin ningún tender publicado en 2026 -> sin fila de 2026 (ausente)
Salida: estado_series_R_2012_2026.csv y estado_licitado_por_entidad_anio.csv
en ~/workspace/snt-taxonomia/tablas-estado-2026-12-05/ + verificacion.json
"""
import csv, json, re, unicodedata
from collections import defaultdict

BASE = "/home/hatch/workspace/snt-taxonomia/datasets-nuevos-dominios/estado"
SLIM = f"{BASE}/slim"
OUT_DIR = "/home/hatch/workspace/snt-taxonomia/tablas-estado-2026-12-05"
VALORES = "/home/hatch/workspace/snt-taxonomia/estado-snt-valores.csv"

def year_of(s):
    if not s: return None
    m = re.match(r"(\d{4})", s.strip())
    return int(m.group(1)) if m else None

def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").upper())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def tipo_entidad(nombre):
    n = norm(nombre)
    if n.startswith("MUNICIPALIDAD"): return "municipalidad"
    if n.startswith("GOBIERNO DEPARTAMENTAL"): return "gobernacion"
    if n.startswith("UNIVERSIDAD"): return "universidad"
    if n.startswith("MINISTERIO"): return "ministerio"
    if n.startswith("CORTE SUPREMA") or n.startswith("CONGRESO") or n.startswith("PRESIDENCIA"): return "poder_del_estado"
    return "ente_descentralizado_o_empresa"

def read(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

# ---- 1. Lectura idéntica a aplicar_snt_estado.py §1 ----
ten_specs = [
    (f"{SLIM}/dncp_2022/records.csv", "compiledRelease/tender/datePublished",
     "compiledRelease/tender/value/amount", "compiledRelease/tender/value/currency",
     "compiledRelease/tender/status", "compiledRelease/buyer/id", "compiledRelease/buyer/name"),
    (f"{SLIM}/dncp_2025/main.csv", "tender_datePublished", "tender_value_amount", "tender_value_currency",
     "tender_status", "buyer_id", "buyer_name"),
    (f"{SLIM}/dncp_2026/main.csv", "tender_datePublished", "tender_value_amount", "tender_value_currency",
     "tender_status", "buyer_id", "buyer_name"),
]
ten = defaultdict(lambda: defaultdict(float))       # buyer -> anio -> Gs licitado PYG complete/active
ten_n = defaultdict(lambda: defaultdict(int))
buyer_name = {}
ten_files_rows = 0
ten_excl = defaultdict(float)
ten_usd = defaultdict(float)
for path, ycol, vcol, ccol, scol, bcol, bncol in ten_specs:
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
            else:
                ten_excl[y] += float(r[vcol])
        elif r[ccol] == "USD":
            ten_usd[y] += float(r[vcol])

total_ten_py = {y: sum(g[y] for g in ten.values()) for y in range(2010, 2027)}
total_ten_py = {y: v for y, v in total_ten_py.items() if v > 0}
total_ten_n = {y: sum(g[y] for g in ten_n.values()) for y in range(2010, 2027)}
total_ten_n = {y: v for y, v in total_ten_n.items() if v > 0}

# ---- 2. Buyers con tenders publicados en 2026 (release 2026) ----
# (cualquier status/moneda; monto no vacío — en los datos no hay diferencia)
buyers_2026_any = set()
for r in read(f"{SLIM}/dncp_2026/main.csv"):
    if year_of(r["tender_datePublished"]) == 2026 and r["buyer_id"].strip():
        buyers_2026_any.add(r["buyer_id"])
buyers_2026_con_licitado = {b for b in buyers_2026_any if ten.get(b, {}).get(2026, 0) > 0}
buyers_2026_R0 = sorted(buyers_2026_any - buyers_2026_con_licitado)
buyers_2026_sin_tender = sorted(set(ten) - buyers_2026_any - {""})

# ---- 3. Series R (regla serie_R del script original) ----
def serie_R(serie, total):
    anios, R = [], []
    for y in sorted(total):
        if y in serie and total[y] > serie[y] > 0:
            anios.append(y); R.append(serie[y] / (total[y] - serie[y]))
    return anios, R

series = {}   # bid -> {anio: R}
for bid in sorted(ten):
    if bid == "":
        continue  # buyer vacío: cuenta en el total, no es entidad
    anios, R = serie_R(ten[bid], total_ten_py)
    d = {a: r for a, r in zip(anios, R) if 2012 <= a <= 2026}
    # R=0 explícito 2026 (adenda 2 §3)
    if bid in buyers_2026_R0:
        d[2026] = 0.0
    series[bid] = d

# ---- 4. Verificación contra estado-snt.md y estado-snt-valores.csv ----
ESPERADO = {2012: 3.02, 2013: 0.82, 2014: 2.88, 2015: 2.54, 2016: 4.95, 2017: 5.46,
            2018: 6.17, 2019: 14.35, 2020: 10.44, 2021: 11.57, 2022: 17.80, 2023: 10.74,
            2024: 17.04, 2025: 24.98, 2026: 7.49}
verif = {"totales_anuales": {}, "totales_ok": True}
for y, esp in ESPERADO.items():
    calc = total_ten_py.get(y, 0) / 1e12
    ok = abs(calc - esp) < 0.005  # tolerancia 0.005 billones (redondeo a 2 decimales)
    verif["totales_anuales"][y] = {"esperado_Gs_billones": esp, "calculado_Gs_billones": round(calc, 4),
                                   "n_procesos": total_ten_n.get(y, 0), "ok": ok}
    if not ok: verif["totales_ok"] = False
verif["total_ventana_2012_2025_Gs_billones"] = round(sum(total_ten_py.get(y, 0) for y in range(2012, 2026)) / 1e12, 4)
verif["total_ventana_esperado"] = 132.77
verif["ventana_ok"] = abs(verif["total_ventana_2012_2025_Gs_billones"] - 132.77) < 0.005
verif["n_procesos_2025"] = total_ten_n.get(2025, 0)
verif["n_procesos_2025_esperado"] = 8292
verif["filas_leidas"] = ten_files_rows
verif["buyers_2026_con_tender"] = len(buyers_2026_any)
verif["buyers_2026_R0_explicito"] = buyers_2026_R0
verif["n_2026_R0"] = len(buyers_2026_R0)

# frozen CSV
frozen = {}
with open(VALORES, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        frozen[r["entidad_id"]] = r
verif["n_frozen"] = len(frozen)
verif["frozen_sin_serie"] = [e for e in frozen if e not in series]
verif["frozen_sin_serie_2012_2026"] = [e for e in verif["frozen_sin_serie"]
                                        if not any(2012 <= a <= 2026 for a in series.get(e, {}))]
# R_ultimo y R_2026_parcial
dif_Rultimo = []
dif_R26 = []
nombre_dif = []
tipo_dif = []
for eid, fr in frozen.items():
    s = series.get(eid, {})
    if fr["R_ultimo"].strip() and fr["R_ultimo_anio"].strip():
        a = int(fr["R_ultimo_anio"])
        if a in s:
            d = abs(s[a] - float(fr["R_ultimo"]))
            if d > 5e-4:
                dif_Rultimo.append((eid, a, round(s[a], 6), float(fr["R_ultimo"]), round(d, 6)))
    if fr["R_2026_parcial"].strip():
        if 2026 in s:
            d = abs(s[2026] - float(fr["R_2026_parcial"]))
            if d > 5e-4:
                dif_R26.append((eid, round(s[2026], 6), float(fr["R_2026_parcial"]), round(d, 6)))
        else:
            dif_R26.append((eid, "SIN R2026 en series", float(fr["R_2026_parcial"]), None))
    # nombre y tipo
    if buyer_name.get(eid, "") != fr["entidad_nombre"]:
        nombre_dif.append((eid, buyer_name.get(eid, ""), fr["entidad_nombre"]))
    if tipo_entidad(buyer_name.get(eid, "")) != fr["tipo_entidad"]:
        tipo_dif.append((eid, tipo_entidad(buyer_name.get(eid, "")), fr["tipo_entidad"]))
verif["dif_Rultimo_mayor_5e4"] = dif_Rultimo
verif["dif_R2026_mayor_5e4"] = dif_R26
verif["nombre_diferente"] = nombre_dif
verif["tipo_diferente"] = tipo_dif
# entidades con R_ultimo_anio 2025 sin R2025 en series (el H3 las excluiría)
verif["sin_R2025_pese_a_ultimo_2025"] = [e for e, fr in frozen.items()
    if fr["R_ultimo_anio"].strip() == "2025" and 2025 not in series.get(e, {})]
# municipal 2025
tot25 = total_ten_py[2025]
muni25_aj = sum(ten[b][2025] for b in ten if b and tipo_entidad(buyer_name.get(b, "")) == "municipalidad"
                and frozen.get(b, {}).get("b_R_n", "").strip() != "" and int(float(frozen[b]["b_R_n"])) >= 8)
muni25_serie = sum(ten[b][2025] for b in ten if b and tipo_entidad(buyer_name.get(b, "")) == "municipalidad")
n_muni_aj = sum(1 for b in ten if b and tipo_entidad(buyer_name.get(b, "")) == "municipalidad"
                and frozen.get(b, {}).get("b_R_n", "").strip() != "" and int(float(frozen[b]["b_R_n"])) >= 8 and 2025 in ten[b])
n_muni_serie = sum(1 for b in ten if b and tipo_entidad(buyer_name.get(b, "")) == "municipalidad" and 2025 in ten[b])
verif["municipal_2025"] = {"ajustadas_pct": round(100 * muni25_aj / tot25, 2), "n_ajustadas": n_muni_aj,
                           "con_serie_pct": round(100 * muni25_serie / tot25, 2), "n_con_serie": n_muni_serie,
                           "esperado_ajustadas_pct": 5.35, "esperado_con_serie_pct": 5.72,
                           "esperado_n_ajustadas": 191, "esperado_n_con_serie": 262}
# top-3 2025
top25 = sorted(((b, ten[b][2025] / tot25 * 100) for b in ten if b and 2025 in ten[b]),
               key=lambda kv: -kv[1])[:3]
verif["top3_2025"] = [(b, buyer_name.get(b, ""), round(p, 2)) for b, p in top25]
verif["top3_2025_total_pct"] = round(sum(p for _, p in top25), 2)
# conteos
verif["n_entidades_series"] = len(series)
verif["n_filas_series"] = sum(len(d) for d in series.values())
verif["anios_series"] = sorted({a for d in series.values() for a in d})
verif["n_entidades_licitado"] = len([b for b in ten if b and any(2012 <= a <= 2026 and v > 0 for a, v in ten[b].items())])
verif["n_filas_licitado"] = sum(1 for b in ten if b for a, v in ten[b].items() if 2012 <= a <= 2026 and v > 0)
verif["buyer_vacio_total_Gs"] = round(sum(ten[""][a] for a in ten[""] if 2012 <= a <= 2026), 0) if "" in ten else 0
verif["buyer_vacio_anios"] = sorted(ten[""].keys()) if "" in ten else []

with open(f"{OUT_DIR}/verificacion.json", "w") as f:
    json.dump(verif, f, indent=2, ensure_ascii=False)

# ---- 5. Escritura de las tablas ----
with open(f"{OUT_DIR}/estado_series_R_2012_2026.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["entidad_id", "anio", "R"])
    for bid in sorted(series):
        for a in sorted(series[bid]):
            w.writerow([bid, a, "%.12f" % series[bid][a]])

with open(f"{OUT_DIR}/estado_licitado_por_entidad_anio.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["entidad_id", "entidad_nombre", "tipo_entidad", "anio", "licitado_Gs"])
    for bid in sorted(ten):
        if bid == "":
            continue
        for a in sorted(ten[bid]):
            if 2012 <= a <= 2026 and ten[bid][a] > 0:
                w.writerow([bid, buyer_name.get(bid, ""), tipo_entidad(buyer_name.get(bid, "")),
                            a, "%d" % round(ten[bid][a], 0)])

print(json.dumps({k: v for k, v in verif.items()
                  if k not in ("totales_anuales",)}, indent=2, ensure_ascii=False))
print("TOTALES ANUALES:")
for y, d in verif["totales_anuales"].items():
    print(f"  {y}: esperado {d['esperado_Gs_billones']:.2f} | calculado {d['calculado_Gs_billones']:.4f} | n={d['n_procesos']} | {'OK' if d['ok'] else 'DIFERENCIA'}")
