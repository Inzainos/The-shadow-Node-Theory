#!/usr/bin/env python3
"""Candados del release: versión coherente y manifiesto SHA-256 del árbol.

- Siempre: pyproject.toml, CITATION.cff, .zenodo.json y la cabecera del README
  declaran la misma versión, y los títulos de CITATION.cff y .zenodo.json citan
  esa versión y ninguna otra. En CI sobre un tag, el tag también coincide.
- Estricto (CI sobre un tag, o SNT_RELEASE_CHECK=1): MANIFIESTO_SHA256.txt es
  de esta versión y lista el SHA-256 de todos los archivos del commit.
"""
import json
import os
import sys

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "code"))
import manifiesto_release as mr  # noqa: E402

ESTRICTO = mr.tag_ci() is not None or os.environ.get("SNT_RELEASE_CHECK") == "1"


def test_version_coherente():
    assert mr.problemas_version(tag=mr.tag_ci()) == []


def test_zenodo_json_minimo():
    with open(os.path.join(RAIZ, ".zenodo.json"), encoding="utf-8") as fh:
        z = json.load(fh)
    for campo in ("title", "version", "upload_type", "creators",
                  "description", "license"):
        assert z.get(campo), campo
    assert z["upload_type"] == "software"


def test_detecta_tag_distinto():
    version = mr.versiones()["pyproject.toml"]
    assert mr.problemas_version(tag="v0.0.0")
    assert mr.problemas_version(tag="v" + version) == mr.problemas_version()


def test_manifiesto_bien_formado():
    if not os.path.exists(os.path.join(RAIZ, mr.MANIFIESTO)):
        if ESTRICTO:
            pytest.fail(f"falta {mr.MANIFIESTO} en modo estricto")
        pytest.skip(f"{mr.MANIFIESTO} se genera como último commit del release")
    version, hashes = mr.leer_manifiesto()
    assert version
    assert hashes and all(len(h) == 64 for h in hashes.values())
    assert mr.MANIFIESTO not in hashes


@pytest.mark.skipif(not ESTRICTO, reason="solo en CI sobre un tag o con "
                    "SNT_RELEASE_CHECK=1")
def test_manifiesto_coincide_con_el_commit():
    assert mr.problemas_manifiesto() == []
