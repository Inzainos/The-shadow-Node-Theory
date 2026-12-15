#!/usr/bin/env python3
"""Calibración del umbral α* de H-bt1 por dominio (adenda 1c al preregistro b(t)).

Es calibración del método, no dato ni resultado; está fuera de claims.

Para cada dominio de prueba se simula el nulo de H-bt1: ley de potencia
constante más ruido AR(1). La simulación reproduce lo siguiente de los nodos
reales, tomado solo de su disponibilidad (celdas vacías o llenas, como el modo
`estructura`):
- los nodos con al menos 3 ventanas posibles;
- el largo de cada serie, desde su primer periodo con dato hasta el final del
  calendario;
- el patrón de huecos.

Ventanas, `d`, bootstrap de bloques (2000 réplicas) y `p` del dominio salen de
las mismas funciones de `bt_prueba.py` que usa la corrida. No se convierte
ningún valor de los dominios de prueba: `Celda.valor()` y `Suma.valor()` se
sustituyen por un guardia que aborta.

- **α* del dominio:** el mayor α de la rejilla {0.0005, 0.0010, …, 0.0500}
  con rechazo ≤ 5 % en el peor φ de {0.3, 0.5, 0.8}. Nunca supera 0.05.
- **Potencia (declarativa):** con α* y con 0.05, bajo un exponente local que
  cae linealmente de 1.0 a 0.5 entre el primer y el último dato, con ruido AR(1)
  φ = 0.5 y σ ∈ {0.05, 0.1, 0.2, 0.4}.
- **Sensibilidad al nacimiento (declarativa, no cambia α*):** el nacimiento
  real exige valores (acumulado ≥ 100, o primer valor > 0) y puede ser
  posterior al primer periodo con dato. En los dominios 1–5 se quita el primer
  25 % y 50 % del tramo con datos y se mide el rechazo con φ = 0.8.

Bajo el nulo, `d` y sus réplicas son lineales en el ruido. El ajuste de
potencia se anula en ventanas y residuos, así que la `p` no depende de `a`,
`b` ni σ, solo de φ y del patrón de datos. Se usa a = 1, b = 1.3, σ = 1.

Uso:
  python reconstruction_real/code/bt_calibracion_alfa.py --salida DIR [--sim N] [--procesos K]
"""
import argparse
import csv
import json
import logging
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bt_prueba as bt  # noqa: E402

SEMILLA_CAL = 20261214
PHIS = (0.3, 0.5, 0.8)
RECHAZO_MAX = 0.05
REJILLA = np.round(np.arange(1, 101) * 0.0005, 4)  # 0.0005 … 0.0500
SIM_NULO = 2000           # dominios simulados por (dominio, φ)
SIM_POTENCIA = 200        # dominios simulados por (dominio, σ)
SIGMAS_POTENCIA = (0.05, 0.1, 0.2, 0.4)
PHI_POTENCIA = 0.5
RECORTES = (0.25, 0.5)    # sensibilidad: fracción inicial que se quita
PHI_SENS = 0.8
DOMINIOS_SENS = (1, 2, 3, 4, 5)  # en los de PIB el primer dato es el nacimiento
B0, DELTA = 1.0, 0.5      # alternativa: b local de 1.0 a 0.5

log = logging.getLogger("bt_calibracion_alfa")


class _ValorProhibido(RuntimeError):
    pass


def _prohibido(self):
    raise _ValorProhibido("la calibración no puede leer valores de los dominios de prueba")


