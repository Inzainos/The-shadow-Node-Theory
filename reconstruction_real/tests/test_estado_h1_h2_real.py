#!/usr/bin/env python3
"""Regresión de Estado H1/H2 sobre la tabla REAL versionada (DNCP).

Regenera `estado_exploratorio_h1.csv` y `estado_exploratorio_h2.csv` desde
`estado_licitado_por_entidad_anio.csv` (SHA-256 fijado en el LEEME) y exige que
coincidan con los versionados, que son los que cita
`reconstruction_real/claims.yaml`: textos y enteros exactos, floats con
tolerancia absoluta 1e-9 (`comparar_csv`; no byte a byte, porque los últimos
bits de la coma flotante cambian entre entornos). Resultados EXPLORATORIOS (preregistro de
Estado §4): esta prueba fija la aritmética, no les da valor de contraste.
"""
import hashlib
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from comparar_csv import comparar_csv  # noqa: E402

RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
DATOS = os.path.join(RAIZ, "reconstruction_real", "data", "estado_paraguay")
SCRIPT = os.path.join(RAIZ, "reconstruction_real", "code",
                      "estado_exploratorio_h1_h2.py")
SHA_LICITADO = ("49d26f031ff11eec0c1be978878a19bf"
                "7ede0470d80d1b8badd53ad32f779bff")


def _sha(ruta):
    with open(ruta, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def test_h1_h2_reproducen_versionados(tmp_path):
    licitado = os.path.join(DATOS, "estado_licitado_por_entidad_anio.csv")
    assert _sha(licitado) == SHA_LICITADO
    prefijo = str(tmp_path / "estado_exploratorio")
    subprocess.run([sys.executable, SCRIPT, "--licitado", licitado,
                    "--salida", prefijo], check=True, cwd=RAIZ,
                   capture_output=True)
    for sufijo in ("h1", "h2"):
        nuevo = f"{prefijo}_{sufijo}.csv"
        versionado = os.path.join(DATOS, f"estado_exploratorio_{sufijo}.csv")
        comparar_csv(nuevo, versionado)
