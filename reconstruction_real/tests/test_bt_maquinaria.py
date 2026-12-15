#!/usr/bin/env python3
"""Maquinaria de bt_prueba sobre datos REALES de entrenamiento ya vistos
(preregistro b(t) §2; adenda 1b).

La corrida de punta a punta usa dos dominios de entrenamiento versionados:
- E3: COVID-19, OWID, casos totales por país, acumulado diario. Se lleva a
  semanas ISO 2020-SE01 a 2022-SE52 con la regla de fuentes acumuladas.
- B: PIB per cápita de Maddison 2020 por país, 1950–2018.

Ninguno es un dominio de prueba. Esta prueba comprueba solo la mecánica:
- reproducibilidad;
- exclusiones y conteos;
- nacimiento;
- que `b_k` es la pendiente OLS de su ventana;
- que el nulo del bootstrap está centrado en `d = 0`.

No guarda ni reporta ningún `d` ni ningún veredicto de entrenamiento. Eso es
§5.3, exploratorio, y va en la Adenda 2.

Las únicas otras pruebas usan vectores explícitos de pocos elementos (prueba
de signos, desempate del centroide, índices de bloque, celdas), no series. La
simulación de calibración del método está aparte, en
`docs/SIMULACION_CALIBRACION_BT_2026-12-14.md`, y no es dato ni resultado.
"""
import csv
import gzip
import io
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

E3_OWID = ("data/owid_covid_casos_totales.csv.gz",
           "21869b75d0e466f3e4a7d1bfc370fa1705e64e51bfb8739d561efaaa62e1473d")
B_MADDISON = ("data/maddison_mpd2020.csv",
              "1c0b15ae4b78d54134d3c781e361784ee06c8519762ca6ceb45ef65fc31d54c0")
E3_PERIODO = ((2020, 1), (2022, 52))
B_ANIOS = (1950, 2018)


# ------------------------------------------------- vectores explícitos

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


def test_bloques_moviles():
    idx, L = bt.bloques(np.random.default_rng(1), 27, 5)
    assert L == 3 and idx.shape == (5, 27)
    for fila in idx:
        for j in range(0, 27, L):  # cada bloque son L índices consecutivos
            assert list(np.diff(fila[j:j + L])) == [1] * (L - 1)


def test_celda_no_numerica_es_faltante():
    bt.Celda.no_numericas = 0
    assert math.isnan(bt.Celda("n/d").valor()) and bt.Celda.no_numericas == 1
    assert bt.Celda("1,250").valor() == 1250.0


# ------------------------------------------------- datos reales de entrenamiento

def _ruta(rel_sha):
    return os.path.join(RAIZ, rel_sha[0])


def _verificar(rel_sha):
    assert bt.sha256(_ruta(rel_sha)) == rel_sha[1], rel_sha[0]


def leer_e3():
    """OWID: acumulado diario por país -> último informe de cada semana ISO.
    Los agregados de OWID (código OWID_…) y las filas sin código quedan fuera."""
    _verificar(E3_OWID)
    with gzip.open(_ruta(E3_OWID), "rt", encoding="utf-8") as fh:
        r = csv.DictReader(fh)
        reg, nombres, excluidos = {}, {}, {}
        for i, f in enumerate(r):
            iso = f["iso_code"].strip()
            if not iso or iso.startswith("OWID_"):
                excluidos[iso or f["location"]] = "agregado de OWID"
                continue
            nombres[iso] = f["location"]
            fecha = bt.dt.date.fromisoformat(f["date"])
            reg.setdefault(iso, []).append((fecha, i, bt.Celda(f["total_cases"])))
    nodos = {c: {"nombre": nombres[c], "celdas": bt._acumulado_semanal(r), "acumulado": True}
             for c, r in reg.items()}
    return nodos, excluidos


def leer_b():
    """Maddison 2020: PIB per cápita por país, años 1950–2018."""
    _verificar(B_MADDISON)
    with open(_ruta(B_MADDISON), encoding="utf-8") as fh:
        texto = fh.read()
    nodos = {}
    for f in csv.DictReader(io.StringIO(texto)):
        a = int(f["Year"])
        if not (B_ANIOS[0] <= a <= B_ANIOS[1]):
            continue
        n = nodos.setdefault(f["Code"].strip(), {"nombre": f["Entity"], "celdas": {}})
        n["celdas"][a] = bt.Celda(f["GDP per capita"])
    return nodos, {}


@pytest.fixture(scope="module")
def entrenamiento():
    return {"e3": leer_e3(), "b": leer_b()}


@pytest.fixture
def dominios_entrenamiento(monkeypatch, entrenamiento):
    monkeypatch.setattr(bt, "DOMINIOS", [(1, "e3", "E3 COVID-19 (OWID)", "semanal"),
                                         (2, "b", "B PIB per cápita (Maddison)", "anual")])
    monkeypatch.setattr(bt, "PERIODO_SEMANAL", {"e3": E3_PERIODO})
    monkeypatch.setattr(bt, "LECTORES", {k: (lambda v=v: v) for k, v in entrenamiento.items()})
    monkeypatch.setattr(bt, "ENTRADAS_DOMINIO", {k: [] for k in entrenamiento})
    monkeypatch.setattr(bt, "leer_deflactor_ibge", lambda: {})
    monkeypatch.setattr(bt, "ALFA_DOMINIO", {"e3": 0.05, "b": 0.05})
    monkeypatch.setattr(bt, "REPLICAS", 100)
    monkeypatch.setattr(bt, "PERMUTACIONES", 100)


