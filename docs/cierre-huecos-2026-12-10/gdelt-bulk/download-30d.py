#!/usr/bin/env python3
"""Descarga bulk GDELT 2.0 export (solo .export.CSV.zip) por slot de 15 min.
Ventana: 30 dias hacia atras desde END (ultimo slot de lastupdate.txt).
Verifica: HTTP 200, tamano > 1000 B y magic bytes ZIP (PK\\x03\\x04).
Reintentos: 3 por slot. Paralelismo: 16 hilos.
Log: download-log.jsonl (una linea por slot con estado final).
"""
import json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

OUT = os.path.expanduser("~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/gdelt-bulk")
END = datetime(2026, 12, 10, 10, 15, tzinfo=timezone.utc)
DAYS = 30
WORKERS = 16
MAX_ATTEMPTS = 3
TIMEOUT = 60
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) GDELT-bulk-recovery/1.0"}

os.makedirs(OUT, exist_ok=True)

def slots(end, days):
    start = end - timedelta(days=days)
    cur = start
    out = []
    while cur <= end:
        out.append(cur.strftime("%Y%m%d%H%M%S"))
        cur += timedelta(minutes=15)
    return out

def fetch_one(ts):
    name = f"{ts}.export.CSV.zip"
    url = f"https://data.gdeltproject.org/gdeltv2/{name}"
    path = os.path.join(OUT, name)
    # Ya descargado y valido: saltar
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        with open(path, "rb") as f:
            if f.read(4) == b"PK\x03\x04":
                return {"slot": ts, "status": "ya_estaba", "bytes": os.path.getsize(path), "attempts": 0}
    last_err = None
    for att in range(1, MAX_ATTEMPTS + 1):
        try:
            req = Request(url, headers=UA)
            with urlopen(req, timeout=TIMEOUT) as r:
                data = r.read()
            if len(data) > 1000 and data[:4] == b"PK\x03\x04":
                with open(path, "wb") as f:
                    f.write(data)
                return {"slot": ts, "status": "ok", "bytes": len(data), "attempts": att}
            last_err = f"bad_content len={len(data)}"
        except HTTPError as e:
            last_err = f"HTTP {e.code}"
            if e.code == 404:
                break
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
        time.sleep(2 * att)
    return {"slot": ts, "status": "no_obtenido", "bytes": 0, "attempts": MAX_ATTEMPTS, "error": last_err}

def main():
    all_slots = slots(END, DAYS)
    print(f"slots a descargar: {len(all_slots)}  ventana {all_slots[0]} .. {all_slots[-1]}", flush=True)
    t0 = time.time()
    results = []
    log_path = os.path.join(OUT, "download-log.jsonl")
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        for i, res in enumerate(ex.map(fetch_one, all_slots)):
            results.append(res)
            if (i + 1) % 200 == 0:
                ok = sum(1 for r in results if r["status"] in ("ok", "ya_estaba"))
                fail = sum(1 for r in results if r["status"] == "no_obtenido")
                print(f"  {i+1}/{len(all_slots)} ok={ok} fail={fail} elapsed={time.time()-t0:.0f}s", flush=True)
    with open(log_path, "w") as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
    ok = sum(1 for r in results if r["status"] in ("ok", "ya_estaba"))
    fail = [r for r in results if r["status"] == "no_obtenido"]
    total_bytes = sum(r["bytes"] for r in results)
    print(f"TERMINADO ok={ok} no_obtenido={len(fail)} bytes={total_bytes} elapsed={time.time()-t0:.0f}s", flush=True)
    for r in fail[:50]:
        print("  FAIL", r, flush=True)

if __name__ == "__main__":
    main()
