#!/usr/bin/env python3
"""Cuenta Paraguay por slot en los zips export GDELT descargados.
Criterio principal: campo 54 (1-indexado) ActionGeo_CountryCode == 'PY'.
Criterio secundario: alguno de los campos 38/46/54 (Actor1Geo/Actor2Geo/ActionGeo CountryCode) == 'PY'.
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
                "rows_total": 0, "rows_py_actiongeo": 0, "rows_py_any": 0, "status": f"zip_error: {e}"}
    total = py_ag = py_any = 0
    for line in data.split(b"\n"):
        if not line.strip():
            continue
        total += 1
        f = line.split(b"\t")
        if len(f) >= 54:
            if f[53] == b"PY":
                py_ag += 1
            if f[37] == b"PY" or f[45] == b"PY" or f[53] == b"PY":
                py_any += 1
    return {"slot": slot, "bytes": size, "sha256": h.hexdigest(),
            "rows_total": total, "rows_py_actiongeo": py_ag, "rows_py_any": py_any, "status": "ok"}

def main():
    zips = sorted(p for p in os.listdir(D) if p.endswith(".export.CSV.zip"))
    print(f"zips a contar: {len(zips)}", flush=True)
    with ProcessPoolExecutor(max_workers=4) as ex:
        rows = list(ex.map(count_zip, [os.path.join(D, z) for z in zips]))
    rows.sort(key=lambda r: r["slot"])
    man = os.path.join(D, "manifest-gdelt-30d.csv")
    with open(man, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["slot", "bytes", "sha256", "rows_total",
                                          "rows_py_actiongeo", "rows_py_any", "status"])
        w.writeheader()
        w.writerows(rows)
    # Agregacion por dia (fecha UTC del slot)
    days = {}
    for r in rows:
        d = r["slot"][:8]
        a = days.setdefault(d, {"slots": 0, "slots_py_ag": 0, "slots_py_any": 0,
                                "rows_total": 0, "rows_py_ag": 0, "rows_py_any": 0})
        a["slots"] += 1
        a["rows_total"] += r["rows_total"]
        a["rows_py_ag"] += r["rows_py_actiongeo"]
        a["rows_py_any"] += r["rows_py_any"]
        if r["rows_py_actiongeo"] > 0:
            a["slots_py_ag"] += 1
        if r["rows_py_any"] > 0:
            a["slots_py_any"] += 1
    agg = os.path.join(D, "agregacion-diaria.csv")
    with open(agg, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["fecha_utc", "slots_revisados", "slots_py_actiongeo_gt0",
                                          "slots_py_any_gt0", "filas_totales", "filas_py_actiongeo", "filas_py_any"])
        w.writeheader()
        for d in sorted(days):
            a = days[d]
            w.writerow({"fecha_utc": d, "slots_revisados": a["slots"],
                        "slots_py_actiongeo_gt0": a["slots_py_ag"],
                        "slots_py_any_gt0": a["slots_py_any"],
                        "filas_totales": a["rows_total"],
                        "filas_py_actiongeo": a["rows_py_ag"],
                        "filas_py_any": a["rows_py_any"]})
    tot_slots = len(rows)
    tot_py_ag = sum(1 for r in rows if r["rows_py_actiongeo"] > 0)
    tot_py_any = sum(1 for r in rows if r["rows_py_any"] > 0)
    tot_rows = sum(r["rows_total"] for r in rows)
    print(f"TERMINADO slots={tot_slots} slots_py_actiongeo_gt0={tot_py_ag} "
          f"slots_py_any_gt0={tot_py_any} filas_totales={tot_rows}", flush=True)
    print("dias con cobertura PY (actiongeo):", flush=True)
    for d in sorted(days):
        if days[d]["slots_py_ag"] > 0:
            print(f"  {d}: {days[d]['slots_py_ag']}/{days[d]['slots']} slots, "
                  f"{days[d]['rows_py_ag']} filas PY", flush=True)

if __name__ == "__main__":
    main()
