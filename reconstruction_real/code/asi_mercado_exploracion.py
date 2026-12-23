"""Exploración que fijó la definición de «evento» del ASI de mercado (Delta).

EXPLORATORIO: solo mide cómo se comporta el índice (dispersión, relación entre
sus partes, estabilidad entre ventanas). No calcula ni mira rendimientos
posteriores a cada ventana. Historia hasta 2025-12-31. El ASI no se exploró en
2026-01-01 → 2026-08-30, pero no es una ventana limpia: los datos ya estaban
versionados, Delta leyó parte el 2026-07-08 (el día en que se eligió la lista de
altcoins) y el backcast de cripto la usó. Sirve como prueba retrospectiva; la
confirmatoria usará solo datos posteriores al sello del preregistro.

Datos reales: data/binance_cierres_diarios.csv.gz (10 altcoins contra BTC),
ventanas de 90 días sin traslape.

    python reconstruction_real/code/asi_mercado_exploracion.py
"""
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "delta"))

from asi_market import ASI_WINDOW, BETA_WINDOW, compute_asi  # noqa: E402
from demo_delta import load_binance  # noqa: E402

SOMBRAS = ["ETH", "XRP", "BNB", "SOL", "DOGE", "ADA", "TRX", "LINK", "AVAX", "DOT"]
SALIDA = RAIZ / "reconstruction_real" / "data" / "asi_mercado_exploracion.csv"


def main():
    precios = load_binance(["BTC"] + SOMBRAS)
    filas = []
    for s in SOMBRAS:
        n = len(precios[s])
        # Rendimientos utilizables: quitan el primer día y el calentamiento de β.
        for k in range((n - 1 - BETA_WINDOW) // ASI_WINDOW):
            fin = 1 + BETA_WINDOW + ASI_WINDOW * (k + 1)
            r = compute_asi(precios["BTC"], precios[s].iloc[:fin])
            if r is not None:
                filas.append({"sombra": s, "ventana": k, **r.__dict__})
    t = pd.DataFrame(filas)
    t.to_csv(SALIDA, index=False)
    print(f"ventanas {len(t)} · eventos por ventana: mediana {t.n_events.median():.0f}, mínimo {t.n_events.min()}")
    print(t[["asi", "delta_h", "alpha", "f", "one_minus_r2"]].describe().T[["mean", "std", "min", "50%", "max"]].round(3))
    print("\nSpearman del ASI con sus partes y con la línea base:")
    for c in ("alpha", "delta_h", "f", "one_minus_r2"):
        print(f"  {c:13s} {t.asi.corr(t[c], 'spearman'):+.2f}")
    print("\nEstabilidad (Spearman entre una ventana y la siguiente de la misma sombra):")
    for c in ("asi", "alpha", "one_minus_r2"):
        print(f"  {c:13s} {t[c].corr(t.groupby('sombra')[c].shift(-1), 'spearman'):+.2f}")
    print(f"\n{SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
