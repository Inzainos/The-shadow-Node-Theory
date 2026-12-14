#!/usr/bin/env python3
"""Manifiesto SHA-256 del árbol versionado y coherencia de versión del release.

Por qué existe: el tag v2.7.5.1 se cortó antes de actualizar README y
CITATION.cff, y Zenodo registró ese release (y v2.7.5) con el título «v2.7.4».
Este módulo da dos candados:

1. ``versiones()``: la versión declarada en ``pyproject.toml``, ``CITATION.cff``,
   ``.zenodo.json`` y la cabecera de ``README.md`` debe ser la misma; si el
   ref de CI es un tag, también el tag (con o sin «v» inicial).
2. ``MANIFIESTO_SHA256.txt``: SHA-256 de TODOS los archivos versionados en un
   commit (salvo el propio manifiesto), calculado sobre el contenido del
   commit (``git cat-file``), no del árbol de trabajo. Así no le afectan los
   archivos que la CI regenera (p. ej. ``build_aco_v29.py`` reescribe dos
   figuras) ni las conversiones de fin de línea.

Uso:
    python code/manifiesto_release.py --generar      # escribe el manifiesto de HEAD
    python code/manifiesto_release.py --verificar    # compara con HEAD (estricto)
    python code/manifiesto_release.py --versiones    # solo coherencia de versión

El manifiesto se genera como ÚLTIMO commit de la rama del release, después de
rebasar sobre main, y el tag se crea sobre el commit fusionado. Ver RELEASING.md.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MANIFIESTO = "MANIFIESTO_SHA256.txt"


def _git(*args, entrada=None):
    return subprocess.run(["git", *args], cwd=RAIZ, input=entrada,
                          capture_output=True, check=True).stdout


def hashes_commit(commit="HEAD"):
    """{ruta: sha256} de los blobs versionados en `commit`, sin el manifiesto."""
    filas = _git("ls-tree", "-r", "-z", "--full-tree", commit).split(b"\0")
    blobs = []
    for fila in filas:
        if not fila:
            continue
        meta, ruta = fila.split(b"\t", 1)
        _modo, tipo, oid = meta.split()
        if tipo != b"blob":  # submódulos (commit) no tienen contenido aquí
            continue
        ruta = ruta.decode("utf-8")
        if ruta != MANIFIESTO:
            blobs.append((ruta, oid.decode()))
    salida = _git("cat-file", "--batch",
                  entrada="".join(f"{oid}\n" for _, oid in blobs).encode())
    resultado, pos = {}, 0
    for ruta, oid in blobs:
        fin = salida.index(b"\n", pos)
        cab = salida[pos:fin].split()
        assert cab[0].decode() == oid, (ruta, cab)
        tam = int(cab[2])
        contenido = salida[fin + 1:fin + 1 + tam]
        resultado[ruta] = hashlib.sha256(contenido).hexdigest()
        pos = fin + 1 + tam + 1
    return resultado


def versiones(raiz=RAIZ):
    """{fuente: versión} de los cuatro archivos que declaran la versión."""
    def leer(nombre):
        with open(os.path.join(raiz, nombre), encoding="utf-8") as fh:
            return fh.read()

    out = {}
    m = re.search(r'^version\s*=\s*"([^"]+)"', leer("pyproject.toml"), re.M)
    out["pyproject.toml"] = m.group(1) if m else None
    m = re.search(r'^version:\s*"?([^"\n]+)"?\s*$', leer("CITATION.cff"), re.M)
    out["CITATION.cff"] = m.group(1).strip() if m else None
    out[".zenodo.json"] = json.loads(leer(".zenodo.json")).get("version")
    m = re.match(r"#[^\n]*?·\s*v(\d+(?:\.\d+)+)", leer("README.md"))
    out["README.md"] = m.group(1) if m else None
    return out


def titulos_con_version(raiz=RAIZ):
    """Versiones citadas en los títulos de CITATION.cff y .zenodo.json."""
    with open(os.path.join(raiz, "CITATION.cff"), encoding="utf-8") as fh:
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', fh.read(), re.M)
    with open(os.path.join(raiz, ".zenodo.json"), encoding="utf-8") as fh:
        z = json.load(fh).get("title", "")
    patron = r"v(\d+(?:\.\d+)+)"
    return {"CITATION.cff:title": re.findall(patron, m.group(1) if m else ""),
            ".zenodo.json:title": re.findall(patron, z)}


def tag_ci():
    """Nombre del tag si la CI corre sobre un tag; None en otro caso."""
    if os.environ.get("GITHUB_REF_TYPE") == "tag":
        return os.environ.get("GITHUB_REF_NAME")
    ref = os.environ.get("GITHUB_REF", "")
    return ref[len("refs/tags/"):] if ref.startswith("refs/tags/") else None


def problemas_version(raiz=RAIZ, tag=None):
    vs = versiones(raiz)
    errores = []
    if None in vs.values() or len(set(vs.values())) != 1:
        errores.append(f"versiones distintas o ausentes: {vs}")
    base = vs["pyproject.toml"]
    for fuente, citadas in titulos_con_version(raiz).items():
        if citadas != [base]:
            errores.append(f"{fuente} cita {citadas}, se esperaba [{base!r}]")
    if tag is not None and tag.lstrip("v") != base:
        errores.append(f"tag {tag!r} no coincide con la versión {base!r}")
    return errores


def leer_manifiesto(raiz=RAIZ):
    version, hashes = None, {}
    with open(os.path.join(raiz, MANIFIESTO), encoding="utf-8") as fh:
        for linea in fh:
            linea = linea.rstrip("\n")
            if linea.startswith("# version:"):
                version = linea.split(":", 1)[1].strip()
            elif linea and not linea.startswith("#"):
                sha, ruta = linea.split("  ", 1)
                hashes[ruta] = sha
    return version, hashes


def generar(commit="HEAD", raiz=RAIZ):
    version = versiones(raiz)["pyproject.toml"]
    hashes = hashes_commit(commit)
    lineas = [
        "# Manifiesto SHA-256 del árbol versionado — Shadow Node Theory",
        f"# version: {version}",
        f"# archivos: {len(hashes)} (todos los versionados salvo este manifiesto)",
        "# Contenido del commit (git cat-file), no del árbol de trabajo.",
        "# Generado con: python code/manifiesto_release.py --generar",
        "# Verificar con: python code/manifiesto_release.py --verificar",
    ] + [f"{hashes[r]}  {r}" for r in sorted(hashes)]
    with open(os.path.join(raiz, MANIFIESTO), "w", encoding="utf-8",
              newline="\n") as fh:
        fh.write("\n".join(lineas) + "\n")
    return version, len(hashes)


def problemas_manifiesto(commit="HEAD", raiz=RAIZ):
    version, declarados = leer_manifiesto(raiz)
    errores = []
    actual = versiones(raiz)["pyproject.toml"]
    if version != actual:
        errores.append(f"manifiesto de la versión {version!r}, pyproject {actual!r}")
    reales = hashes_commit(commit)
    faltan = sorted(set(reales) - set(declarados))
    sobran = sorted(set(declarados) - set(reales))
    distintos = sorted(r for r in set(reales) & set(declarados)
                       if reales[r] != declarados[r])
    for nombre, lista in (("sin listar", faltan), ("listados y ausentes", sobran),
                          ("con hash distinto", distintos)):
        if lista:
            errores.append(f"{len(lista)} archivos {nombre}: {lista[:10]}")
    return errores


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--generar", action="store_true")
    g.add_argument("--verificar", action="store_true")
    g.add_argument("--versiones", action="store_true")
    ap.add_argument("--commit", default="HEAD")
    a = ap.parse_args(argv)
    if a.generar:
        version, n = generar(a.commit)
        print(f"{MANIFIESTO}: versión {version}, {n} archivos de {a.commit}")
        return 0
    errores = problemas_version(tag=tag_ci())
    if a.verificar:
        errores += problemas_manifiesto(a.commit)
    for e in errores:
        print("ERROR:", e)
    print("OK" if not errores else f"{len(errores)} problema(s)")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
