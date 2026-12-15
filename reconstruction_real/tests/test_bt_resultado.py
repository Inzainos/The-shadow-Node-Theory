#!/usr/bin/env python3
"""Los veredictos de b(t) (adenda 2) se recalculan desde los CSV de la corrida."""
import csv
import json
import math
import os
import sys

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import bt_prueba as bt  # noqa: E402

CORRIDA = os.path.join(bt.DATOS, "corrida")


def _csv(nombre):
    with open(os.path.join(CORRIDA, nombre), encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


@pytest.fixture(scope="module")
def resultado():
    with open(os.path.join(CORRIDA, "resultado.json"), encoding="utf-8") as fh:
        return json.load(fh)


@pytest.fixture(scope="module")
def nodos():
    return [f for f in _csv("por_nodo.csv") if not f["excluido"]]


def test_corrida_con_el_script_y_el_doi_sellados(resultado):
    assert resultado["doi_release"] == "10.5281/zenodo.25228211"
    with open(os.path.join(CORRIDA, "corrida_log.txt"), encoding="utf-8") as fh:
        assert "script sha256 " + bt.sha256(bt.__file__) in fh.read()
    assert resultado["entradas"] == {k: v[1] for k, v in bt.ENTRADAS.items()}


def test_h_bt1_segun_la_regla(resultado, nodos):
    resumen = {f["dominio"]: f for f in _csv("resumen_dominios.csv")}
    pasan = 0
    for c, a in bt.ALFA_DOMINIO.items():
        med = float(np.median([float(f["d"]) for f in nodos if f["dominio"] == c]))
        assert med == pytest.approx(float(resumen[c]["mediana_d"]))
        pasan += float(resumen[c]["p_hbt1"]) < a
    n, k, p = bt.prueba_signos([float(f["d"]) for f in nodos])
    h = resultado["H_bt1"]
    assert (pasan, n, k) == (h["dominios_sig"], h["signos"]["n"], h["signos"]["d_neg"]) == (6, 588, 446)
    assert math.isclose(p, h["signos"]["p"])
    assert h["respaldada"] is (pasan >= 5 and p < 0.05) is True


def test_h_bt2_segun_la_regla_y_cifras_del_readme(resultado, nodos):
    clases = [c for _, c, _, _ in bt.DOMINIOS]
    etq = np.array([f["dominio"] for f in nodos], dtype=object)
    ba = {}
    for rasgo in ("d", "beta"):
        x = [float(f[rasgo]) for f in nodos]
        ba[rasgo] = bt.exactitud_balanceada(etq, bt.loo_centroide(x, etq, clases), clases)
        assert ba[rasgo] == pytest.approx(resultado["H_bt2"]["exactitud_balanceada_" + rasgo])
    assert resultado["H_bt2"]["respaldada"] is False and ba["d"] < ba["beta"]
    with open(os.path.join(RAIZ, "README.md"), encoding="utf-8") as fh:
        texto = fh.read()
    assert "%.1f %% con `d` frente a %.1f %% con `b`" % (100 * ba["d"], 100 * ba["beta"]) in texto
