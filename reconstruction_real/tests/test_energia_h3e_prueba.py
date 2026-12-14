#!/usr/bin/env python3
"""Garantías de lectura de energia_h3e_prueba sobre el owid_energy.csv real.

Sin datos sintéticos. Las pruebas solo miran si las celdas de
`electricity_generation_twh` están vacías o llenas (preregistro de Energía
§1(a)): cada celda se envuelve en `Celda`, que aborta si algo la convierte a
número, y la conversión del script (`_a_numero`) se sustituye por un registro
del año que NO devuelve el valor. Así se comprueba que:

- `estructura` no convierte ninguna celda;
- `congelar` solo pediría convertir celdas de 1985-2019 (ninguna de 2020-2024),
  y se detiene antes de calcular nada;
- `probar` aborta si el SHA-256 de los b no es el registrado.
"""
import csv
import json
import os
import sys

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import energia_h3e_prueba as e  # noqa: E402
from snt.utils import sha256  # noqa: E402

OWID = os.path.join(AQUI, "..", "data", "energia", "owid_energy.csv")
_DICTREADER = csv.DictReader


class Celda(str):
    """Celda de la variable: se puede ver si está vacía, no convertir a número."""

    anio = None

    def __float__(self):
        raise AssertionError("se convirtió a número una celda de %s" % self.anio)

    def strip(self, *a):
        c = Celda(str.strip(self, *a))
        c.anio = self.anio
        return c


class _Lector:
    def __init__(self, fh, *a, **k):
        self._r = _DICTREADER(fh, *a, **k)
        self.fieldnames = self._r.fieldnames

    def __iter__(self):
        for f in self._r:
            c = Celda(f[e.VARIABLE])
            c.anio = int(f["year"])
            f[e.VARIABLE] = c
            yield f


class _Alto(Exception):
    pass


@pytest.fixture
def ciego(monkeypatch):
    """Envuelve las celdas y registra qué años pediría convertir el script."""
    pedidos = []

    def registrar(celda):
        assert isinstance(celda, Celda)
        pedidos.append(celda.anio)
        return None

    monkeypatch.setattr(e.csv, "DictReader", _Lector)
    monkeypatch.setattr(e, "_a_numero", registrar)
    return pedidos


def test_owid_versionado_coincide_con_el_sha():
    assert sha256(OWID) == e.SHA_OWID


def test_estructura_no_convierte_ninguna_celda(ciego, tmp_path, capsys):
    assert e.main(["estructura", "--owid", OWID, "--salida", str(tmp_path / "est")]) == 0
    assert ciego == []
    info = json.loads(capsys.readouterr().out)
    assert info["lectura"]["valores_leidos"] == 0
    # Hechos de disponibilidad fijados en la adenda 0 (solo vacía / no vacía).
    assert info["paises_iso3"] == 220
    assert info["panel_2000_2024"] == 193
    assert info["panel_1985_2024"] == 75
    with open(tmp_path / "est_entidades.csv", encoding="utf-8") as fh:
        filas = {f["iso_code"]: f for f in _DICTREADER(fh) if f["iso_code"]}
    assert filas["PRY"]["panel_2000_2024"] == "1"
    assert filas["PRY"]["panel_1985_2024"] == "0"


def test_congelar_solo_pide_valores_hasta_2019(ciego, tmp_path, monkeypatch):
    def alto(*a, **k):
        raise _Alto()

    monkeypatch.setattr(e, "b_por_analisis", alto)  # se detiene antes de calcular nada
    with pytest.raises(_Alto):
        e.main(["congelar", "--owid", OWID, "--salida", str(tmp_path / "cg")])
    assert ciego, "congelar debería pedir valores de la ventana de ajuste"
    assert min(ciego) >= 1985
    assert max(ciego) <= 2019


def test_probar_exige_el_sha_de_los_b(tmp_path):
    with pytest.raises(SystemExit):
        e.main(["probar", "--owid", OWID, "--salida", str(tmp_path / "pr"),
                "--b", OWID, "--sha-b", "0" * 64])
    with pytest.raises(SystemExit):
        e.main(["probar", "--owid", OWID, "--salida", str(tmp_path / "pr")])


def test_etiqueta_por_debajo_de_la_linea_base():
    # Regla de veredicto sobre los números de la adenda 3 del BIS (primaria, retro).
    bis_retro = {"base_i": 0.665, "base_ii": 0.5146, "ic95_acc_b": (0.3738, 0.5097), "nulo_ar1": {"p": 0.015}}
    assert e.veredicto(bis_retro) == e.POR_DEBAJO
