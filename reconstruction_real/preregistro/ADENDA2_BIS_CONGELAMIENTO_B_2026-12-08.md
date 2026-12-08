# Adenda 2 al preregistro del BIS — b congelados (perfil retro)

**Fecha:** 2026-12-08 · **Responde a:** §3 («Congelamiento») de `PREREGISTRO_BIS_FINANZAS_2026-12-07.md` y §5 de `ADENDA1_BIS_MAPEO_Y_SCRIPT_2026-12-08.md`. El texto original y la adenda 1 no se tocan (append-only).

## 1. Archivo congelado

- `reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv`, 9 768 B, saltos de línea CRLF (los que escribe el script).
- **SHA-256: `76fe604d4e1395435a7ab6c4d90098e72fac97855b81b22ba251261165397cd8`.** Es el que reportó Muse al correrlo y el que Claude recalculó sobre la copia recibida y sobre la copia del repo (coinciden). Una regla de `.gitattributes` (`-text`) impide que git normalice los saltos de línea de ese archivo.
- Generado por `python reconstruction_real/code/bis_h3_prueba.py congelar --perfil retro` (script SHA-256 `653ccf322b0dcac66f738915ce343a47b181356f87001c5034d371b21bf74a65`, el de la adenda 1) sobre `bis-lbs-transfronterizo.csv` (SHA-256 `bd8b7206…629e3`, que el script verifica). Muse reporta 55 029 celdas usadas de las 680 583 filas; ese conteo es de su log, no recalculado aquí.
- Ventana de ajuste 2000–2019 (stock del 4.º trimestre), t = año − 1999, n ≥ 10.

## 2. Contenido (recalculado por Claude desde el CSV)

- **206 contrapartes con b** (de 211 países o territorios elegibles; las 5 restantes no llegaron a 10 años con R > 0). `WLD` no está.
- **124 con b > 0, 82 con b < 0, 0 con b = 0.** 18 con b ≥ 1 (banda descriptiva, no prueba de superlinealidad).
- n por contraparte: 189 con n = 20 y 17 con n entre 10 y 19. Las de n pequeño tienen b extremos (por ejemplo CUW n = 10, PLW n = 18, TUV n = 14). No se quita ni se corrige ninguna: H3-BIS usa solo el signo de b.

## 3. Qué se vio y qué no

- Se vieron los 206 b y su R² (son de la ventana de ajuste, ya congelados). **No se ha visto ni calculado ningún valor de 2020–2025**: el modo `congelar` descarta esas filas al leer, y ni Muse ni Claude las abrieron.
- La población final de H3-BIS (contrapartes con R en 2019 y 2025) y la clase mayoritaria observada **no se conocen todavía**.

## 4. Siguiente paso

Se corre **una vez**, desde una copia limpia de `main` y con ese CSV:

`python reconstruction_real/code/bis_h3_prueba.py probar --perfil retro --matriz <ruta>/bis-lbs-transfronterizo.csv --salida <prefijo> --b reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv --sha-b 76fe604d4e1395435a7ab6c4d90098e72fac97855b81b22ba251261165397cd8`

Se reporta el resultado de la población primaria con n, exclusiones, IC95 y las tres líneas base, y las tres sensibilidades (sin los cinco mayores, declarantes constantes, sin filas break), con los fallos con la misma prominencia que los aciertos. Si el script falla o aborta, se reporta el error tal cual y no se modifica sin adenda.

## 5. Qué no cambia

Hipótesis, estadístico, líneas base, criterio y script quedan como en el preregistro y la adenda 1.
