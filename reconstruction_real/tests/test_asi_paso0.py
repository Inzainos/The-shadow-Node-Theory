"""ASI de mercado, Paso 0: las salidas versionadas son coherentes con el protocolo.

No repite la corrida. Recalcula, desde predictores_y_resultado.csv, las muestras, los AUC por
corte y las medias de D, y comprueba que el veredicto sale de la regla del protocolo (§7).
"""
import json
import sys
from pathlib import Path

import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "reconstruction_real" / "code"))

import asi_paso0 as a  # noqa: E402

SALIDA = a.SALIDA


@pytest.fixture(scope="module")
def resumen():
    return json.loads((SALIDA / "resumen.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def tabla():
    return pd.read_csv(SALIDA / "predictores_y_resultado.csv")


def test_script_y_datos_son_los_de_la_corrida(resumen):
    assert a.sha256(Path(a.__file__)) == resumen["meta"]["script_sha256"]
    assert a.sha256(a.DATOS) == a.SHA_DATOS == resumen["meta"]["datos_sha256"]


def test_ninguna_fecha_posterior_a_2025(tabla):
    assert tabla["corte"].max() <= "2025-09-30"
    assert tabla["fecha_final"].dropna().max() <= "2025-12-31"
    assert set(tabla["corte"]) == {c.date().isoformat() for c in a.CORTES}
    assert "BTCUSDT" not in set(tabla["par"])


@pytest.mark.parametrize("analisis", ["principal", "s1", "s2"])
def test_auc_por_corte_se_recalcula(tabla, analisis):
    t = a.muestra(tabla, analisis)
    pc = pd.read_csv(SALIDA / f"por_corte_{analisis}.csv")
    for _, fila in pc.iterrows():
        g = t[t["corte"] == fila["corte"]]
        assert len(g) == fila["n"] and int(g["y"].sum()) == fila["n_y1"]
        for col in a.COMPLETO:
            assert a.auc(g, col) == pytest.approx(fila[f"auc_{col}"], abs=1e-12)


@pytest.mark.parametrize("analisis", ["principal", "s1", "s2"])
def test_veredicto_sale_de_la_regla(resumen, analisis):
    r = resumen[analisis]
    pc = pd.read_csv(SALIDA / f"por_corte_{analisis}.csv")
    assert pc["D"].mean() == pytest.approx(r["D_media"], abs=1e-12)
    assert pc["G"].dropna().mean() == pytest.approx(r["G_media"], abs=1e-12)
    assert r["cortes"] == 22 and r["cortes_prueba"] == 18
    pasa1 = r["D_media"] > 0 and r["D_ic95"][0] > 0
    pasa2 = r["G_media"] > 0 and r["G_ic95"][0] > 0
    assert r["criterio1_pasa"] == pasa1 and r["criterio2_pasa"] == pasa2
    assert r["veredicto"] == ("pasa" if pasa1 and pasa2 else "no pasa")


def test_veredicto_principal_es_no_pasa(resumen):
    assert resumen["veredicto"] == resumen["principal"]["veredicto"] == "no pasa"
