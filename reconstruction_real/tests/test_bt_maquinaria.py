#!/usr/bin/env python3
"""Aritmética de bt_prueba con series construidas (preregistro b(t), adenda 1 §5).

Estas series no son datos ni sostienen ningún claim. Sirven para comprobar,
antes de sellar el script, que las ventanas, `d`, el bootstrap, la prueba de
signos y el clasificador hacen lo que dice el preregistro, y que el modo
`correr` llega al final sin leer ningún archivo de los dominios de prueba
(los lectores se sustituyen por dominios construidos aquí).
"""
import json
import math
import os
import sys

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import bt_prueba as bt  # noqa: E402


def test_ventanas_completas_y_minimo_de_puntos():
    t = np.arange(1, 21, dtype=float)
    logy = np.log(t)
    pos, ks, W = bt.disenio(t, logy, "semanal")  # ancho 9, paso 4: [0,9) [4,13) [8,17)
    assert list(ks) == [0, 1, 2]
    logy[[4, 5, 6]] = np.nan  # la ventana 0 queda con 6 < 7 puntos; la 1 también
    pos, ks, W = bt.disenio(t, logy, "semanal")
    assert list(ks) == [2]


def test_d_es_cero_en_una_ley_de_potencia_y_negativo_si_b_decae():
    t = np.arange(1, 41, dtype=float)
    d0, n0 = bt.d_de(t, 0.3 + 1.7 * np.log(t), "semanal")
    assert n0 == 8 and abs(d0) < 1e-10
    d1, _ = bt.d_de(t, 3.0 * np.log(t) - 0.03 * t * np.log(t), "semanal")
    assert d1 < 0


def test_b_k_es_la_pendiente_ols_de_la_ventana():
    t = np.arange(1, 31, dtype=float)
    logy = np.sqrt(t)
    pos, ks, W = bt.disenio(t, logy, "semanal")
    b = W @ logy[pos]
    for k, bk in zip(ks, b):
        lo = int(k) * 4
        sel = slice(lo, lo + 9)
        assert bk == pytest.approx(np.polyfit(np.log(t[sel]), logy[sel], 1)[0])


def test_bloques_moviles():
    idx, L = bt.bloques(np.random.default_rng(1), 27, 5)
    assert L == 3 and idx.shape == (5, 27)
    for fila in idx:
        for j in range(0, 27, L):  # cada bloque son L índices consecutivos
            assert list(np.diff(fila[j:j + L])) == [1] * (L - 1)


def test_prueba_de_signos_exacta():
    assert bt.prueba_signos([-1, -2, -3]) == (3, 3, 1 / 8)
    n, k, p = bt.prueba_signos([-1, 0, 1, -1])
    assert (n, k) == (3, 2) and p == pytest.approx(4 / 8)


def test_centroide_empate_al_dominio_de_menor_numero():
    x = np.array([0.0, 2.0, 1.0, 4.0])
    etq = np.array(["a", "a", "b", "b"], dtype=object)
    # nodo 4 (b, x=4): centroide a = 1, centroide b sin él = 1 -> empate -> «a»
    assert list(bt.loo_centroide(x, etq, ["a", "b"])) == ["a", "b", "a", "a"]
    # una clase que queda vacía al sacar el nodo no compite
    assert bt.loo_centroide(np.array([1.0, 0.0, 2.0]), np.array(["x", "a", "b"], dtype=object),
                            ["a", "b", "x"])[0] == "a"


def test_celda_no_numerica_es_faltante():
    bt.Celda.no_numericas = 0
    assert math.isnan(bt.Celda("n/d").valor()) and bt.Celda.no_numericas == 1
    assert bt.Celda("1,250").valor() == 1250.0


# ------------------------------------------------- corrida de punta a punta

def _nodo(nombre, celdas, acumulado=False):
    n = {"nombre": nombre, "celdas": {p: bt.Celda(v) for p, v in celdas.items()}}
    if acumulado:
        n["acumulado"] = True
    return n


