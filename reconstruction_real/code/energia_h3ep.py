#!/usr/bin/env python3
"""H3-E-P: réplica prospectiva de H3-E (Energía, OWID).

Reglas: reconstruction_real/preregistro/ADENDA4_ENERGIA_H3EP_REGLAS_2026-12-23.md
(completa el §4 de PREREGISTRO_ENERGIA_2026-12-14.md y la adenda 0).
Reutiliza energia_h3e_prueba sin modificarlo.

Modos, en este orden:
  estructura  Solo disponibilidad de celdas; no convierte ninguna a número.
  congelar    b por país con 2000-2025 sobre el panel 2000-2025 (t = año - 1999).
  ensayo      Exploratorio: el mismo análisis un año atrás (b con 2000-2024,
              dirección 2024->2025). Comprueba la maquinaria; no es contraste.
  probar      Contraste: dirección de R(2026) - R(2025) con el archivo de
              contraste, los b congelados y sus dos SHA-256.
"""
import argparse
import csv
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
import energia_h3e_prueba as e  # noqa: E402
from snt import configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402

INI, ORIGEN = 2000, 1999
FIN_PANEL = 2025
MIN_CONTRASTE = 60            # países del panel con 2026; con menos no se corre
PERFIL = {"ajuste": 2025, "base": 2025, "prueba": 2026, "previo": 2024}
PERFIL_ENSAYO = {"ajuste": 2024, "base": 2024, "prueba": 2025, "previo": 2023}
_a_numero = float


def leer(ruta, sha_esperado, max_anio_valores=None):
    """({iso: nombre}, {iso: años con celda}, {iso: {año: valor}}), años 2000 en adelante."""
    digest = sha256(ruta)
    if digest != sha_esperado:
        raise SystemExit("SHA-256 de %s = %s, esperado %s: abortando." % (ruta, digest, sha_esperado))
    nombres, disponible, valores, leidos = {}, {}, {}, 0
    with open(ruta, newline="", encoding="utf-8") as fh:
        for f in csv.DictReader(fh):
            iso, anio = f["iso_code"].strip(), int(f["year"])
            if anio < INI or not e.clasificar(iso)[0]:
                continue
            nombres[iso] = f["country"].strip()
            celda = f[e.VARIABLE]
            if not celda.strip():
                continue
            disponible.setdefault(iso, set()).add(anio)
            if max_anio_valores is not None and anio <= max_anio_valores:
                valores.setdefault(iso, {})[anio] = _a_numero(celda)
                leidos += 1
    e.log.info("%s sha256=%s valores_leidos=%d (max_anio=%s)", ruta, digest, leidos, max_anio_valores)
    return nombres, disponible, valores


def panel(disponible, fin):
    return e.panel_constante(disponible, sorted(disponible), INI, fin)


def ajustar(R, fin):
    out = {}
    for c in sorted(R):
        aj = e.ajustar_b(R[c], INI, fin, ORIGEN)
        if aj is not None:
            out[c] = aj
    return out


def modo_estructura(args):
    nombres, disponible, _ = leer(args.owid, e.SHA_OWID)
    p24, p25 = panel(disponible, 2024), panel(disponible, FIN_PANEL)
    ruta = args.salida + "_panel.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["iso_code", "country", "panel_2000_2025"])
        for c in p24:
            w.writerow([c, nombres[c], int(c in set(p25))])
    ultimo = max(max(a) for a in disponible.values())
    print(json.dumps({"panel_2000_2024": len(p24), "panel_2000_2025": len(p25), "PRY": "PRY" in p25,
                      "ultimo_anio_con_dato": ultimo, "sha256": sha256(ruta)}, ensure_ascii=False))


def modo_congelar(args):
    nombres, disponible, valores = leer(args.owid, e.SHA_OWID, FIN_PANEL)
    p = panel(disponible, FIN_PANEL)
    R, X = e.construir_R(valores, p, INI)
    bs = ajustar(R, FIN_PANEL)
    top5 = set(sorted(X, key=lambda c: X[c][FIN_PANEL], reverse=True)[:5])
    ruta = args.salida + "_b_congelados.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["iso_code", "country", "b", "r2", "n", "top5_2025"])
        for c, (b, r2, n) in bs.items():
            w.writerow([c, nombres[c], repr(b), repr(r2), n, int(c in top5)])
    print(json.dumps({"panel": len(p), "con_b": len(bs), "b_pos": sum(v[0] > 0 for v in bs.values()),
                      "b_neg": sum(v[0] < 0 for v in bs.values()), "b_ge_1": sum(v[0] >= 1 for v in bs.values()),
                      "top5_2025": sorted(top5), "sha256": sha256(ruta)}, ensure_ascii=False))


