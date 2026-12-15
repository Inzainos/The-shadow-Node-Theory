#!/usr/bin/env python3
"""Simulación de calibración del método b(t). NO es dato ni resultado.

Usa series construidas (ley de potencia más ruido) para ver cómo se comporta
la maquinaria de `bt_prueba.py`:
1. Comprobaciones de método:
   - `d = 0` en una ley de potencia exacta;
   - `d < 0` si el exponente local decae.
2. Tasa de rechazo del nulo de bloques (H-bt1 por dominio) cuando no hay
   decaimiento: series de ley de potencia con ruido AR(1).

No lee ningún archivo de datos. Está fuera de claims y de resultados. El
documento que la acompaña es `docs/SIMULACION_CALIBRACION_BT_2026-12-14.md`.

Uso: python reconstruction_real/code/bt_calibracion_simulada.py
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bt_prueba as bt  # noqa: E402

SEMILLA_SIM = 20261214
DOMINIOS_SIM = 200
NODOS_POR_DOMINIO = 15
REPLICAS_SIM = 400
ESCENARIOS = [  # (tipo, puntos por nodo, phi del AR(1), desviación del ruido)
    ("semanal", 60, 0.5, 0.10),
    ("semanal", 60, 0.0, 0.10),
    ("anual", 22, 0.5, 0.05),  # largo de PIB Brasil (2002–2023)
    ("anual", 30, 0.5, 0.05),  # cerca de BEA e internet
    ("anual", 60, 0.5, 0.05),  # cerca de móvil
    ("anual", 30, 0.0, 0.05),
]


def comprobaciones_de_metodo():
    t = np.arange(1, 41, dtype=float)
    d_potencia, _ = bt.d_de(t, 0.3 + 1.7 * np.log(t), "semanal")
    d_decae, _ = bt.d_de(t, 3.0 * np.log(t) - 0.03 * t * np.log(t), "semanal")
    return {"d_ley_de_potencia_exacta": d_potencia, "d_exponente_que_decae": d_decae}


def tasa_de_rechazo(rng, tipo, n, phi, sd):
    ps = []
    t = np.arange(1, n + 1, dtype=float)
    for _ in range(DOMINIOS_SIM):
        d_obs, d_rep = [], []
        for _ in range(NODOS_POR_DOMINIO):
            e = np.zeros(n)
            for i in range(1, n):
                e[i] = phi * e[i - 1] + rng.normal(0.0, sd)
            logy = 1.0 + 1.3 * np.log(t) + e
            pos, ks, W = bt.disenio(t, logy, tipo)
            y = logy[pos]
            c = bt.pesos_pendiente(ks)
            _, _, res = bt.ajuste_completo(t, logy)
            idx, _ = bt.bloques(rng, y.size, REPLICAS_SIM)
            wd = c @ W
            d_obs.append(float(c @ (W @ y)))
            d_rep.append(wd @ (y - res) + res[idx] @ wd)
        med_rep = np.median(np.vstack(d_rep), axis=0)
        ps.append(float(np.mean(med_rep <= np.median(d_obs))))
    ps = np.array(ps)
    return {"tipo": tipo, "puntos": n, "phi": phi, "sd": sd,
            "frac_p_menor_0.05": float(np.mean(ps < 0.05)),
            "frac_p_menor_0.10": float(np.mean(ps < 0.10)),
            "media_p": float(ps.mean())}


def main():
    rng = np.random.default_rng(SEMILLA_SIM)
    out = {"aviso": "simulación de calibración del método; no es dato ni resultado",
           "semilla": SEMILLA_SIM, "dominios": DOMINIOS_SIM, "nodos_por_dominio": NODOS_POR_DOMINIO,
           "replicas": REPLICAS_SIM, "metodo": comprobaciones_de_metodo(),
           "calibracion": [tasa_de_rechazo(rng, *e) for e in ESCENARIOS]}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
