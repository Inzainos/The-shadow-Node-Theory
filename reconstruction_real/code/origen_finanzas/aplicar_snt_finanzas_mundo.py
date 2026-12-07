#!/usr/bin/env python3
"""Aplicación SNT a Finanzas-mundo (Banco Mundial) — Fractal Core Research.

- Verifica b_deriva del CSV de métricas por recomputación (muestra) desde la
  tabla limpia.
- Construye el R-análogo por país: R_NPL(t) = NPL% / (100 - NPL%), misma
  aritmética parte/resto que la R(t) de Ueno (fondos en el hub / fondos en el
  resto del sistema). Ventana 2010-último, t-origen 2010 (t=1), ajuste
  log-log R(t)=a·t^b con las mismas convenciones del análisis de decaimiento
  (valores > 0, n>=5 para el ajuste; n>=8 para reportar).
- Bandas tipo Roche desde la serie propia de cada país, en forma R, con los
  umbrales de trabajo del análisis de decaimiento (NPL 10% alerta / 20%
  crisis): alerta R_NPL > 0.10 (NPL > 9.09%), crisis R_NPL > 0.25 (NPL > 20%).
  NO se transfiere el 0.10 de Ueno: son los umbrales del propio dominio.
- Panel de luz (capital regulatorio, capital/activos, provisiones) y niveles
  de hub por cuota de reservas mundiales 2024.
- Verifica los titulares del análisis de decaimiento contra los CSV.
"""
import csv, json, math
import numpy as np

BASE = "/home/hatch/workspace/snt-taxonomia/datasets-nuevos-dominios/finanzas"
LIMPIO = f"{BASE}/banco-mundial-finanzas-limpio.csv"
METRICAS = f"{BASE}/banco-mundial-decaimiento-metricas.csv"
AGREG = f"{BASE}/banco-mundial-finanzas-agregados.csv"
OUT_CSV = "/home/hatch/workspace/snt-taxonomia/finanzas-mundo-snt-valores.csv"
OUT_JSON = "/home/hatch/workspace/snt-taxonomia/finanzas-mundo-snt-verificacion.json"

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
    """log-log OLS R(t)=a·t^b, t = año-2009. Solo valores > 0, n>=5."""
    x = np.asarray(anios, float) - 2009.0
    y = np.asarray(vals, float)
    m = (y > 0) & (x > 0)
    x, y = x[m], y[m]
    if len(x) < 5: return None
    r = ols(np.log(x), np.log(y))
    return (r[0], r[2], len(x)) if r else None

# ---- carga ----
limpio = list(csv.DictReader(open(LIMPIO)))
met = {r["pais_iso3"]: r for r in csv.DictReader(open(METRICAS))}
por_pais = {}
for r in limpio:
    por_pais.setdefault(r["pais_iso3"], []).append(r)
for iso in por_pais:
    por_pais[iso].sort(key=lambda r: int(r["anio"]))

# ---- 1. verificación de b_deriva por recomputación (muestra: todos los países
# con señal de morosidad WDI) ----
import re
verif = {"ok": [], "falla": []}
for iso, m in met.items():
    for col in ("morosidad_pct", "morosidad_gfdd_pct"):
        if float(m.get(f"{col}_senal_decaimiento") or 0) != 1.0:
            continue
        mm = re.search(rf"{col}: b=(-?[\d.]+) \(R²=([\d.]+), n=(\d+)\)", m["b_deriva"] or "")
        if not mm:
            verif["falla"].append((iso, col, "sin b en CSV pese a señal")); continue
        b_csv, r2_csv, n_csv = float(mm.group(1)), float(mm.group(2)), int(mm.group(3))
        s = [(int(r["anio"]), float(r[col])) for r in por_pais[iso]
             if r[col] and int(r["anio"]) >= 2010]
        bb = loglog_b([a for a, _ in s], [v for _, v in s])
        if bb is None:
            verif["falla"].append((iso, col, "recomputo None")); continue
        b_r, r2_r, n_r = bb
        ok = abs(round(b_r, 3) - b_csv) <= 0.002 and abs(round(r2_r, 3) - r2_csv) <= 0.002 and n_r == n_csv
        (verif["ok"] if ok else verif["falla"]).append(
            (iso, col, f"b_csv={b_csv} b_rec={round(b_r,3)} R2_csv={r2_csv} R2_rec={round(r2_r,3)} n={n_csv}/{n_r}"))

