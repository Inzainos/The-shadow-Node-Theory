# Adenda 1 al preregistro del BIS — mapeo de columnas, exclusiones y script

**Fecha:** 2026-12-08 · **Responde a:** §2 («Orden de trabajo», paso 2) de `PREREGISTRO_BIS_FINANZAS_2026-12-07.md`, sellado en el commit `57b9621f89b4436755a40c446fac4ae939d138bb` (PR #119). El texto original no se toca (append-only).

**Qué se miró para escribir esto:** solo la estructura de `bis-lbs-transfronterizo.csv` que reportó Muse (nombres de columnas, listas de declarantes y contrapartes, valores de `obs_status` con sus conteos). Ningún valor de `valor_usd_millones` y ningún R ni b se ha calculado ni visto.

## 1. Archivo de entrada

- `finanzas/bis/bis-lbs-transfronterizo.csv`: 55 614 649 B, 680 583 filas de datos, SHA-256 `bd8b7206519bd78df51ef62bbfb6cf849b96a8c9c68718b8463a3587afc629e3` (el del manifiesto `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`; el script aborta si no coincide).
- Columnas: `rep_iso3`, `rep_nombre`, `cp_iso3`, `cp_nombre`, `posicion`, `posicion_nombre`, `trimestre`, `valor_usd_millones`, `obs_status`.
- 31 declarantes (`rep_iso3`); 212 contrapartes (`cp_iso3`): 211 países o territorios y 1 agregado (`WLD`). 106 trimestres, de 2000-Q1 a 2026-Q2.

## 2. Mapeo que fija el script

- **Posición:** solo `posicion = claims` («Total claims»). `pasivo` no se usa.
- **Trimestre:** solo `AAAA-Q4`; el año es el de `trimestre`.
- **Contrapartes excluidas:** `WLD` (único agregado). Las 211 restantes son elegibles; entran a la población las que tengan b (n ≥ 10 años con R > 0 en el ajuste).
- **Filas descartadas:** `rep_iso3 = cp_iso3` (si existen), y celdas con `valor_usd_millones` vacío (no se imputan).
- **X_c(año):** suma de `valor_usd_millones` sobre todos los declarantes para esa contraparte y año. **T(año):** suma de X_c sobre las contrapartes elegibles. R_c = X_c / (T − X_c).
- Los territorios que son a la vez declarantes y contrapartes (GGY, IMN, JEY, HKG, MAC, TWN, etc.) siguen la misma regla; no se tratan aparte.

## 3. Lo que el preregistro no decía

- **`obs_status`:** 25 275 filas llevan «B: Break» (ruptura de serie) y 655 308, «A: Normal value». **La población primaria usa ambas** (los breaks se conservan, porque quitarlos borra celdas sin saber por qué se marcó la ruptura). La sensibilidad **`sin_filas_break`** las descarta y se reporta sin que decida el veredicto.
- **Declarantes constantes (sensibilidad):** un declarante cuenta como presente en un año si tiene al menos una celda con valor en el Q4 de ese año; son «constantes» los presentes en todos los Q4 desde 2000 hasta el año de prueba. La lista resultante se guarda en el resultado.
- **Sin cinco mayores (sensibilidad):** se excluyen USA, GBR, FRA, CYM y DEU como contrapartes (los cinco deudores de §1 del preregistro).

## 4. Script

- `reconstruction_real/code/bis_h3_prueba.py`, SHA-256 `653ccf322b0dcac66f738915ce343a47b181356f87001c5034d371b21bf74a65` (versión de `main` tras el PR #120; 11 pruebas en `reconstruction_real/tests/test_bis_h3_prueba.py`, todas con matriz sintética).
- Modo `congelar`: descarta al leer cualquier fila posterior a 2019 (perfil `retro`) y escribe los b. Modo `probar`: exige `--sha-b`, el SHA-256 del CSV de b que se registre en la adenda 2, y aborta si no coincide.
- Semilla 20261208, 2000 réplicas del nulo AR(1), 10 000 de bootstrap, φ acotado a [0; 0,995]. Si cambia cualquier línea del script después de este commit, el cambio es una adenda y el resultado anterior se reporta igual.

## 5. Orden que sigue (nada de esto se ha hecho)

1. Muse corre, desde una copia limpia del repo y con la matriz verificada:
   `python reconstruction_real/code/bis_h3_prueba.py congelar --perfil retro --matriz <ruta>/bis-lbs-transfronterizo.csv --salida <prefijo>`
   y entrega `<prefijo>_b_congelados.csv`, su SHA-256 y el log.
2. Una **adenda 2** registra ese SHA-256, el número de contrapartes con b y la fecha; antes de eso no se corre `probar`.
3. Solo entonces se corre `probar --perfil retro` con `--b` y `--sha-b`, una vez, y se reporta el resultado con las tres líneas base y las sensibilidades, pase lo que pase.
4. Para la réplica H3-BIS-P (2026-Q4): perfil `prosp`, adenda propia antes de descargar el archivo nuevo.

## 6. Qué no se puede cambiar ahora

El mapeo de §2, la regla de breaks de §3 y el script de §4. Todo cambio, por adenda con fecha y motivo.
