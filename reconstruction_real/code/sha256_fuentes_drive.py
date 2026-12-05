#!/usr/bin/env python3
"""Calcula el SHA-256 de las fuentes de Drive que sostienen términos B/C.

Para qué sirve
--------------
`docs/FUENTES_DRIVE_SHA256.md` registra las fuentes que viven fuera del
repo (Drive del autor) y de las que depende `docs/GLOSARIO_SNT.md`. Este
script lo corre quien tenga la COPIA ORIGINAL de esos archivos (el hash de
una copia editada o redactada no sirve) y genera las filas del manifiesto.
No publica el contenido de los archivos: solo nombre, tamaño y SHA-256.

Uso
---
    python reconstruction_real/code/sha256_fuentes_drive.py RUTA [RUTA ...]
    python reconstruction_real/code/sha256_fuentes_drive.py ~/workspace/snt-taxonomia \
        --salida filas_sha256.md

Cada RUTA es un archivo o un directorio (se recorre solo el primer nivel
y las subcarpetas, sin seguir enlaces simbólicos).

Salida
------
- Filas de tabla Markdown `| archivo | bytes | sha256 |` en stdout o en
  --salida.
- Log en reconstruction_real/logs/sha256_fuentes_drive_log.txt (no se
  versiona).
"""
import argparse
import logging
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.insert(0, RAIZ)
from snt import configurar_log as _configurar_log  # noqa: E402
from snt.utils import sha256  # noqa: E402

LOG_DIR = os.path.join(SCRIPT_DIR, "..", "logs")
log = logging.getLogger("sha256_fuentes_drive")


def listar_archivos(rutas):
    """Expande archivos y directorios a una lista ordenada de archivos."""
    archivos = []
    for ruta in rutas:
        ruta = os.path.expanduser(ruta)
        if os.path.isfile(ruta):
            archivos.append(ruta)
        elif os.path.isdir(ruta):
            for base, _dirs, nombres in os.walk(ruta, followlinks=False):
                for nombre in nombres:
                    archivos.append(os.path.join(base, nombre))
        else:
            log.error("No existe: %s", ruta)
    return sorted(set(archivos))


def filas_manifiesto(archivos):
    """Devuelve (filas, errores): una fila Markdown por archivo legible."""
    filas, errores = [], 0
    for ruta in archivos:
        try:
            tam = os.path.getsize(ruta)
            digest = sha256(ruta)
        except OSError as exc:
            log.error("No se pudo leer %s: %s", ruta, exc)
            errores += 1
            continue
        nombre = os.path.basename(ruta)
        log.info("%-60s %10d bytes  %s", nombre, tam, digest)
        filas.append("| `%s` | %d | `%s` |" % (nombre, tam, digest))
    return filas, errores


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("rutas", nargs="+", help="archivos o directorios")
    ap.add_argument("--salida", help="archivo Markdown de salida")
    args = ap.parse_args(argv)

    _configurar_log(nombre="sha256_fuentes_drive", log_dir=LOG_DIR,
                    log_file="sha256_fuentes_drive_log.txt")
    archivos = listar_archivos(args.rutas)
    log.info("Archivos a procesar: %d", len(archivos))
    filas, errores = filas_manifiesto(archivos)
    texto = "\n".join(filas) + ("\n" if filas else "")
    if args.salida:
        with open(args.salida, "w", encoding="utf-8") as fh:
            fh.write(texto)
        log.info("Filas escritas en %s", args.salida)
    else:
        sys.stdout.write(texto)
    log.info("Listo: %d filas, %d errores", len(filas), errores)
    return 1 if errores or not filas else 0


if __name__ == "__main__":
    sys.exit(main())
