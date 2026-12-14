#!/usr/bin/env python3
"""EFIPEM: el script reconstruido regenera las salidas versionadas desde el zip
real de INEGI y reproduce el CSV original del 2026-11-06.

La comparación no es byte a byte: las sumas en coma flotante cambian en los
últimos bits entre plataformas y versiones de numpy/pandas (la CI lo mostró el
2026-12-14). Columnas, filas, claves, n y banderas de significancia deben ser
idénticos; los números, iguales con tolerancia relativa 1e-9.
"""
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import efipem_ajuste as ef  # noqa: E402

DATOS = os.path.join(AQUI, "..", "data", "efipem")
SALIDAS = ["efipem_snt_fit.csv", "efipem_snt_fit_solo_tema.csv",
           "efipem_autocorrelacion.csv", "efipem_autocorrelacion_solo_tema.csv"]


def _iguales(nuevo, viejo, nombre):
    assert list(nuevo.columns) == list(viejo.columns), nombre
    assert nuevo.shape == viejo.shape, nombre
    for col in nuevo.columns:
        if pd.api.types.is_float_dtype(viejo[col]):
            assert np.allclose(nuevo[col], viejo[col], rtol=1e-9, atol=1e-12, equal_nan=True), (nombre, col)
        else:
            assert (nuevo[col].values == viejo[col].values).all(), (nombre, col)


def test_regenera_salidas(tmp_path):
    zip_ = os.path.join(DATOS, "efipem_estatal_anual_1989_2025.zip")
    assert ef.main(["--zip", zip_, "--salida", str(tmp_path)]) == 0
    for nombre in SALIDAS:
        _iguales(pd.read_csv(tmp_path / nombre), pd.read_csv(os.path.join(DATOS, nombre)), nombre)


def test_reproduce_el_csv_original():
    nuevo = pd.read_csv(os.path.join(DATOS, "efipem_snt_fit.csv"))
    viejo = pd.read_csv(os.path.join(DATOS, "efipem_snt_fit_original_2026-11-06.csv"))
    assert list(nuevo.columns) == list(viejo.columns)
    assert (nuevo[["CVE_ENT", "TEMA", "n"]].values == viejo[["CVE_ENT", "TEMA", "n"]].values).all()
    assert (nuevo.b - viejo.b).abs().max() < 1e-12
    assert ((nuevo.a - viejo.a).abs() / viejo.a.abs()).max() < 1e-12
