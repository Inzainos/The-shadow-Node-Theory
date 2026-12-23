"""Garantías de lectura de energia_h3ep sobre el owid_energy.csv real (sin datos sintéticos)."""
import csv
import json
import os
import sys

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import energia_h3e_prueba as e  # noqa: E402
import energia_h3ep as p  # noqa: E402
from snt.utils import sha256  # noqa: E402

DATOS = os.path.join(AQUI, "..", "data", "energia")
OWID = os.path.join(DATOS, "owid_energy.csv")


def _prohibido(_):
    raise AssertionError("se convirtió una celda a número")


def test_estructura_no_convierte_ninguna_celda(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(p, "_a_numero", _prohibido)
    p.main(["estructura", "--owid", OWID, "--salida", str(tmp_path / "x")])
    out = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert (out["panel_2000_2024"], out["panel_2000_2025"], out["PRY"]) == (193, 89, True)
    assert out["ultimo_anio_con_dato"] == 2025


def test_probar_exige_el_sha_de_los_b(tmp_path):
    with pytest.raises(SystemExit, match="congelados"):
        p.main(["probar", "--salida", str(tmp_path / "x"), "--b", OWID, "--sha-b", "0", "--contraste", OWID,
                "--sha-contraste", e.SHA_OWID])


def test_probar_no_corre_sin_datos_de_2026(monkeypatch, tmp_path):
    """El archivo versionado termina en 2025: debe abortar antes de leer valores."""
    monkeypatch.setattr(p, "_a_numero", _prohibido)
    b = tmp_path / "b.csv"
    with open(b, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh, lineterminator="\n").writerow(["iso_code", "country", "b", "r2", "n", "top5_2025"])
    with pytest.raises(SystemExit, match="no se corre"):
        p.main(["probar", "--salida", str(tmp_path / "x"), "--b", str(b), "--sha-b", sha256(str(b)),
                "--contraste", OWID, "--sha-contraste", e.SHA_OWID])