def disenios_del_dominio(clave, tipo, recorte=0.0):
    """Diseño (t, pos, ks, W) de cada nodo apto, solo con disponibilidad.
    `recorte` quita esa fracción inicial de la serie (sensibilidad)."""
    bt.Celda.valor = _prohibido
    bt.Suma.valor = _prohibido
    bt.verificar_entradas(bt.ENTRADAS_DOMINIO[clave])
    nodos, _ = bt.LECTORES[clave]()
    cal = bt.calendario(clave, tipo, nodos)
    out = []
    for cod in sorted(nodos):
        disp = bt.disponibilidad(nodos[cod], cal)
        if not any(disp):
            continue
        mascara = np.array(disp[disp.index(True):], dtype=bool)
        tramo = int(np.nonzero(mascara)[0][-1]) + 1  # hasta el último periodo con dato
        mascara = mascara[int(recorte * tramo):]
        t = np.arange(1, mascara.size + 1, dtype=float)
        plantilla = np.where(mascara, 0.0, np.nan)
        pos, ks, W = bt.disenio(t, plantilla, tipo)
        if ks.size >= bt.MIN_VENTANAS:
            out.append((cod, t, mascara, pos, ks, W))
    return out


def _ar1(rng, n, phi, sigma):
    e = np.empty(n)
    e[0] = rng.normal(0.0, sigma / np.sqrt(1.0 - phi ** 2))
    z = rng.normal(0.0, sigma, n)
    for i in range(1, n):
        e[i] = phi * e[i - 1] + z[i]
    return e


def p_simulada(rng, disenios, phi, sigma, alternativa):
    d_obs, d_rep = [], []
    for _, t, mascara, pos, ks, W in disenios:
        lt = np.log(t)
        if alternativa:
            n = int(np.nonzero(mascara)[0][-1]) + 1
            base = B0 * lt - DELTA / (n - 1) * (t - 1.0 - lt)
        else:
            base = 1.0 + 1.3 * lt
        logy = np.where(mascara, base + _ar1(rng, t.size, phi, sigma), np.nan)
        _, _, d, _, _, _, _, d_star = bt.d_y_nulo(rng, t, logy, pos, ks, W, bt.REPLICAS)
        d_obs.append(d)
        d_rep.append(d_star)
    return bt.p_dominio(d_obs, d_rep)[1]


def _tarea(arg):
    num, clave, tipo, modo, param, sims = arg
    disenios = disenios_del_dominio(clave, tipo, param if modo == "recorte" else 0.0)
    rng = np.random.default_rng([SEMILLA_CAL, num, {"nulo": 0, "potencia": 1, "recorte": 2}[modo],
                                 int(round(param * 1000))])
    if modo == "nulo":
        ps = [p_simulada(rng, disenios, param, 1.0, False) for _ in range(sims)]
    elif modo == "recorte":
        ps = [p_simulada(rng, disenios, PHI_SENS, 1.0, False) for _ in range(sims)]
    else:
        ps = [p_simulada(rng, disenios, PHI_POTENCIA, param, True) for _ in range(sims)]
    largos = [int(m.sum()) for _, _, m, _, _, _ in disenios]
    if not disenios:
        ps, largos = [float("nan")], [0]
    return num, clave, modo, param, np.array(ps), len(disenios), largos


