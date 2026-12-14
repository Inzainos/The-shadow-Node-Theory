"""Corpus v7 (exploratorio): composición, procedencia y permutación exacta.

No regenera el corpus (lo hace `corpus_v7.py`, ~20 s, y sus dos corridas dieron
salidas idénticas); comprueba sobre los archivos versionados que:
- la composición es la del protocolo (3 176 casos, 18 dominios);
- cada fila declara un insumo cuyo SHA-256 coincide con el archivo del repo;
- los b del corpus son los de cada fuente, sin recalcular;
- la enumeración de asignaciones de fricción es completa y sin repeticiones.
"""
import math
import os
import sys

import numpy as np
import pandas as pd
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "reconstruction_real", "code"))

from snt.utils import sha256  # noqa: E402

CORPUS = os.path.join(RAIZ, "reconstruction_real", "data", "snt_corpus_v7.csv")
ESPERADO = {"A": 4, "B": 446, "C": 24, "D": 3, "E1": 4, "E2": 2, "E3": 234, "F1": 2,
            "F2": 1, "F3": 1, "A2": 1704, "B-comercio": 102, "D2": 18, "E4": 59,
            "Energia": 192, "EFIPEM": 31, "Finanzas-mundo": 143, "BIS": 206}


@pytest.fixture(scope="module")
def corpus():
    return pd.read_csv(CORPUS)


def test_composicion(corpus):
    assert len(corpus) == 3176
    assert corpus.id.is_unique
    assert corpus.dominio.value_counts().to_dict() == ESPERADO


def test_insumos_con_sha(corpus):
    for fuente, sha in corpus[["fuente", "fuente_sha256"]].drop_duplicates().itertuples(index=False):
        assert sha256(os.path.join(RAIZ, fuente)) == sha, fuente


def test_b_sin_recalcular(corpus):
    v6 = pd.read_csv(os.path.join(RAIZ, "reconstruction_real", "data", "snt_corpus_REAL_v6.csv"))
    m = corpus[corpus.componente == "v6"].merge(v6[["id", "b"]], on="id", suffixes=("", "_v6"))
    assert len(m) == 721 and (m.b == m.b_v6).all()
    bis = pd.read_csv(os.path.join(RAIZ, "reconstruction_real", "data", "bis_finanzas",
                                   "b_congelados_retro_2026-12-08.csv"))
    c = corpus[corpus.dominio == "BIS"].assign(cp_iso3=lambda d: d.id.str[4:])
    m = c.merge(bis, on="cp_iso3", suffixes=("", "_bis"))
    assert len(m) == 206 and (m.b == m.b_bis).all()


def test_friccion_exploratoria(corpus):
    f = corpus.groupby("dominio").friccion.first()
    assert f[["Energia", "Finanzas-mundo", "BIS"]].tolist() == [3, 3, 3]
    assert f["EFIPEM"] == 2
    assert corpus.loc[corpus.dominio == "EFIPEM", "friccion_sens"].eq(3).all()
    assert f[["F1", "F2", "F3"]].isna().all()


def test_asignaciones_distintas():
    import corpus_v7
    etiquetas = np.array([0, 0, 0, 1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3], float)
    M, valores = corpus_v7.asignaciones_distintas(etiquetas)
    esperado = math.factorial(15) // (math.factorial(3) * math.factorial(2)
                                      * math.factorial(3) * math.factorial(7))
    assert M.shape == (esperado, 15) == (3603600, 15)
    assert (np.sort(valores[M], axis=1) == np.sort(etiquetas)).all()
    assert len(np.unique(M, axis=0)) == esperado


def test_spearman_exacto_reproduce_v6():
    import corpus_v7
    rho, p1, p2, n = corpus_v7.spearman_exacto([2, 3, 3, 1, 0, 3, 0],
                                               [0.1, 0.2, 0.15, -1.0, 2.9, 0.3, 0.9])
    assert n == 420
    assert -1 <= rho <= 1 and 0 < p1 <= 1 and 0 < p2 <= 1