def _correr(salida):
    assert bt.main(["correr", "--salida", str(salida), "--doi", "10.5281/zenodo.0"]) == 0
    with open(salida / "resultado.json", encoding="utf-8") as fh:
        res = json.load(fh)
    filas = {}
    for nombre in ("por_nodo", "por_ventana", "resumen_dominios"):
        with open(salida / (nombre + ".csv"), encoding="utf-8") as fh:
            filas[nombre] = list(csv.DictReader(fh))
    return res, filas


def test_correr_con_entrenamiento_real(dominios_entrenamiento, entrenamiento, tmp_path):
    r1, f1 = _correr(tmp_path / "c1")
    r2, f2 = _correr(tmp_path / "c2")
    # reproducible: mismos resultados y mismas tablas en dos corridas
    assert r1 == r2 and f1 == f2
    assert set(r1["H_bt2"]["confusion_d"]) == {"e3", "b"}

    nodos = {(f["dominio"], f["nodo"]): f for f in f1["por_nodo"]}
    resumen = {f["dominio"]: f for f in f1["resumen_dominios"]}
    for dom, (lect, excl) in entrenamiento.items():
        s = resumen[dom]
        # conteos coherentes: incluidos + excluidos = leídos (+ los que el lector saca)
        assert int(s["nodos_leidos"]) == len(lect)
        assert int(s["excluidos_lector"]) == len(excl)
        assert (int(s["nodos_con_d"]) + int(s["excluidos_sin_nacimiento"])
                + int(s["excluidos_ventanas"])) == len(lect)
        assert int(s["nodos_con_d"]) > 0
        assert sum(int(f["es_hub"] or 0) for f in f1["por_nodo"] if f["dominio"] == dom) == 1
    assert nodos[("e3", "OWID_WRL")]["excluido"] == "agregado de OWID"

    # todo nodo incluido tiene ≥ 3 ventanas válidas y d, β finitos
    for f in f1["por_nodo"]:
        if f.get("excluido"):
            continue
        assert int(f["ventanas_validas"]) >= bt.MIN_VENTANAS
        assert math.isfinite(float(f["d"])) and math.isfinite(float(f["beta"]))


def _serie(dom, cod, entrenamiento):
    n = entrenamiento[dom][0][cod]
    if dom == "e3":
        cal = bt.calendario_iso(*E3_PERIODO)
        x, acum = bt.serie_semanal(n, cal, acumulado=True)
        return cal, x, acum, bt.nacimiento_semanal(x, acum), "semanal"
    cal = list(range(B_ANIOS[0], B_ANIOS[1] + 1))
    x = bt.serie_anual(n, cal)
    return cal, x, None, bt.nacimiento_anual(x), "anual"


@pytest.mark.parametrize("dom,cod", [("e3", "MEX"), ("e3", "ITA"), ("b", "MEX"), ("b", "BRA")])
def test_ventanas_nacimiento_y_b_k_en_nodos_reales(entrenamiento, dom, cod):
    cal, x, acum, i0, tipo = _serie(dom, cod, entrenamiento)
    assert i0 is not None
    if dom == "e3":  # nacimiento: primera semana con incidencia > 0 y acumulado ≥ 100
        assert acum[i0] >= bt.UMBRAL_CASOS and x[i0] > 0
        antes = [i for i in range(i0) if np.isfinite(x[i]) and x[i] > 0 and acum[i] >= 100]
        assert antes == []
    t, logy, _ = bt.recortar(x, i0)
    pos, ks, W = bt.disenio(t, logy, tipo)
    ancho, paso, minimo = bt.VENTANAS[tipo]
    # recuento independiente de ventanas válidas: completas y con ≥ mínimo de puntos
    esperadas = [k for k in range(len(t)) if k * paso + ancho <= len(t)
                 and np.sum(np.isfinite(logy[k * paso:k * paso + ancho])) >= minimo]
    assert list(ks.astype(int)) == esperadas and len(esperadas) >= bt.MIN_VENTANAS
    # b_k = pendiente OLS de log(nivel) contra log(t) en los puntos válidos de la ventana
    b = W @ logy[pos]
    for k, bk in zip(ks.astype(int), b):
        sel = slice(k * paso, k * paso + ancho)
        v = np.isfinite(logy[sel])
        assert bk == pytest.approx(np.polyfit(np.log(t[sel][v]), logy[sel][v], 1)[0], abs=1e-9)
    # el nulo del bootstrap está centrado: d del ajuste de potencia constante = 0
    c = bt.pesos_pendiente(ks)
    _, _, res = bt.ajuste_completo(t, logy)
    assert abs((c @ W) @ (logy[pos] - res)) < 1e-9