def alfa_estrella(ps_por_phi):
    ok = [a for a in REJILLA if max(float(np.mean(ps < a)) for ps in ps_por_phi.values()) <= RECHAZO_MAX]
    return float(max(ok)) if ok else float("nan")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--salida", required=True)
    ap.add_argument("--sim", type=int, default=SIM_NULO)
    ap.add_argument("--sim-potencia", type=int, default=SIM_POTENCIA)
    ap.add_argument("--procesos", type=int, default=4)
    args = ap.parse_args(argv)
    os.makedirs(args.salida, exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-7s | %(message)s",
                        handlers=[logging.StreamHandler(),
                                  logging.FileHandler(os.path.join(args.salida, "calibracion_log.txt"),
                                                      mode="w", encoding="utf-8")])
    log.info("bt_prueba.py sha256 %s", bt.sha256(bt.__file__))
    log.info("bt_calibracion_alfa.py sha256 %s", bt.sha256(os.path.abspath(__file__)))
    log.info("semilla %d; sim nulo %d por φ; sim potencia %d por σ; réplicas bootstrap %d",
             SEMILLA_CAL, args.sim, args.sim_potencia, bt.REPLICAS)
    tareas = [(num, c, tipo, "nulo", phi, args.sim) for num, c, _, tipo in bt.DOMINIOS for phi in PHIS]
    t0 = time.time()
    with Pool(args.procesos) as pool:
        nulo = pool.map(_tarea, tareas, chunksize=1)
    log.info("nulo listo en %.0f s", time.time() - t0)

    filas, alfas, info = [], {}, {}
    for num, clave, _, tipo in bt.DOMINIOS:
        ps_phi = {r[3]: r[4] for r in nulo if r[1] == clave}
        r0 = [r for r in nulo if r[1] == clave][0]
        alfas[clave] = alfa_estrella(ps_phi)
        largos = r0[6]
        info[clave] = {"nodos_simulados": r0[5], "largo_mediano": float(np.median(largos)),
                       "largo_min": int(min(largos)), "largo_max": int(max(largos))}
        for phi, ps in ps_phi.items():
            filas.append({"num": num, "dominio": clave, "tipo": tipo, "phi": phi,
                          "nodos_simulados": r0[5], "sim": ps.size,
                          "rechazo_005": float(np.mean(ps < 0.05)),
                          "rechazo_alfa_estrella": float(np.mean(ps < alfas[clave])),
                          "alfa_estrella": alfas[clave]})
        log.info("%s: %d nodos, largo mediano %.0f; rechazo a 0.05 por φ %s; α* = %.4f",
                 clave, r0[5], info[clave]["largo_mediano"],
                 {phi: round(float(np.mean(ps < 0.05)), 3) for phi, ps in ps_phi.items()}, alfas[clave])

    tareas = [(num, c, tipo, "potencia", s, args.sim_potencia)
              for num, c, _, tipo in bt.DOMINIOS for s in SIGMAS_POTENCIA]
    t0 = time.time()
    with Pool(args.procesos) as pool:
        pot = pool.map(_tarea, tareas, chunksize=1)
    log.info("potencia lista en %.0f s", time.time() - t0)
    filas_pot = []
    for num, clave, _, ps_sigma, ps, _, _ in pot:
        filas_pot.append({"num": num, "dominio": clave, "sigma": ps_sigma, "phi": PHI_POTENCIA,
                          "sim": ps.size, "potencia_005": float(np.mean(ps < 0.05)),
                          "potencia_alfa_estrella": float(np.mean(ps < alfas[clave])),
                          "alfa_estrella": alfas[clave]})

    tareas = [(num, c, tipo, "recorte", q, args.sim)
              for num, c, _, tipo in bt.DOMINIOS if num in DOMINIOS_SENS for q in RECORTES]
    with Pool(args.procesos) as pool:
        sens = pool.map(_tarea, tareas, chunksize=1)
    filas_sens = [{"num": num, "dominio": clave, "recorte": q, "phi": PHI_SENS, "nodos_simulados": nn,
                   "largo_mediano": float(np.median(largos)), "sim": ps.size,
                   "rechazo_005": float(np.mean(ps < 0.05)) if nn else "",
                   "rechazo_alfa_estrella": float(np.mean(ps < alfas[clave])) if nn else "",
                   "alfa_estrella": alfas[clave]}
                  for num, clave, _, q, ps, nn, largos in sens]
    log.info("sensibilidad al nacimiento lista")

    for nombre, fs in (("rechazo_nulo.csv", filas), ("potencia.csv", filas_pot),
                       ("sensibilidad_nacimiento.csv", filas_sens)):
        with open(os.path.join(args.salida, nombre), "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(fs[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(fs)
    res = {"aviso": "calibración del método; no es dato ni resultado", "semilla": SEMILLA_CAL,
           "phis": list(PHIS), "rechazo_max": RECHAZO_MAX, "sim_nulo": args.sim,
           "sim_potencia": args.sim_potencia, "replicas_bootstrap": bt.REPLICAS,
           "alfa_estrella": alfas, "nodos": info, "valores_leidos": 0}
    with open(os.path.join(args.salida, "alfa_estrella.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps(alfas, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
