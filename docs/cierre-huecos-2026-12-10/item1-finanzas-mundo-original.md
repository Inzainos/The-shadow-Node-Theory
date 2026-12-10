# Ítem 1 — Búsqueda del original `finanzas-mundo-snt.md`

**Orden:** Cierre de huecos del Capitán, 2026-12-10. Solo recuperación e inventario. Sin análisis SNT nuevo.
**Fecha del reporte:** 2026-12-10 ~04:00 CST (America/Mexico_City).
**Hash declarado (2026-11-07):** SHA-256 `b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978`
**MD5 declarado (misma cabecera):** `f26ef328d479325173e7d491aa2bf24b`

El hash declarado está escrito dentro de las propias copias, línea 7 de la cabecera de registro:

```
# sha256 original: b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978
```

y el MD5 en la línea 6 (`# md5 original: f26ef328d479325173e7d491aa2bf24b`).
La cabecera afirma: «SIN CAMBIOS respecto al original. Cuerpo intacto; solo se añadió esta cabecera.» (8 líneas: 7 de comentario + 1 línea `#` en blanco).

---

## 1. Veredicto principal

**Ningún archivo completo en disco ni en Drive coincide con el hash declarado `b10a8989…` como archivo íntegro.** Dicho explícitamente, como pide la orden.

**Pero el original SÍ es recuperable y quedó verificado:** el cuerpo de las copias del 2026-11-09, sin la cabecera de registro de 8 líneas, produce EXACTAMENTE los dos hashes declarados (SHA-256 `b10a8989…` y MD5 `f26ef328…`). La afirmación de la cabecera es verdadera para las copias del 2026-11-09.

El original reconstruido quedó guardado, con sus bytes puros y sin cabecera añadida (para que su hash siga siendo el declarado):

- `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md`
- 34,188 bytes · 258 líneas · SHA-256 `b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978` · MD5 `f26ef328d479325173e7d491aa2bf24b`
- Derivado de `~/workspace/ueno-correccion-2026-11-09/finanzas-mundo-snt.md` quitando las líneas 1–8. Verificado byte a byte (`diff` vacío) contra la fuente y con ambos hashes recalculados después de escribir el archivo.

Esto resuelve la «discrepancia sin resolver» del documento `~/workspace/snt-repo/docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md` (que el 2026-12-07 concluyó «original no encontrado» sin probar la hipótesis de quitar la cabecera): la copia de registro del 2026-11-09 SÍ conserva el cuerpo del original.

---

## 2. Copias encontradas del archivo `.md` (5 locales + 1 en Drive)

Búsqueda por nombre `finanzas-mundo-snt*` en todo `~/workspace`: 12 coincidencias en total (5 archivos `.md`, 3 `.json` de verificación, 2 `.csv` de valores, 2 directorios). Ninguna copia íntegra coincide con `b10a8989…`.

| # | Ruta | Bytes | Líneas | SHA-256 | Fecha (mtime, CST) | Coincide |
|---|---|---|---|---|---|---|
| 1 | `~/workspace/ueno-correccion-2026-11-09/finanzas-mundo-snt.md` | 34,643 | 266 | `d866540ceee1b73ba24873f119f34863259e2ce080d57b7935ca9adb3078800a` | 2026-11-09 12:41:57 | NO (íntregra) — **su cuerpo sin cabecera SÍ da `b10a8989…`** |
| 2 | `~/workspace/ueno-push-2026-11-09/docs/ueno-2026-11-07/finanzas-mundo-snt.md` | 34,643 | 266 | `d866540ceee1b73ba24873f119f34863259e2ce080d57b7935ca9adb3078800a` | 2026-11-09 12:45:34 | NO — byte-idéntica a la #1 (mismo SHA) |
| 3 | `~/workspace/ueno-correccion-v31-2026-11-09/docs/ueno-2026-11-07/finanzas-mundo-snt.md` | 34,650 | 266 | `0cdd5e2ae0732a9c762357e46ac601e0a31d26d9dd82e394a5f86d433caba41a` | 2026-11-09 13:21:33 | NO (íntregra) — **su cuerpo sin cabecera SÍ da `b10a8989…`** |
| 4 | `~/workspace/snt-repo/docs/ueno-2026-11-07/finanzas-mundo-snt.md` | 35,430 | 268 | `168e504801f4116817a99b6666460cc4ee129a5c13d01badc60e0932a7dc27cb` | 2026-12-08 03:03:55 | NO — copia de registro del repo (HEAD) |
| 5 | `~/workspace/snt-taxonomia/finanzas-mundo-descargado-2026-12-07/finanzas-mundo-snt.md` | 37,516 | 263 | `a4b9b158b18cf32a65d0fae76ab4969437200570832af632df241ca069ab984e` | 2026-12-07 17:41:02 | NO — copia descargada de Drive |
| 6 | Drive: `Respaldos Fractal Core / SNT / finanzas-mundo-snt.md` (id `1x4npSEwXqrC3vfa3TTyLTWhsAl62hvxR`) | 37,516 | 263 | `a4b9b158b18cf32a65d0fae76ab4969437200570832af632df241ca069ab984e` | modificado 2026-11-21 19:40:40 | NO — idéntica a la #5 (mismo SHA; la #5 es su descarga) |