# ---- 2. R-análogo por país ----
filas = []
for iso, g in por_pais.items():
    m = met.get(iso, {})
    s = [(int(r["anio"]), float(r["morosidad_pct"])) for r in g
         if r["morosidad_pct"] and int(r["anio"]) >= 2010]
    if len(s) < 8:
        continue
    anios = [a for a, _ in s]
    rnpl = [v / (100.0 - v) for _, v in s]
    bb = loglog_b(anios, rnpl)
    # cruces de banda (primera vez que se cruza en la ventana)
    def cruce(umbral):
        for a, r in zip(anios, rnpl):
            if r > umbral: return a
        return ""
    b_r, r2_r, n_fit = bb if bb else (None, None, None)
    if b_r is None:
        clasif = "sin ajuste"
    elif b_r < 0: clasif = "convergencia/leapfrog (b<0)"
    elif b_r < 1: clasif = "deriva 0<=b<1"
    else: clasif = "banda descriptiva b>=1 (sin clasificar)"
    filas.append({
        "pais_iso3": iso, "pais_nombre": m.get("pais_nombre", g[0]["pais_nombre"]),
        "region": g[0]["region"], "ingreso": g[0]["ingreso"],
        "n_npl_ventana": len(s), "ventana": f"2010-{anios[-1]}",
        "R_NPL_primero": round(rnpl[0], 4), "R_NPL_primero_anio": anios[0],
        "R_NPL_ultimo": round(rnpl[-1], 4), "R_NPL_ultimo_anio": anios[-1],
        "NPL_primero_pct": round(s[0][1], 3), "NPL_ultimo_pct": round(s[-1][1], 3),
        "b_R_analogo": round(b_r, 3) if b_r is not None else "",
        "b_R_r2": round(r2_r, 3) if r2_r is not None else "",
        "b_R_n": n_fit if n_fit is not None else "",
        "clasificacion_b": clasif,
        "cruce_alerta_R01_anio": cruce(0.10), "cruce_crisis_R025_anio": cruce(0.25),
        "senales_decaimiento_total": m.get("senal_decaimiento_total", ""),
        "tiempo_restante_estimado_anios": m.get("tiempo_restante_estimado_anios", ""),
        "tiempo_restante_indicador": m.get("tiempo_restante_indicador", ""),
        "b_deriva_morosidad_CSV": (re.search(r"morosidad_pct: b=(-?[\d.]+)", m.get("b_deriva") or "") or [None, ""])[1],
    })

# ---- 3. verificación de titulares ----
res_2010 = sum(float(r["reservas_totales_usd"]) for r in limpio if r["anio"] == "2010" and r["reservas_totales_usd"])
res_2024 = sum(float(r["reservas_totales_usd"]) for r in limpio if r["anio"] == "2024" and r["reservas_totales_usd"])
chn24 = next(float(r["reservas_totales_usd"]) for r in limpio if r["pais_iso3"] == "CHN" and r["anio"] == "2024")
top6 = sorted(((float(r["reservas_totales_usd"]), r["pais_iso3"]) for r in limpio if r["anio"] == "2024" and r["reservas_totales_usd"]), reverse=True)[:6]
npl_latest = {}
for r in limpio:
    if r["morosidad_pct"]:
        npl_latest[r["pais_iso3"]] = (int(r["anio"]), float(r["morosidad_pct"]))