def _dominios_construidos():
    cal_s = bt.calendario_iso((2020, 1), (2020, 40))
    cal_a = list(range(1990, 2030))
    t = np.arange(1, 41, dtype=float)

    def txt(v):
        return "%.6f" % v

    semanal = {
        "P": _nodo("potencia", {p: txt(200 * t[i] ** 1.5) for i, p in enumerate(cal_s)}),
        "D": _nodo("decae", {p: txt(150 * math.exp(3 * math.log(t[i]) - 0.03 * t[i] * math.log(t[i])))
                             for i, p in enumerate(cal_s)}),
        "V": _nodo("vacío", {p: "" for p in cal_s}),
    }
    semanal["D"]["celdas"][cal_s[20]] = bt.Celda("n/d")
    acum = {
        "A": _nodo("acumulado", {p: txt(100 * t[i] ** 2.2) for i, p in enumerate(cal_s) if i != 7},
                   acumulado=True),
        "B": _nodo("acumulado 2", {p: txt(120 * t[i] ** 2.0) for i, p in enumerate(cal_s)},
                   acumulado=True),
    }
    anual = {
        "X": _nodo("x", {a: txt(5 * t[i] ** 0.8) for i, a in enumerate(cal_a)}),
        "Y": _nodo("y", {a: txt(7 * t[i] ** 1.1) for i, a in enumerate(cal_a)}),
    }
    return {"s": (semanal, {"Z": "agregado"}), "c": (acum, {}), "a": (anual, {})}


@pytest.fixture
def construidos(monkeypatch):
    doms = _dominios_construidos()
    monkeypatch.setattr(bt, "DOMINIOS", [(1, "s", "s", "semanal"), (2, "c", "c", "semanal"),
                                         (3, "a", "a", "anual")])
    monkeypatch.setattr(bt, "PERIODO_SEMANAL", {"s": ((2020, 1), (2020, 40)),
                                                "c": ((2020, 1), (2020, 40))})
    monkeypatch.setattr(bt, "LECTORES", {k: (lambda v=v: v) for k, v in doms.items()})
    monkeypatch.setattr(bt, "ENTRADAS_DOMINIO", {k: [] for k in doms})
    monkeypatch.setattr(bt, "leer_deflactor_ibge", lambda: {})
    monkeypatch.setattr(bt, "REPLICAS", 50)
    monkeypatch.setattr(bt, "PERMUTACIONES", 50)


def _correr(salida):
    assert bt.main(["correr", "--salida", str(salida), "--doi", "10.5281/zenodo.0"]) == 0
    for f in ("por_nodo.csv", "por_ventana.csv", "resumen_dominios.csv", "corrida_log.txt"):
        assert (salida / f).exists()
    with open(salida / "resultado.json", encoding="utf-8") as fh:
        return json.load(fh)


def test_correr_de_punta_a_punta_y_reproducible(construidos, tmp_path):
    r1 = _correr(tmp_path / "c1")
    r2 = _correr(tmp_path / "c2")
    assert r1 == r2
    assert r1["celdas_no_numericas"] == 1
    assert set(r1["H_bt2"]["confusion_d"]) == {"s", "c", "a"}
    import csv
    with open(tmp_path / "c1" / "por_nodo.csv", encoding="utf-8") as fh:
        filas = {(f["dominio"], f["nodo"]): f for f in csv.DictReader(fh)}
    assert abs(float(filas[("s", "P")]["d"])) < 1e-10
    assert float(filas[("s", "D")]["d"]) < 0
    assert filas[("s", "V")]["excluido"] == "sin nacimiento"
    assert filas[("s", "Z")]["excluido"] == "agregado"
    assert filas[("s", "D")]["es_hub"] == "1"  # mayor suma del nivel en el periodo
    # acumulado: la incidencia de la semana 1 y las vecinas del hueco faltan
    assert filas[("c", "A")]["nacimiento"] == "2020-SE02"
    with open(tmp_path / "c1" / "resumen_dominios.csv", encoding="utf-8") as fh:
        res = {f["dominio"]: f for f in csv.DictReader(fh)}
    assert res["s"]["nodos_con_dato"] == "2" and res["s"]["nodos_con_d"] == "2"
    assert res["s"]["celdas_no_numericas"] == "1"
