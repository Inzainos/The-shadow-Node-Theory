#!/usr/bin/env python3
"""Regresión de estado_h3_prueba y estado_exploratorio_h1_h2 con datos sintéticos."""
import csv
import hashlib
import json
import os
import sys

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import estado_exploratorio_h1_h2 as expl  # noqa: E402
import estado_h3_prueba as h3  # noqa: E402

CAB = ["entidad_id", "b_R_licitado", "b_R_n", "R_ultimo_anio", "R_ultimo"]


def _escribir_valores(ruta, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(CAB)
        w.writerows(filas)
    return hashlib.sha256(open(ruta, "rb").read()).hexdigest()


def _val(eid, b, n=10, anio="2025", r=0.1):
    return {"entidad_id": eid, "b": b, "n": n, "ultimo_anio": anio, "R_ultimo": r}


def _serie(r24, r25, r26=None):
    s = {2024: r24, 2025: r25}
    if r26 is not None:
        s[2026] = r26
    return s


def test_sha_distinto_aborta(tmp_path):
    ruta = tmp_path / "v.csv"
    _escribir_valores(ruta, [["E1", "-1.0", "10", "2025", "0.1"]])
    with pytest.raises(SystemExit):
        h3.leer_valores(str(ruta))


def test_leer_valores_con_sha_correcto(tmp_path):
    ruta = tmp_path / "v.csv"
    sha = _escribir_valores(ruta, [["E1", "-1.0", "10", "2025", "0.1"], ["E2", "", "10", "2025", "0.1"]])
    v = h3.leer_valores(str(ruta), sha_esperado=sha)
    assert [x["entidad_id"] for x in v] == ["E1"]


def test_poblacion_primaria_y_ausentes():
    valores = [_val("A", -1.0), _val("B", 1.0), _val("C", -1.0, n=6), _val("D", -1.0),
               _val("E", -1.0, anio="2022"), _val("F", 1.0)]
    series = {"A": _serie(0.2, 0.1, 0.05), "B": _serie(0.1, 0.2, 0.3), "C": _serie(0.2, 0.1, 0.05),
              "D": _serie(0.2, 0.1),  # sin tenders en 2026: ausente
              "E": _serie(0.2, 0.1, 0.05), "F": _serie(0.1, 0.2, 0.2)}  # F: sin dirección
    filas, excl = h3.poblacion(valores, series)
    assert [f["entidad_id"] for f in filas] == ["A", "B"]
    motivos = dict(excl)
    assert "sin tenders" in motivos["D"] and "sin dirección" in motivos["F"]
    assert "C" not in motivos  # n < 8 queda fuera de la primaria sin listarse como exclusión

    filas_s, _ = h3.poblacion(valores, series, sensibilidad=True)
    ids = {f["entidad_id"]: f for f in filas_s}
    assert "C" in ids and ids["D"]["R2026"] == 0.0 and ids["D"]["obs"] == -1


def test_aciertos_y_bases():
    valores = [_val("A", -1.0), _val("B", 1.0), _val("C", -1.0)]
    series = {"A": _serie(0.2, 0.1, 0.05),   # baja, b<0: acierta
              "B": _serie(0.1, 0.2, 0.3),    # sube, b>0: acierta
              "C": _serie(0.1, 0.2, 0.4)}    # sube, b<0: falla
    filas, _ = h3.poblacion(valores, series)
    obs, pb, pi, pii = h3.aciertos(filas)
    assert h3.tasa(obs, pb) == pytest.approx(2 / 3)
    assert h3.tasa(obs, pi) == pytest.approx(1 / 3)       # «siempre baja» solo acierta A
    assert h3.tasa(obs, pii) == pytest.approx(1.0)        # persistencia: A baja, B sube, C sube
    assert h3.tasa_balanceada(obs, pb) == pytest.approx((0.5 + 1.0) / 2)


def test_veredictos():
    base = {"base_i": 0.8, "base_ii": 0.7, "nulo_ar1": {"p": 0.01}}
    assert h3.veredicto(dict(base, ic95_acc_b=(0.85, 0.95))) == "sostiene"
    assert h3.veredicto(dict(base, ic95_acc_b=(0.7, 0.9))) == "falsa"
    assert h3.veredicto(dict(base, ic95_acc_b=(0.85, 0.95), nulo_ar1={"p": 0.4})) == "no concluyente"
    assert h3.veredicto(dict(base, ic95_acc_b=(float("nan"), float("nan")))) == "no evaluable"


def test_analizar_sintetico_es_reproducible():
    rng = np.random.default_rng(1)
    valores, series = [], {}
    for i in range(60):
        b = -1.0 if i % 2 == 0 else 1.0
        eid = "E%d" % i
        r24 = 0.1 + 0.01 * (i % 5)
        r25 = r24 * (0.8 if b < 0 else 1.25)
        r26 = r25 * (0.8 if b < 0 else 1.25)
        valores.append(_val(eid, b, r=round(r25, 4)))
        serie = {2018 + k: r24 * (1.0 + 0.05 * rng.normal()) for k in range(6)}
        serie.update(_serie(r24, r25, r26))
        series[eid] = serie
    r1, _, _ = h3.analizar(valores, series, replicas_boot=300, replicas_nulo=300)
    r2, _, _ = h3.analizar(valores, series, replicas_boot=300, replicas_nulo=300)
    assert r1 == r2
    assert r1["n"] == 60 and r1["acc_b"] == 1.0
    assert r1["ic95_acc_b"][0] > 0.9


_LEER_ORIG = h3.leer_valores


def test_main_escribe_salidas(tmp_path, monkeypatch):
    ruta_v = tmp_path / "v.csv"
    sha = _escribir_valores(ruta_v, [["A", "-1.0", "10", "2025", "0.1"], ["B", "1.0", "10", "2025", "0.2"]])
    ruta_s = tmp_path / "s.csv"
    with open(ruta_s, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["entidad_id", "anio", "R"])
        for eid, vals in {"A": (0.2, 0.1, 0.05), "B": (0.1, 0.2, 0.3)}.items():
            for anio, r in zip((2024, 2025, 2026), vals):
                w.writerow([eid, anio, r])
    monkeypatch.setattr(h3, "SHA_VALORES", sha)
    monkeypatch.setattr(h3, "leer_valores", lambda r: _LEER_ORIG(r, sha_esperado=sha))
    pref = str(tmp_path / "out")
    assert h3.main(["--valores", str(ruta_v), "--series", str(ruta_s), "--corte", "2027-02-01",
                    "--salida", pref]) == 0
    res = json.load(open(pref + "_resultado.json", encoding="utf-8"))
    assert res["primaria"]["n"] == 2 and res["primaria"]["acc_b"] == 1.0



def _escribir_licitado(ruta, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["entidad_id", "entidad_nombre", "tipo_entidad", "anio", "licitado_Gs"])
        w.writerows(filas)


def test_exploratorio_h1_h2(tmp_path):
    ruta = tmp_path / "l.csv"
    filas = []
    for anio in (2024, 2025):
        filas += [["M1", "Min 1", "ministerio", anio, 100], ["M2", "Min 2", "ministerio", anio, 50],
                  ["M3", "Min 3", "ministerio", anio, 30], ["M4", "Min 4", "ministerio", anio, 10],
                  ["MU", "Muni", "municipalidad", anio, 10]]
    _escribir_licitado(ruta, filas)
    datos = expl.leer_licitado(str(ruta))
    f1 = expl.h1(datos)
    assert f1[0]["par"] == "2024-2025" and float(f1[0]["tau"]) == pytest.approx(1.0)
    assert f1[0]["mismo_top3"] == "True"
    f2 = expl.h2(datos)
    assert f2[0]["porcion_municipal_pct"] == "5.00"
    pref = str(tmp_path / "e")
    assert expl.main(["--licitado", str(ruta), "--salida", pref]) == 0
    assert os.path.exists(pref + "_h1.csv") and os.path.exists(pref + "_h2.csv")
