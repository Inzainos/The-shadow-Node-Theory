"""Comparación de CSV regenerados contra los versionados, estable entre entornos.

Las sumas y ajustes en coma flotante cambian en los últimos bits entre
plataformas y versiones de numpy/pandas (CI de GitHub, 2026-12-14: máx |diff|
3.7e-13 en EFIPEM), así que no se compara byte a byte. Criterio:
- mismas columnas, en el mismo orden, y mismo número de filas;
- textos y booleanos idénticos;
- enteros (conteos, claves, n) idénticos y siguen siendo enteros;
- floats iguales con tolerancia absoluta ABS_TOL (1e-9), NaN en el mismo lugar.
"""
import numpy as np
import pandas as pd

ABS_TOL = 1e-9


def comparar_csv(ruta_nueva, ruta_versionada, abs_tol=ABS_TOL):
    nuevo = pd.read_csv(ruta_nueva)
    viejo = pd.read_csv(ruta_versionada)
    assert list(nuevo.columns) == list(viejo.columns), (ruta_versionada, "columnas")
    assert nuevo.shape == viejo.shape, (ruta_versionada, "filas")
    for col in viejo.columns:
        a, b = nuevo[col], viejo[col]
        if pd.api.types.is_bool_dtype(b) or pd.api.types.is_integer_dtype(b):
            assert a.dtype == b.dtype, (ruta_versionada, col, "tipo")
            assert (a.values == b.values).all(), (ruta_versionada, col)
        elif pd.api.types.is_float_dtype(b):
            assert pd.api.types.is_float_dtype(a), (ruta_versionada, col, "tipo")
            assert np.allclose(a.values, b.values, rtol=0.0, atol=abs_tol, equal_nan=True), \
                (ruta_versionada, col, float(np.nanmax(np.abs(a.values - b.values))))
        else:
            assert (a.astype(str).values == b.astype(str).values).all(), (ruta_versionada, col)