def evaluar(b, R, X, perfil, top5, salida, extra):
    res = dict(extra)
    for etiqueta, fuera in (("principal", ()), ("sin_paraguay", ("PRY",)), ("sin_top5", top5)):
        filas, ex = e.poblacion(b, R, X, perfil, excluir=fuera)
        res[etiqueta] = e.correr(filas, ex, perfil, etiqueta)
        e.bis.escribir_detalle("%s_detalle_%s.csv" % (salida, etiqueta), filas, ex)
    with open(salida + "_resultado.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2, ensure_ascii=False)
    print(json.dumps({k: res[k]["veredicto"] for k in ("principal", "sin_paraguay", "sin_top5")},
                     ensure_ascii=False))
    return res


def modo_ensayo(args):
    _, disponible, valores = leer(args.owid, e.SHA_OWID, FIN_PANEL)
    R, X = e.construir_R(valores, panel(disponible, FIN_PANEL), INI)
    b = {c: v[0] for c, v in ajustar(R, 2024).items()}
    top5 = set(sorted(X, key=lambda c: X[c][2024], reverse=True)[:5])
    evaluar(b, R, X, PERFIL_ENSAYO, top5, args.salida, {"exploratorio": True, "perfil": PERFIL_ENSAYO})


def modo_probar(args):
    if not (args.b and args.sha_b and args.contraste and args.sha_contraste):
        raise SystemExit("probar exige --b, --sha-b, --contraste y --sha-contraste.")
    if sha256(args.b) != args.sha_b:
        raise SystemExit("los b no son los congelados: abortando.")
    with open(args.b, newline="", encoding="utf-8") as fh:
        filas_b = list(csv.DictReader(fh))
    b = {f["iso_code"]: float(f["b"]) for f in filas_b}
    top5 = {f["iso_code"] for f in filas_b if f["top5_2025"] == "1"}
    _, disponible, _ = leer(args.contraste, args.sha_contraste)
    p = [c for c in panel(disponible, 2026) if c in b]
    e.log.info("panel del contraste: %d de %d", len(p), len(b))
    if len(p) < MIN_CONTRASTE:
        raise SystemExit("solo %d países del panel tienen 2026 (mínimo %d): no se corre." % (len(p), MIN_CONTRASTE))
    _, _, valores = leer(args.contraste, args.sha_contraste, 2026)
    R, X = e.construir_R(valores, p, INI)
    evaluar({c: b[c] for c in p}, R, X, PERFIL, top5, args.salida,
            {"perfil": PERFIL, "sha256_contraste": args.sha_contraste, "sha256_b": args.sha_b,
             "panel_contraste": p, "perdidos": sorted(set(b) - set(p))})


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("modo", choices=["estructura", "congelar", "ensayo", "probar"])
    ap.add_argument("--salida", required=True, help="prefijo de salida")
    ap.add_argument("--owid", help="owid_energy.csv versionado")
    ap.add_argument("--contraste", help="archivo con el dato anual de 2026 (formato OWID)")
    ap.add_argument("--sha-contraste")
    ap.add_argument("--b", help="CSV de b congelados")
    ap.add_argument("--sha-b")
    args = ap.parse_args(argv)
    if args.modo != "probar" and not args.owid:
        raise SystemExit("el modo %s exige --owid." % args.modo)
    e.log = configurar_log(nombre="energia_h3ep", log_dir=os.path.dirname(os.path.abspath(args.salida)),
                           log_file=os.path.basename(args.salida) + "_log.txt")
    e.log.info("modo=%s script_sha256=%s", args.modo, sha256(os.path.abspath(__file__)))
    {"estructura": modo_estructura, "congelar": modo_congelar, "ensayo": modo_ensayo,
     "probar": modo_probar}[args.modo](args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
