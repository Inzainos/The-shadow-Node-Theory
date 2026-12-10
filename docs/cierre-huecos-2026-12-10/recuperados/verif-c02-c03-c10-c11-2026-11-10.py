import csv, json, math
import numpy as np

BASE = "/home/hatch/workspace/snt-taxonomia"
LIMPIO = f"{BASE}/datasets-nuevos-dominios/finanzas/banco-mundial-finanzas-limpio.csv"
METRICAS = f"{BASE}/datasets-nuevos-dominios/finanzas/banco-mundial-decaimiento-metricas.csv"
VALORES = f"{BASE}/finanzas-mundo-snt-valores.csv"
VERIF = f"{BASE}/finanzas-mundo-snt-verificacion.json"

def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x)
    if n < 3: return None
    A = np.vstack([x, np.ones(n)]).T
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    p, ic = coef
    yh = p*x + ic
    ss_res = float(((y-yh)**2).sum()); ss_tot = float(((y-y.mean())**2).sum())
    return p, ic, (1-ss_res/ss_tot if ss_tot > 0 else 0.0), n

def loglog_b(anios, vals):
    x = np.asarray(anios, float) - 2009.0
    y = np.asarray(vals, float)
    m = (y > 0) & (x > 0)
    x, y = x[m], y[m]
    if len(x) < 5: return None
    r = ols(np.log(x), np.log(y))
    return (r[0], r[2], len(x)) if r else None

limpio = list(csv.DictReader(open(LIMPIO)))
por_pais = {}
for r in limpio:
    por_pais.setdefault(r["pais_iso3"], []).append(r)
for iso in por_pais:
    por_pais[iso].sort(key=lambda r: int(r["anio"]))

valores = {r["pais_iso3"]: r for r in csv.DictReader(open(VALORES))}
verif = json.load(open(VERIF))
met = {r["pais_iso3"]: r for r in csv.DictReader(open(METRICAS))}

print("=== C-02a: b_deriva del JSON vs recomputacion propia (log-log NPL crudo, t=anio-2009) ===")
for iso, col in [("COG","morosidad_pct"),("COG","morosidad_gfdd_pct"),("GNQ","morosidad_pct"),("GNQ","morosidad_gfdd_pct"),
                 ("TCD","morosidad_pct"),("TCD","morosidad_gfdd_pct"),("NPL","morosidad_pct"),("MOZ","morosidad_pct"),
                 ("BGD","morosidad_pct"),("KEN","morosidad_pct"),("KEN","morosidad_gfdd_pct"),("UKR","morosidad_pct"),
                 ("UKR","morosidad_gfdd_pct"),("DZA","morosidad_pct")]:
    s = [(int(r["anio"]), float(r[col])) for r in por_pais[iso] if r[col] and int(r["anio"]) >= 2010]
    bb = loglog_b([a for a,_ in s],[v for _,v in s])
    print(f"  {iso} {col}: b_rec={round(bb[0],3)} R2_rec={round(bb[1],3)} n={bb[2]}")

print("=== C-02b: b_R recomputado desde R_NPL (tabla limpia) vs b_R_analogo del CSV, 143 paises ===")
mism = []
for iso, v in valores.items():
    s = [(int(r["anio"]), float(r["morosidad_pct"])) for r in por_pais[iso] if r["morosidad_pct"] and int(r["anio"]) >= 2010]
    if len(s) < 8: 
        print(f"  {iso}: <8 puntos, sin b_R"); continue
    rnpl = [x/(100.0-x) for _, x in s]
    bb = loglog_b([a for a,_ in s], rnpl)
    b_csv = float(v["b_R_analogo"]); r2_csv = float(v["b_R_r2"]); n_csv = int(v["b_R_n"])
    ok = abs(round(bb[0],3)-b_csv) <= 0.002 and abs(round(bb[1],3)-r2_csv) <= 0.002 and bb[2]==n_csv
    if not ok:
        mism.append((iso, b_csv, round(bb[0],3), r2_csv, round(bb[1],3), n_csv, bb[2]))
print(f"  paises comparados: {len(valores)} ; discrepancias b_R: {len(mism)}")
for m in mism: print("   DISCREPANCIA:", m)
print("  b_R>=1 segun CSV:", sorted([(i, v["b_R_analogo"]) for i,v in valores.items() if float(v["b_R_analogo"])>=1]))
print("  b_deriva (WDI, morosidad_pct) de esos 4 segun CSV valores:", [(i, valores[i]["b_deriva_morosidad_CSV"]) for i in ["COG","GNQ","NPL","MOZ"]])
print("  clasificacion JSON R_analogo:", verif["R_analogo_clasificacion"], "| claves b_R en JSON:", [k for k in verif if "b_R" in k or "R_analogo" in k and "lista" in k])
print("  ¿JSON contiene lista b_R por pais? ", "b_R_lista" in verif or "R_analogo_lista" in verif)

