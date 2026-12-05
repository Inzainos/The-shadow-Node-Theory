#!/usr/bin/env python3
"""Regresión: sha256_fuentes_drive calcula el SHA-256 correcto."""
import hashlib
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import sha256_fuentes_drive as mod  # noqa: E402


def test_filas_coinciden_con_hashlib(tmp_path):
    contenido = b"fuente de prueba\nsegunda linea\n"
    ruta = tmp_path / "fuente.md"
    ruta.write_bytes(contenido)
    filas, errores = mod.filas_manifiesto(mod.listar_archivos([str(tmp_path)]))
    assert errores == 0
    assert filas == ["| `fuente.md` | %d | `%s` |" % (
        len(contenido), hashlib.sha256(contenido).hexdigest())]


def test_ruta_inexistente_devuelve_error(tmp_path):
    assert mod.main([str(tmp_path / "no_existe.md")]) == 1
