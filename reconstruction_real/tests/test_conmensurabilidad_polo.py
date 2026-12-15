"""Conmensurabilidad del polo E3/E4 (exploratoria): coherencia de las salidas versionadas.

No regenera (`conmensurabilidad_polo.py` tarda ~45 s; sus dos últimas corridas
dieron salidas idénticas byte a byte). Comprueba que el veredicto de
`resultado.json` es el que da la regla del protocolo sobre `resumen.csv`, que
los hubs y conteos son los declarados y que los insumos siguen con su SHA-256.
"""
import json
import os
import sys

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "reconstruction_real", "code"))

from snt.utils import sha256  # noqa: E402

D = os.path.join(RAIZ, "reconstruction_real", "data", "conmensurabilidad_polo")


def test_insumos_con_sha():
    import conmensurabilidad_polo as cp
    for rel, esperado in cp.INSUMOS.values():
        assert sha256(os.path.join(RAIZ, rel)) == esperado, rel


def test_regla_y_veredicto():
    import conmensurabilidad_polo as cp
    S = pd.read_csv(os.path.join(D, "resumen.csv"))
    V = S[S.esquema == "ventanas"].set_index(["dominio", "construccion"])
    firma = (V.b_mediana >= cp.FIRMA_MEDIANA) & (V.pct_b_neg <= cp.FIRMA_PCT_NEG)
    assert (firma == V.firma_polo).all()
    c1 = all(firma[(d, "C3")] for d in ("E3", "E4"))
    c2 = not any(firma[(d, "C2")] for d in cp.INSTITUCIONALES)
    esperado = "real" if c1 and c2 else ("artefacto" if not (c1 or c2) else "mixto")
    with open(os.path.join(D, "resultado.json"), encoding="utf-8") as fh:
        res = json.load(fh)
    assert (res["condicion_1"], res["condicion_2"], res["veredicto"]) == (c1, c2, esperado)


def test_hubs_y_nodos():
    N = pd.read_csv(os.path.join(D, "nodos_por_umbral.csv"))
    hubs = dict(zip(zip(N.dominio, N.umbral), N.hub))
    assert hubs == {("E3", 100): "China", ("E3", 1000): "China",
                    ("E4", 100): "Canada", ("E4", 1000): "United States"}
    assert N.set_index(["dominio", "umbral"]).nodos_candidatos.to_dict() == {
        ("E3", 100): 228, ("E3", 1000): 228, ("E4", 100): 57, ("E4", 1000): 57}
