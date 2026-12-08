#!/usr/bin/env python3
"""Regresión de bis_h3_prueba con una matriz sintética (sin datos del BIS)."""
import csv
import hashlib
import json
import os
import sys

import numpy as np
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "code"))
import bis_h3_prueba as bis  # noqa: E402

CAB = ["rep_iso3", "rep_nombre", "cp_iso3", "cp_nombre", "posicion", "posicion_nombre",
       "trimestre", "valor_usd_millones", "obs_status"]
RETRO = bis.PERFILES["retro"]


def _sha(ruta):
    return hashlib.sha256(open(ruta, "rb").read()).hexdigest()


def _fila(rep, cp, anio, valor, q="Q4", pos="claims", st="A: Normal value"):
    return [rep, rep, cp, cp, pos, pos, "%d-%s" % (anio, q), "" if valor is None else repr(valor), st]


def _matriz(ruta, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(CAB)
        w.writerows(filas)
    return _sha(ruta)


def _sintetica(anios=range(2000, 2026)):
    """Contraparte SUBE crece con t, BAJA decrece, CTE casi constante; dos declarantes."""
    filas = []
    for a in anios:
        t = a - 1999
        for rep in ("AAA", "BBB"):
            filas.append(_fila(rep, "SUB", a, 10.0 * t ** 1.5))
            filas.append(_fila(rep, "BAJ", a, 1000.0 / t ** 0.8))
            filas.append(_fila(rep, "CTE", a, 500.0 + (t % 3)))
            filas.append(_fila(rep, "WLD", a, 99999.0))          # agregado: se descarta
    filas.append(_fila("AAA", "SUB", 2010, 5.0, q="Q3"))          # no Q4: se descarta
    filas.append(_fila("AAA", "SUB", 2010, 5.0, pos="pasivo"))    # no claims: se descarta
    return filas


def test_sha_distinto_aborta(tmp_path):
    ruta = tmp_path / "m.csv"
    _matriz(ruta, _sintetica())
    with pytest.raises(SystemExit):
        bis.leer_matriz(str(ruta), 2019)


def test_lectura_filtra_y_corta_por_anio(tmp_path):
    ruta = tmp_path / "m.csv"
    sha = _matriz(ruta, _sintetica())
    celdas, st = bis.leer_matriz(str(ruta), 2019, sha_esperado=sha)
    assert max(a for (_, _, a) in celdas) == 2019
    assert all(cp != "WLD" for (_, cp, _) in celdas)
    assert st["agregado"] > 0 and st["no_q4"] == 1 and st["no_claims"] == 1


def test_R_suma_a_parte_sobre_resto(tmp_path):
    ruta = tmp_path / "m.csv"
    sha = _matriz(ruta, _sintetica())
    celdas, _ = bis.leer_matriz(str(ruta), 2019, sha_esperado=sha)
    R, X = bis.construir_R(celdas)
    a = 2010
    T = sum(X[c][a] for c in X)
    assert R["SUB"][a] == pytest.approx(X["SUB"][a] / (T - X["SUB"][a]))


def test_b_signos(tmp_path):
    ruta = tmp_path / "m.csv"
    sha = _matriz(ruta, _sintetica())
    celdas, _ = bis.leer_matriz(str(ruta), 2019, sha_esperado=sha)
    b = {f["cp_iso3"]: f["b"] for f in bis.congelar(celdas, RETRO)}
    assert b["SUB"] > 0 and b["BAJ"] < 0 and set(b) == {"SUB", "BAJ", "CTE"}


def test_n_minimo():
    assert bis.ajustar_b({2000: 0.1, 2001: 0.2, 2002: 0.3}, 2019) is None


def test_congelar_no_usa_periodo_de_prueba(tmp_path):
    """Cambiar los valores de 2020-2025 no cambia los b congelados."""
    r1, r2 = tmp_path / "a.csv", tmp_path / "b.csv"
    f1 = _sintetica()
    f2 = [f[:7] + [repr(float(f[7]) * 7.0) if (f[7] and int(f[6][:4]) >= 2020) else f[7], f[8]] for f in f1]
    s1, s2 = _matriz(r1, f1), _matriz(r2, f2)
    c1, _ = bis.leer_matriz(str(r1), 2019, sha_esperado=s1)
    c2, _ = bis.leer_matriz(str(r2), 2019, sha_esperado=s2)
    assert bis.congelar(c1, RETRO) == bis.congelar(c2, RETRO)


def test_declarantes_constantes():
    celdas = {("A", "X", a): 1.0 for a in range(2000, 2006)}
    celdas.update({("B", "X", a): 1.0 for a in range(2003, 2006)})
    assert bis.declarantes_constantes(celdas, 2000, 2005) == {"A"}


def test_sin_break_descarta_filas(tmp_path):
    ruta = tmp_path / "m.csv"
    filas = _sintetica() + [_fila("CCC", "SUB", 2015, 1.0, st="B: Break")]
    sha = _matriz(ruta, filas)
    con, _ = bis.leer_matriz(str(ruta), 2019, sha_esperado=sha)
    sin, st = bis.leer_matriz(str(ruta), 2019, sin_break=True, sha_esperado=sha)
    assert ("CCC", "SUB", 2015) in con and ("CCC", "SUB", 2015) not in sin and st["break"] == 1


def test_probar_exige_sha_de_b(tmp_path):
    ruta = tmp_path / "b.csv"
    bis.escribir_b(str(ruta), [{"cp_iso3": "SUB", "b": 1.0, "r2": 0.9, "n": 20}])
    with pytest.raises(SystemExit):
        bis.leer_b(str(ruta), "0" * 64)
    assert bis.leer_b(str(ruta), _sha(ruta)) == {"SUB": 1.0}


def test_extremo_a_extremo_con_nulo(tmp_path, monkeypatch):
    """SUB sube y BAJ baja: b acierta el signo; el resultado queda en JSON."""
    ruta = tmp_path / "m.csv"
    sha = _matriz(ruta, _sintetica())
    monkeypatch.setattr(bis, "SHA_MATRIZ", sha)
    monkeypatch.setattr(bis, "LOG_DIR", str(tmp_path))
    bs = str(tmp_path / "x")
    assert bis.main(["congelar", "--perfil", "retro", "--matriz", str(ruta), "--salida", bs]) == 0
    b_csv = bs + "_b_congelados.csv"
    assert bis.main(["probar", "--perfil", "retro", "--matriz", str(ruta), "--salida", bs,
                     "--b", b_csv, "--sha-b", _sha(b_csv)]) == 0
    res = json.load(open(bs + "_resultado.json"))
    p = res["primaria"]
    assert p["n"] >= 2
    assert p["acc_b"] == pytest.approx(1.0)
    assert res["sha256_b"] == _sha(b_csv) and res["perfil"] == "retro"
    assert "sin_top5" in res and "declarantes_constantes" in res and "sin_filas_break" in res


def test_veredicto_reusa_criterio():
    mal = {"base_i": 0.9, "base_ii": 0.8, "ic95_acc_b": (0.5, 0.95), "nulo_ar1": {"p": 0.3}}
    assert bis.base.veredicto(mal) == "falsa"
    bien = {"base_i": 0.6, "base_ii": 0.5, "ic95_acc_b": (0.7, 0.9), "nulo_ar1": {"p": 0.01}}
    assert bis.base.veredicto(bien) == "sostiene"
    assert np.isnan(bis.base.tasa(np.array([]), np.array([])))


def _R_corta():
    """LARGA tiene serie completa; CORTA solo 9 puntos de ajuste en prosp pero R en base y prueba."""
    R, X = {}, {}
    for cp, anios in (("LARGA", range(2000, 2027)), ("CORTA", list(range(2012, 2019)) + [2019, 2025, 2026])):
        R[cp] = {a: 0.001 * (a - 1999) for a in anios}
        X[cp] = {a: 1.0 for a in anios}
    return R, X


def test_muestra_emparejada_solo_en_prosp():
    """Adenda 4: prosp excluye series cortas; retro las conserva (resultado ya registrado)."""
    R, X = _R_corta()
    b = {"LARGA": 1.0, "CORTA": -1.0}
    retro = dict(bis.PERFILES["retro"])
    f_r, ex_r = bis.poblacion(b, R, X, retro)
    assert {f["cp_iso3"] for f in f_r} == {"LARGA", "CORTA"} and ex_r == []
    prosp = dict(bis.PERFILES["prosp"], ajuste=2025)
    R2 = {cp: dict(s) for cp, s in R.items()}
    f_p, ex_p = bis.poblacion(b, R2, X, prosp)
    assert {f["cp_iso3"] for f in f_p} == {"LARGA"}
    assert [c for c, _ in ex_p] == ["CORTA"] and "serie <" in ex_p[0][1]


def test_prosp_poblacion_igual_a_nulo():
    """Con la regla, n_pob == n_nulo: nadie cae solo del nulo."""
    R, X = _R_corta()
    b = {"LARGA": 1.0, "CORTA": -1.0}
    prosp = bis.PERFILES["prosp"]
    filas, ex = bis.poblacion(b, R, X, prosp)
    res = bis.analizar(filas, ex, prosp, "t", replicas_boot=200, replicas_nulo=50)
    assert res["n"] == res["nulo_ar1"]["n"] == 1