Notas por copia:

- **#1, #2, #3 (2026-11-09):** las tres llevan la cabecera de registro con el hash declarado. #1 y #2 son byte-idénticas. #3 difiere solo en la línea 2 de la cabecera (`# Archivo original: docs/ueno-2026-11-07/...` vs `snt-taxonomia/...`, +7 bytes); **los cuerpos de #1 y #3 son byte-idénticos** (`diff` vacío tras quitar la cabecera).
- **#4 (repo, HEAD):** copia de registro vigente. Su cuerpo fue editado el 2026-12-04 (renombre «luz» → «costo de visibilidad» + Nota 2026-12-04, commits `008afae`/`a7edce6`); por eso ya no reproduce el original.
- **#5/#6 (Drive):** NO tienen cabecera de registro; empiezan directo con `# Finanzas-mundo: …`. No son el original: son el original **más las correcciones del 2026-11-10** (C-01 nota de desviación luz/hub/puente, C-03 niveles hub, C-02 verificación b_R 143/143, C-10 años de provisiones/crédito, C-11 Islas Caimán y Puerto Rico). Por eso son más grandes (37,516 B, 263 líneas) que el original (34,188 B, 258 líneas).

---

## 3. Prueba de la cabecera (quitar las 8 líneas y hashear)

| Fuente (quitando líneas 1–8) | SHA-256 resultante | MD5 resultante | ¿Es el original? |
|---|---|---|---|
| #1 copia 2026-11-09 (`ueno-correccion-2026-11-09`) | `b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978` | `f26ef328d479325173e7d491aa2bf24b` | **SÍ — ambos hashes coinciden** |
| #3 copia v31 (`ueno-correccion-v31-2026-11-09`) | `b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978` | `f26ef328d479325173e7d491aa2bf24b` | **SÍ — ambos hashes coinciden** |
| #4 repo HEAD (`snt-repo`, 2026-12-08) | `464b30eb8946ecde8f44f20fc09a0ea28cec7b03d205ed33848d844a40147ac7` | `38591e97513f45f5a76ee7583d514567` | NO (cuerpo editado 2026-12-04) |
| #6 Drive (37,516 B, sin cabecera) | `8939c188a60d372b0e73ba9c4567791318f9e386644717769c5fe4c65430c75a` | `873dafe9c76351edca568706f0e24512` | NO (prueba sin sentido: no tiene cabecera que quitar; es el original + correcciones 2026-11-10) |
| Quitando solo 7 líneas de #1 (control) | `66136b97ec12461ee813b28035dedf66ad61a1071fad7b90308c6b42aba084f1` | `c305f58edd04fe1a5ec1b6fba53e068b` | NO — la cabecera son 8 líneas, no 7 |

El original reconstruido empieza con `# Finanzas-mundo: la Teoría del Nodo Sombra aplicada al sistema bancario mundial` y tiene 258 líneas.

---

## 4. Historial git del repo SNT (`~/workspace/snt-repo/`, rama `main`, HEAD `7c3cb9d`)

El hash declarado `b10a8989…` **no es un objeto válido en el repo** (`git cat-file -t b10a8989…` → «Not a valid object name»). Ninguna versión en el historial tiene ese hash como contenido. Contenido (SHA-256 del contenido extraído) por commit de `docs/ueno-2026-11-07/finanzas-mundo-snt.md`:

