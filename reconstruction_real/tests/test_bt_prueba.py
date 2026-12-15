#!/usr/bin/env python3
"""Garantías de lectura de bt_prueba sobre los archivos reales (preregistro b(t) §7).

Sin datos sintéticos. `Celda.valor()` es el único punto de conversión del
script; aquí se sustituye por uno que aborta, y así se comprueba que el modo
`estructura` no convierte ningún valor de ningún dominio. También se comprueba
que los archivos de entrada coinciden con su SHA-256 y que la corrida exige
el DOI del release sellado.
"""
import json
import os
import sys

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import bt_prueba as bt  # noqa: E402

def _presente(clave):
    return os.path.exists(bt.ruta_entrada(clave))


# Las entradas que solo se registran por SHA (FluNet) no están en el clon de la
# CI; su dominio se comprueba donde el archivo exista (adenda 1 §2).
DOMINIOS_CON_ARCHIVO = [c for c in bt.LECTORES
                        if bt.ENTRADAS_DOMINIO[c] and all(map(_presente, bt.ENTRADAS_DOMINIO[c]))]


class _Convirtio(AssertionError):
    pass


@pytest.fixture
def ciego(monkeypatch):
    def prohibido(self):
        raise _Convirtio("estructura convirtió un valor")

    monkeypatch.setattr(bt.Celda, "valor", prohibido)


@pytest.mark.parametrize("clave", sorted(bt.ENTRADAS))
def test_entradas_coinciden_con_su_sha(clave):
    if clave in bt.SOLO_SHA and not _presente(clave):
        pytest.skip("entrada solo por SHA, no presente en este clon")
    assert bt.sha256(bt.ruta_entrada(clave)) == bt.ENTRADAS[clave][1]


def test_estructura_no_convierte_ningun_valor(ciego, tmp_path, capsys):
    assert set(bt.LECTORES) - set(DOMINIOS_CON_ARCHIVO) <= {"gripe_h1n1"}
    assert bt.main(["estructura", "--salida", str(tmp_path / "est"),
                    "--dominios", *DOMINIOS_CON_ARCHIVO]) == 0
    info = json.loads(capsys.readouterr().out)
    assert info["lectura"]["valores_leidos"] == 0
    assert set(info["dominios"]) == set(DOMINIOS_CON_ARCHIVO)


def test_celda_no_se_convierte_por_fuera_de_valor():
    c = bt.Celda("1")
    for f in (float, int):
        with pytest.raises(TypeError):
            f(c)
    assert "1" not in str(c)


def test_semanas_iso_de_los_periodos():
    # Adenda 0 §2: semanas ISO; 2009 y 2015 tienen semana 53.
    largo = {k: len(bt.calendario_iso(*v)) for k, v in bt.PERIODO_SEMANAL.items()}
    assert largo == {"gripe_h1n1": 105, "ebola": 118, "colera_yemen": 91}


def test_correr_exige_el_doi_del_release(tmp_path):
    with pytest.raises(SystemExit):
        bt.main(["correr", "--salida", str(tmp_path / "c"), "--doi", "pendiente"])


def test_el_guardia_detecta_una_conversion(ciego):
    # Control del guardia: leer el deflactor sí convierte valores y debe abortar.
    with pytest.raises(_Convirtio):
        bt.leer_deflactor_ibge()


# ------------------------------------------------- α* calibrado (adenda 1c)

CALIBRACION = os.path.join(bt.DATOS, "calibracion_alfa", "alfa_estrella.json")


def test_alfa_calibrado_sellado_coincide_con_la_calibracion():
    with open(CALIBRACION, encoding="utf-8") as fh:
        cal = json.load(fh)
    assert cal["valores_leidos"] == 0
    assert set(bt.ALFA_DOMINIO) == {c for _, c, _, _ in bt.DOMINIOS}
    assert bt.ALFA_DOMINIO == cal["alfa_estrella"]
    assert all(0 < a <= bt.ALFA for a in bt.ALFA_DOMINIO.values())


def test_la_calibracion_solo_lee_disponibilidad(monkeypatch):
    import bt_calibracion_alfa as cal
    # la calibración instala su propio guardia; se restaura al terminar la prueba
    monkeypatch.setattr(bt.Celda, "valor", bt.Celda.valor)
    monkeypatch.setattr(bt.Suma, "valor", bt.Suma.valor)
    disenios = cal.disenios_del_dominio("pib_brasil", "anual")
    assert len(disenios) == 27
    with pytest.raises(cal._ValorProhibido):
        bt.Celda("1").valor()