print("=== C-03: Hong Kong y niveles ===")
res2024 = {r["pais_iso3"]: float(r["reservas_totales_usd"]) for r in limpio if r["anio"]=="2024" and r["reservas_totales_usd"]}
total24 = sum(res2024.values())
print(f"  paises con reservas 2024 en tabla limpia: {len(res2024)} ; total 2024: {total24/1e12:.3f} billones USD")
print(f"  HKG 2024 en tabla limpia: {res2024.get('HKG')} ; cuota: {res2024.get('HKG',0)/total24*100:.2f}%")
print(f"  JSON niveles: N0={verif['niveles_hub_reservas_2024']['N0_>=10pct']} N1={verif['niveles_hub_reservas_2024']['N1_3a10pct']} N2={verif['niveles_hub_reservas_2024']['N2_1a3pct']} N3={verif['niveles_hub_listas']['N3_<1pct'].__len__()} ; suma={1+6+14+len(verif['niveles_hub_listas']['N3_<1pct'])}")
en_niveles = set(verif["niveles_hub_listas"]["N0_>=10pct"]+verif["niveles_hub_listas"]["N1_3a10pct"]+verif["niveles_hub_listas"]["N2_1a3pct"]+verif["niveles_hub_listas"]["N3_<1pct"])
print(f"  HKG en niveles JSON: {'HKG' in en_niveles}")
con_dato_res = {r["pais_iso3"] for r in limpio if r["reservas_totales_usd"]}
print(f"  paises con algun dato de reservas (cualquier anio): {len(con_dato_res)}")
fuera = sorted(con_dato_res - en_niveles)
print(f"  fuera de niveles: {len(fuera)} -> {fuera}")
for iso in fuera:
    ult = max((int(r["anio"]) for r in por_pais[iso] if r["reservas_totales_usd"]), default=None)
    v24 = res2024.get(iso)
    m = met.get(iso, {})
    print(f"    {iso}: ultimo anio con reservas={ult} ; reservas 2024={v24} ; cuota2024={None if v24 is None else round(v24/total24*100,3)}% ; cuota JSON metricas={m.get('reservas_cuota_mundial_2024_pct')}")
print(f"  HKG fila metricas: reservas_ultimo={met.get('HKG',{}).get('reservas_ultimo')} anio={met.get('HKG',{}).get('reservas_ultimo_anio')} cuota2024={met.get('HKG',{}).get('reservas_cuota_mundial_2024_pct')} cagr={met.get('HKG',{}).get('reservas_cagr_2010_ultimo')}")

print("=== C-10: Chad provisiones y credito/depositos (tabla limpia, GFDD) ===")
for col, nom in [("provisiones_morosidad_pct","provisiones"),("credito_depositos_pct","credito/depositos")]:
    s = [(int(r["anio"]), float(r[col])) for r in por_pais["TCD"] if r[col]]
    s.sort()
    print(f"  TCD {nom}: serie completa 2010-ultimo: {[(a, round(v,2)) for a,v in s if a>=2010]}")
    print(f"    primero(2010)={s[0] if s else None} ; ultimo={s[-1]} ; max={max(s, key=lambda t:t[1])} ; valor 2018={dict(s).get(2018)} ; valor 2020={dict(s).get(2020)} ; valor 2021={dict(s).get(2021)}")
    mm = met.get("TCD", {})
    print(f"    metricas CSV: {nom} primero={mm.get(col+'_primero')} ultimo={mm.get(col+'_ultimo')} ultimo_anio={mm.get(col+'_ultimo_anio')} pendiente={mm.get(col+'_pendiente_anual')} r2={mm.get(col+'_r2')}")

print("=== C-11: superavit comercial 2015-2024 ===")
for iso in ["LUX","SGP","MAC","GAB","IRL","BMU","SMR","CYM","ARE","QAT","MLT","PRI"]:
    m = met.get(iso, {})
    print(f"  {iso}: balanza_media={m.get('balanza_media_2015_ultimo')} anios_superavit={m.get('balanza_anios_superavit_2015_ultimo')} n={m.get('balanza_n_2015_ultimo')}")
top = sorted([(float(m["balanza_media_2015_ultimo"]), iso, m["balanza_anios_superavit_2015_ultimo"]) for iso,m in met.items() if m.get("balanza_media_2015_ultimo")], reverse=True)[:14]
print("  top 14 por balanza media:", [(i, round(v,2), a) for v,i,a in top])
