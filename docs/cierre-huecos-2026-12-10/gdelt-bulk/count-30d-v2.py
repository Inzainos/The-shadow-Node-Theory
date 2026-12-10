#!/usr/bin/env python3
"""Recuento CORREGIDO de Paraguay por slot en los zips export GDELT descargados.

Correccion de codigo (medida, no supuesta): los campos de pais de GDELT 2.0
usan FIPS 10-4, no ISO 3166. Paraguay en FIPS es 'PA' ('PY' es el ISO).
Evidencia en los datos: el campo 54 trae valores AJ (Azerbaiyan en FIPS;
en ISO seria AZ), AS (Australia en FIPS; en ISO seria AU) y CH (China en
FIPS; en ISO seria CN). Por eso el conteo con 'PY' dio 0: PY no es un
codigo FIPS de ningun pais. El conteo valido es con 'PA'.

Criterios por fila:
  - pa_actiongeo: campo 54 (ActionGeo_CountryCode) == 'PA'
  - pa_any_geo: alguno de 38/46/54 (Actor1Geo/Actor2Geo/ActionGeo) == 'PA'
  - pa_actor: alguno de 8/18 (Actor1CountryCode/Actor2CountryCode) == 'PRY'
    (los codigos de actor usan ISO alfa-3, no FIPS: en la muestra verificada
    Actor1Code=PRY, Actor1Name=PARAGUAY, Actor1CountryCode=PRY).
  - text_paraguay: la linea contiene 'paraguay' (insensible a mayusculas)
Salidas: manifest-gdelt-30d.csv (por slot) y agregacion-diaria.csv (por dia).
"""
import csv, hashlib, os, zipfile
from concurrent.futures import ProcessPoolExecutor

D = os.path.expanduser("~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/gdelt-bulk")

def count_zip(path):
    slot = os.path.basename(path)[:14]
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    size = os.path.getsize(path)
    try:
        with zipfile.ZipFile(path) as z:
            name = z.namelist()[0]
            data = z.read(name)
    except Exception as e:
        return {"slot": slot, "bytes": size, "sha256": h.hexdigest(),
                "rows_total": 0, "rows_pa_actiongeo": 0, "rows_pa_any_geo": 0,
                "rows_pa_actor": 0, "rows_text_paraguay": 0, "status": f"zip_error: {e}"}
    total = pa_ag = pa_geo = pa_actor = txt = 0
    for line in data.split(b"\n"):
        if not line.strip():
            continue
        total += 1
        f = line.split(b"\t")
        if len(f) >= 54:
            if f[53] == b"PA":
                pa_ag += 1
            if f[37] == b"PA" or f[45] == b"PA" or f[53] == b"PA":
                pa_geo += 1
        if len(f) >= 18:
            if f[7] == b"PRY" or f[17] == b"PRY":
                pa_actor += 1
        if b"paraguay" in line.lower():
            txt += 1
    return {"slot": slot, "bytes": size, "sha256": h.hexdigest(),
            "rows_total": total, "rows_pa_actiongeo": pa_ag, "rows_pa_any_geo": pa_geo,
            "rows_pa_actor": pa_actor, "rows_text_paraguay": txt, "status": "ok"}

def main():
    zips = sorted(p for p in os.listdir(D) if p.endswith(".export.CSV.zip"))
    print(f"zips a contar: {len(zips)}", flush=True)
    with ProcessPoolExecutor(max_workers=4) as ex:
        rows = list(ex.map(count_zip, [os.path.join(D, z) for z in zips]))
    rows.sort(key=lambda r: r["slot"])
    man = os.path.join(D, "manifest-gdelt-30d.csv")
    with open(man, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["slot", "bytes", "sha256", "rows_total",
                                          "rows_pa_actiongeo", "rows_pa_any_geo",
                                          "rows_pa_actor", "rows_text_paraguay", "status"])
        w.writeheader()
        w.writerows(rows)
    days = {}
    for r in rows:
        d = r["slot"][:8]
        a = days.setdefault(d, {"slots": 0, "s_ag": 0, "s_geo": 0, "s_actor": 0, "s_txt": 0,
                                "rows_total": 0, "r_ag": 0, "r_geo": 0, "r_actor": 0, "r_txt": 0})
        a["slots"] += 1
        a["rows_total"] += r["rows_total"]
        a["r_ag"] += r["rows_pa_actiongeo"]
        a["r_geo"] += r["rows_pa_any_geo"]
        a["r_actor"] += r["rows_pa_actor"]
        a["r_txt"] += r["rows_text_paraguay"]
        if r["rows_pa_actiongeo"] > 0:
            a["s_ag"] += 1
        if r["rows_pa_any_geo"] > 0:
            a["s_geo"] += 1
        if r["rows_pa_actor"] > 0:
            a["s_actor"] += 1
        if r["rows_text_paraguay"] > 0:
            a["s_txt"] += 1
    agg = os.path.join(D, "agregacion-diaria.csv")
    with open(agg, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["fecha_utc", "slots_revisados",
                                          "slots_pa_actiongeo_gt0", "slots_pa_any_geo_gt0",
                                          "slots_pa_actor_gt0", "slots_text_paraguay_gt0",
                                          "filas_totales", "filas_pa_actiongeo",
                                          "filas_pa_any_geo", "filas_pa_actor", "filas_text_paraguay"])
        w.writeheader()
        for d in sorted(days):
            a = days[d]
            w.writerow({"fecha_utc": d, "slots_revisados": a["slots"],
                        "slots_pa_actiongeo_gt0": a["s_ag"], "slots_pa_any_geo_gt0": a["s_geo"],
                        "slots_pa_actor_gt0": a["s_actor"], "slots_text_paraguay_gt0": a["s_txt"],
                        "filas_totales": a["rows_total"], "filas_pa_actiongeo": a["r_ag"],
                        "filas_pa_any_geo": a["r_geo"], "filas_pa_actor": a["r_actor"],
                        "filas_text_paraguay": a["r_txt"]})
    print(f"TERMINADO slots={len(rows)} "
          f"slots_pa_actiongeo_gt0={sum(1 for r in rows if r['rows_pa_actiongeo'] > 0)} "
          f"slots_pa_any_geo_gt0={sum(1 for r in rows if r['rows_pa_any_geo'] > 0)} "
          f"slots_pa_actor_gt0={sum(1 for r in rows if r['rows_pa_actor'] > 0)} "
          f"slots_text_paraguay_gt0={sum(1 for r in rows if r['rows_text_paraguay'] > 0)} "
          f"filas_totales={sum(r['rows_total'] for r in rows)}", flush=True)
    for d in sorted(days):
        a = days[d]
        print(f"  {d}: slots {a['slots']} ag={a['s_ag']} geo={a['s_geo']} actor={a['s_actor']} txt={a['s_txt']} "
              f"filas_py_ag={a['r_ag']} filas_txt={a['r_txt']}", flush=True)

if __name__ == "__main__":
    main()