| Commit | Fecha | Asunto | Bytes | SHA-256 del contenido |
|---|---|---|---|---|
| `ed0e130` | 2026-11-09 | Ueno Bank v3 corregida (7 nov 2026) + auditoria completa | 34,643 | `d866540ceee1b73ba24873f119f34863259e2ce080d57b7935ca9adb3078800a` (= copia #1/#2) |
| `2c82bfd` | 2026-11-09 | Ueno v3.1 corrige auditoria de Claude | 34,650 | `0cdd5e2ae0732a9c762357e46ac601e0a31d26d9dd82e394a5f86d433caba41a` (= copia #3) |
| `5262487` | 2026-11-09 | comentarios de Mole, auditoria rama v3 | 34,650 | `0cdd5e2ae0732a9c762357e46ac601e0a31d26d9dd82e394a5f86d433caba41a` |
| `ab05601` | 2026-12-03 | caveats ASI, 5-Event Wall, tela LOO, friction rho | 34,788 | `87cbc711b37f1e168b7a48e0ddaaf8c184b809bc20d94f2d17b66c4ee15f7e49` |
| `388ebeb` | 2026-12-04 | glosario SNT A/B/C, taxonomías, salvedades | 34,788 | `87cbc711b37f1e168b7a48e0ddaaf8c184b809bc20d94f2d17b66c4ee15f7e49` |
| `a7edce6` | 2026-12-04 | rename 'luz de costo' to 'costo de visibilidad' | 35,430 | `168e504801f4116817a99b6666460cc4ee129a5c13d01badc60e0932a7dc27cb` (= copia #4) |
| `008afae` | 2026-12-04 | renombre luz→costo de visibilidad, manifiesto SHA-256 (#109) | 35,430 | `168e504801f4116817a99b6666460cc4ee129a5c13d01badc60e0932a7dc27cb` (= copia #4, HEAD) |

Nota: los IDs de blob de git son SHA-1 del objeto, no SHA-256 del contenido; por eso se extrajo el contenido de cada commit y se hasheó con `sha256sum`. El `git status` del archivo está limpio (la copia #4 es exactamente el HEAD).

---

## 5. Lugares buscados donde NO se encontró

- `~/workspace/sentinel-omega/`: **no encontrado** (la búsqueda por nombre en todo `~/workspace` no devolvió nada ahí).
- `~/workspace/user/` (incluye `files/`, `media_library/`): **no encontrado**.
- `~` fuera de `~/workspace` (hasta profundidad 3): **no encontrado**.
- Historial git de `~/workspace/snt-repo/`: **no encontrado** (el hash declarado no es objeto git ni contenido de ninguna versión; ver §4).
- Drive, búsqueda por nombre exacto `finanzas-mundo-snt.md` (trashed=false): **una sola coincidencia**, la copia #6 (37,516 B, `a4b9b158…`), que no es el original.
- La cadena `b10a8989…` sí aparece como texto dentro de archivos (grep en `~/workspace`, solo `.md`/`.json`/`.txt`/`.csv`): en las copias #1–#4 (su cabecera, línea 7), en `~/workspace/snt-repo/docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md`, en `~/workspace/snt-taxonomia/finanzas-analisis-previos-2026-12-07.md`, en `~/workspace/snt-taxonomia/finanzas-mundo-descargado-2026-12-07/REPORTE_FINANZAS_MUNDO_2026-12-07.md` y en un log de herramienta (`~/workspace/agents/866973c5-d88f-45a8-8f84-f34aa7f6e10c/tool-output/exec-call_01a2546c956575178e5e8dad73acb516.json`). En todos los casos es el hash **declarado**, no el hash del archivo que lo contiene.

---

## 6. Archivos relacionados encontrados (no son copias del `.md`)

| Ruta | Bytes | SHA-256 | Fecha (mtime, CST) |
|---|---|---|---|
| `~/workspace/snt-taxonomia/bis-congelar/finanzas-mundo-snt-verificacion.json` | 24,996 | `45fee9bc89e498560fe280f42184ee10e7b573493ac0268f79c4bcf009512f97` | 2026-12-08 08:56:39 |
| `~/workspace/browser_downloads/node-session-9f1acd03-3638-4c8b-8b09-f1889551e483/browser-download-20261208T145527.718129374Z-0-finanzas-mundo-snt-verificacion.json` | 24,996 | `45fee9bc89e498560fe280f42184ee10e7b573493ac0268f79c4bcf009512f97` | 2026-12-08 08:55:27 |
| `~/workspace/snt-taxonomia/finanzas-mundo-descargado-2026-12-07/repro/finanzas-mundo-snt-verificacion.json` | 9,468 | `6822afe7dfe1fec490c537f79daf26dc49031b6186edf6d9e1b233b8493b49c9` | 2026-12-07 17:43:12 |

Las dos copias de 24,996 B son byte-idénticas entre sí (mismo SHA). La de 9,468 B es una versión distinta (más chica). Los `.csv` de valores (`finanzas-mundo-snt-valores.csv`) existen en `finanzas-mundo-descargado-2026-12-07/` (23,409 B) y en su `repro/`, y en `~/workspace/snt-repo/reconstruction_real/data/finanzas_mundo/`; no se hashearon aquí porque no son el documento buscado (el ítem 2 cubre los artefactos de verificación).

---

## 7. Relación con la investigación previa (2026-12-07)

- `~/workspace/snt-taxonomia/finanzas-mundo-descargado-2026-12-07/REPORTE_FINANZAS_MUNDO_2026-12-07.md` y `~/workspace/snt-repo/docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md` ya habían concluido el 2026-12-07 que el original declarado no aparecía como archivo íntegro. Esta búsqueda independiente (2026-12-10) confirma ese resultado con los mismos hashes para las copias #1–#6.
- Lo nuevo de este ítem: la prueba de quitar la cabecera (§3), que la investigación del 2026-12-07 no hizo. Esa prueba **verifica** la afirmación de la cabecera para las copias del 2026-11-09 y **recupera los bytes del original** (34,188 B, ambos hashes coinciden). La discrepancia queda cerrada para esas copias; lo que sigue sin aparecer es un archivo íntegro con ese hash, que ya no hace falta porque los bytes están verificados.

---

## 8. Archivos de esta entrega

- Reporte (este archivo): `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/item1-finanzas-mundo-original.md`
- Original reconstruido y verificado (bytes puros, sin cabecera añadida): `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md` — 34,188 B, SHA-256 `b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978`, MD5 `f26ef328d479325173e7d491aa2bf24b`
- Copia de trabajo en `/tmp` (efímera, se puede borrar): `/tmp/finanzas-mundo-snt-drive.md` (descarga de Drive para el hash) y `/tmp/original-reconstruido.md` (intermedio, ya copiado a su destino final).