vals = sorted(v for _, v in npl_latest.values())
mediana_npl = vals[len(vals)//2] if len(vals) % 2 else (vals[len(vals)//2 - 1] + vals[len(vals)//2]) / 2
npl_ge20 = sorted([(iso, a, v) for iso, (a, v) in npl_latest.items() if v >= 20], key=lambda t: -t[2])
npl_ge10 = sum(1 for _, v in npl_latest.values() if v >= 10)
sen = [int(m["senal_decaimiento_total"] or 0) for m in met.values()]
tiempo0 = sum(1 for m in met.values() if (m["tiempo_restante_estimado_anios"] or "") == "0.0")
tiempo_n = sum(1 for m in met.values() if m["tiempo_restante_estimado_anios"] not in ("", None))

# luz: último valor por país de capital regulatorio, capital/activos, provisiones
def ultimos(col):
    out = {}
    for r in limpio:
        if r[col]:
            out[r["pais_iso3"]] = (int(r["anio"]), float(r[col]))
    return out
car = ultimos("capital_regulatorio_pct"); cap = ultimos("capital_activos_pct"); prov = ultimos("provisiones_morosidad_pct")
zsc = ultimos("z_score")
luz = {
    "CAR_n": len(car), "CAR_bajo_8_alerta": sum(1 for _, v in car.values() if v < 8),
    "CAR_bajo_6_crisis": sum(1 for _, v in car.values() if v < 6),
    "CAR_min_pais": min(car.items(), key=lambda kv: kv[1][1]),
    "CAP_n": len(cap), "CAP_bajo_5_alerta": sum(1 for _, v in cap.values() if v < 5),
    "CAP_bajo_3_crisis": sum(1 for _, v in cap.values() if v < 3),
    "PROV_n": len(prov), "PROV_bajo_40_alerta": sum(1 for _, v in prov.values() if v < 40),
    "PROV_bajo_25_crisis": sum(1 for _, v in prov.values() if v < 25),
    "Z_n": len(zsc), "Z_bajo_5_alerta": sum(1 for _, v in zsc.values() if v < 5),
    "Z_bajo_3_crisis": sum(1 for _, v in zsc.values() if v < 3),
}
# niveles de hub por cuota de reservas 2024
cuotas = {}
for r in limpio:
    if r["anio"] == "2024" and r["reservas_totales_usd"]:
        cuotas[r["pais_iso3"]] = float(r["reservas_totales_usd"]) / res_2024 * 100
niveles = {"N0_>=10pct": [k for k, v in cuotas.items() if v >= 10],
           "N1_3a10pct": [k for k, v in cuotas.items() if 3 <= v < 10],
           "N2_1a3pct": [k for k, v in cuotas.items() if 1 <= v < 3],
           "N3_<1pct": [k for k, v in cuotas.items() if v < 1]}
# clasificación b del R-análogo
from collections import Counter
clasif_c = Counter(f["clasificacion_b"] for f in filas)
cruce_a = sum(1 for f in filas if f["cruce_alerta_R01_anio"])
cruce_c = sum(1 for f in filas if f["cruce_crisis_R025_anio"])

with open(OUT_CSV, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
    w.writeheader(); w.writerows(filas)

verificacion = {
    "b_deriva_recomputada_muestra": {"n_verificados": len(verif["ok"]), "n_fallas": len(verif["falla"]),
                                     "fallas": verif["falla"], "ok_detalle": verif["ok"]},
    "reservas_mundo_2010_usd": round(res_2010, 2), "reservas_mundo_2024_usd": round(res_2024, 2),
    "china_reservas_2024_usd": chn24, "china_cuota_2024_pct": round(chn24 / res_2024 * 100, 2),
    "top6_reservas_2024": [(iso, round(v, 2)) for v, iso in top6],
    "top6_cuota_2024_pct": round(sum(v for v, _ in top6) / res_2024 * 100, 2),
    "mediana_NPL_ultimo_pct": round(mediana_npl, 2), "n_paises_NPL_ultimo": len(npl_latest),
    "NPL_ge20": [(iso, a, round(v, 2)) for iso, a, v in npl_ge20],
    "NPL_ge10_n": npl_ge10,
    "senales_ge1": sum(1 for s in sen if s >= 1), "senales_ge3": sum(1 for s in sen if s >= 3),
    "tiempo_estimado_n": tiempo_n, "tiempo_ya_en_umbral_n": tiempo0,
    "luz": {k: (v if not isinstance(v, tuple) else [v[0], v[1]]) for k, v in luz.items()},
    "niveles_hub_reservas_2024": {k: len(v) for k, v in niveles.items()},
    "niveles_hub_listas": niveles,
    "R_analogo_n_paises": len(filas),
    "R_analogo_clasificacion": dict(clasif_c),
    "R_analogo_cruce_alerta_n": cruce_a, "R_analogo_cruce_crisis_n": cruce_c,
}
with open(OUT_JSON, "w") as f:
    json.dump(verificacion, f, indent=2, ensure_ascii=False)
print(json.dumps({k: v for k, v in verificacion.items() if k != "b_deriva_recomputada_muestra"}, indent=2, ensure_ascii=False))
print("b_deriva:", len(verif["ok"]), "OK,", len(verif["falla"]), "fallas:", verif["falla"][:5])
print("filas R-análogo:", len(filas))
