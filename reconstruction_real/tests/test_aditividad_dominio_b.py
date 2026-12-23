"""b de un par = pendiente del hub − pendiente del nodo, sobre los 446 pares reales de B."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import aditividad_dominio_b as a  # noqa: E402


def test_b_del_par_es_la_resta_de_dos_pendientes():
    r = a.resumen(a.pares())
    assert (r["pares"], r["paises"], r["rango"]) == (446, 103, 93)
    assert r["max_dif_corpus"] < 1e-4        # reproduce el corpus publicado (4 decimales)
    assert r["max_dif_identidad"] < 1e-10
    assert r["r2_un_numero_por_pais"] == pytest.approx(0.980, abs=1e-3)
