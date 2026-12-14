# Cómo cortar un release (y que Zenodo lo archive bien)

Zenodo archiva automáticamente cuando se **publica un GitHub Release** (no al
empujar el tag). Toma el título, la versión, los autores y la licencia de
[`.zenodo.json`](.zenodo.json). Los releases v2.7.5 y v2.7.5.1 quedaron en Zenodo
con el título «v2.7.4» porque el tag se cortó antes de actualizar el README y
`CITATION.cff` (y 2.7.2 y 2.7.3 quedaron como «v2.7.1»). Este procedimiento lo
impide.

## Pasos

1. **Rama del release → PR.** En la rama, la versión nueva va en los cuatro
   lugares a la vez: `pyproject.toml`, `CITATION.cff` (`version`, `title`,
   `date-released`), `.zenodo.json` (`version`, `title`) y la cabecera del
   `README.md` (`# Shadow Node Theory (SNT) · vX.Y.Z …`). La prueba
   `test_release_metadatos.py` falla en cualquier PR si no coinciden.
2. **CHANGELOG** con la sección de la versión y su fecha real.
3. **Poner la rama al día con `main`** y, como **último commit** de la rama:

   ```bash
   python code/manifiesto_release.py --generar   # escribe MANIFIESTO_SHA256.txt de HEAD
   git add MANIFIESTO_SHA256.txt && git commit -m "chore: release manifest vX.Y.Z"
   python code/manifiesto_release.py --verificar  # debe decir OK
   ```

   El manifiesto lista el SHA-256 de todos los archivos del commit anterior;
   el commit del manifiesto solo agrega ese archivo, así que el árbol del
   commit final queda cubierto entero (salvo el propio manifiesto).
   Si después cambia cualquier archivo, hay que regenerarlo.
   Si la rama contiene preregistros o adendas, se pone al día **fusionando
   `main` en la rama** (`git merge main`), nunca con rebase: el rebase cambia los
   hashes de los commits que las adendas citan (sello, congelamiento, corrida).
4. **Merge** del PR, con la rama al día con `main`, para que el árbol fusionado
   sea idéntico al verificado. **Los PR que contienen preregistros, adendas o
   corridas confirmatorias se fusionan con merge commit, no con squash**: el
   squash junta sello, congelamiento y corrida en un solo commit y borra de
   `main` el orden sello → corrida, que es lo único que lo acredita cuando no hubo
   sello externo previo (ver `reconstruction_real/preregistro/`
   `ADENDA3_ENERGIA_RESULTADO_2026-12-14.md` §5). Con la rama al día, el árbol del
   merge commit es idéntico al del último commit de la rama y el manifiesto sigue
   valiendo.
5. **Tag sobre el commit ya fusionado** en `main` (el merge commit):
   `git tag -a vX.Y.Z <commit-de-main> -m "vX.Y.Z"` y `git push origin vX.Y.Z`.
6. **Esperar la CI del tag.** El paso «Release gate» corre
   `manifiesto_release.py --verificar`: falla si el tag no coincide con la
   versión o si el manifiesto no coincide con el commit etiquetado.
7. **Solo con la CI del tag en verde**, publicar el GitHub Release desde ese
   tag. Zenodo crea entonces el DOI de la versión.
8. En el release siguiente, anotar el DOI nuevo en el README (tabla de DOIs) y
   en `CITATION.cff` (`identifiers`). El campo `doi` de `CITATION.cff` usa el
   concept DOI `10.5281/zenodo.19027089`, que no cambia.

## Licencias en Zenodo

El campo `license` de `.zenodo.json` admite un solo identificador: registra
MIT (código). Los datos derivados (CC BY 4.0) y los papers y el marco
(CC BY-NC 4.0) conservan sus licencias según [`LICENSE`](LICENSE); la
descripción y las notas del registro de Zenodo lo dicen.
