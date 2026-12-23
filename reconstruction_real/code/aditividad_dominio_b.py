#!/usr/bin/env python3
"""¿Cuánta información propia del par contiene b en el dominio B?

En MCO, la pendiente de log(hub/nodo) contra log t es la pendiente de log hub
menos la de log nodo cuando las dos series usan los mismos años. El script lo
comprueba en los 446 pares y mide cuántos números de país bastan para
reproducir los 446 b.

    python reconstruction_real/code/aditividad_dominio_b.py
"""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "reconstruction_real" / "data"


def pendiente(y):
    """Pendiente de y contra log t, t = 1..n (receta de expand_B_massive.calc)."""
    return float(np.polyfit(np.log(np.arange(1, len(y) + 1)), y, 1)[0])


def pares():
    m = pd.read_csv(RAIZ / "data" / "maddison_mpd2020.csv")
    series = {k: g.set_index("Year")["GDP per capita"].dropna() for k, g in m.groupby("Entity")}
    c = pd.read_csv(RAIZ / "reconstruction_real" / "data" / "snt_corpus_REAL_v6.csv")
    filas = []
    for r in c[c["dominio"] == "B"].itertuples():
        hub, nodo = re.match(r"(.+?)→(.+?) \d{4}-\d{4}", r.descripcion).groups()
        h, n = series[hub].loc[1900:2018], series[nodo].loc[1900:2018]
        anios = sorted(set(h.index) & set(n.index))
        lh, ln = np.log(h.loc[anios].to_numpy()), np.log(n.loc[anios].to_numpy())
        filas.append({"id": r.id, "hub": hub, "nodo": nodo, "year_min": anios[0], "n": len(anios),
                      "b_corpus": r.b, "b_par": pendiente(lh - ln),
                      "b_hub": pendiente(lh), "b_nodo": pendiente(ln)})
    return pd.DataFrame(filas)


def resumen(d):
    paises = sorted(set(d["hub"]) | set(d["nodo"]))
    col = {p: i for i, p in enumerate(paises)}
    x = np.zeros((len(d), len(paises)))
    for i, r in enumerate(d.itertuples()):
        x[i, col[r.hub]] += 1
        x[i, col[r.nodo]] -= 1
    y = d["b_par"].to_numpy()
    res = y - x @ np.linalg.lstsq(x, y, rcond=None)[0]
    return {"pares": len(d), "paises": len(paises), "rango": int(np.linalg.matrix_rank(x)),
            "max_dif_corpus": float((d["b_corpus"] - d["b_par"]).abs().max()),
            "max_dif_identidad": float((d["b_par"] - (d["b_hub"] - d["b_nodo"])).abs().max()),
            "r2_un_numero_por_pais": float(1 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum())}


def main():
    d = pares()
    d.round(6).to_csv(SALIDA / "aditividad_dominio_b.csv", index=False)
    print(json.dumps(resumen(d), indent=2))


if __name__ == "__main__":
    main()
