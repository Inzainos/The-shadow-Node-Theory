#!/usr/bin/env python3
"""EFIPEM: el script reconstruido regenera byte a byte las salidas versionadas
desde el zip real de INEGI y reproduce el CSV original del 2026-11-06."""
import filecmp
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import efipem_ajuste as ef  # noqa: E402

DATOS = os.path.join(AQUI, "..", "data", "efipem")
SALIDAS = ["efipem_snt_fit.csv", "efipem_snt_fit_solo_tema.csv",
           "efipem_autocorrelacion.csv", "efipem_autocorrelacion_solo_tema.csv"]


def test_regenera_salidas_byte_a_byte(tmp_path):
    zip_ = os.path.join(DATOS, "efipem_estatal_anual_1989_2025.zip")
    assert ef.main(["--zip", zip_, "--salida", str(tmp_path)]) == 0
    for nombre in SALIDAS:
        assert filecmp.cmp(tmp_path / nombre, os.path.join(DATOS, nombre), shallow=False), nombre


def test_reproduce_el_csv_original():
    nuevo = pd.read_csv(os.path.join(DATOS, "efipem_snt_fit.csv"))
    viejo = pd.read_csv(os.path.join(DATOS, "efipem_snt_fit_original_2026-11-06.csv"))
    assert list(nuevo.columns) == list(viejo.columns)
    assert (nuevo[["CVE_ENT", "TEMA", "n"]].values == viejo[["CVE_ENT", "TEMA", "n"]].values).all()
    assert (nuevo.b - viejo.b).abs().max() < 1e-12
    assert ((nuevo.a - viejo.a).abs() / viejo.a.abs()).max() < 1e-12
