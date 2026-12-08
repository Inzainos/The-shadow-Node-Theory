# Revisión de Muse — Inconsistencia `sin_filas_break` en H3-BIS retro (2026-12-08)

**Revisor:** Muse (El compadre). **Fecha:** 2026-12-08 ~08:20–08:25 CST.
**Objeto:** H3-BIS retro, `bis_retro_resultado.json` (local,
`~/workspace/snt-taxonomia/bis-congelar/`), script
`reconstruction_real/code/bis_h3_prueba.py`, log
`reconstruction_real/logs/bis_h3_prueba_log.txt`, ADENDA1/ADENDA2 BIS.
**Hallazgo de Claude (a revisar):** el nulo AR(1) usa n=205 y la población
tiene n=206 en la variante `sin_filas_break`.

## Veredicto

**INCONSISTENCIA CONFIRMADA, MECANISMO IDENTIFICADO, IMPACTO MATERIAL NULO.**
El veredicto de H3-BIS retro no cambia: **no concluyente** en las cuatro
variantes. No hace falta re-correr el retro; basta registrar la divulgación
en la adenda. La regla de muestra emparejada debe quedar fijada en la adenda
de H3-BIS-P **antes** de descargar 2026-Q4.

## Números verificados (del JSON local, re-medidos)

| Variante | n_pob | n_nulo | acc_b | acc_obs nulo | p_AR1 | Veredicto |
|---|---|---|---|---|---|---|
| primaria | 206 | 206 | 0.4417 | 0.4417 | 0.015 | no concluyente |
| sin_top5 | 201 | 201 | 0.4428 | 0.4428 | 0.02 | no concluyente |
| declarantes_constantes | 205 | 205 | 0.4634 | 0.4634 | 0.0065 | no concluyente |
| sin_filas_break | 206 | **205** | 0.4417 | **0.4439** | 0.0075 | no concluyente |

Solo `sin_filas_break` tiene n_pob ≠ n_nulo. Ambas precisiones son 91
aciertos: 91/206 = 0.4417 (población) y 91/205 = 0.4439 (nulo).

## Mecanismo (causa raíz, verificada en la matriz)

La contraparte que se cae del nulo es **CUW (Curazao)**:

- En primaria, la serie de CUW hasta 2019 tiene **10 puntos** (2010–2019).
- El punto de **2010 existe solo por filas «B: Break»**: 2010-Q4 de GBR
  (3,348.0), GGY (3.0) y NLD (5,702.0), las tres marcadas «B: Break».
- Al quitar las filas break, la serie de CUW queda en **9 puntos**
  (2011–2019), por debajo de `N_MIN = 10` (`bis_h3_prueba.py`, filtro en
  `nulo_ar1`), así que el nulo la excluye.
- La población la conserva: solo exige R en 2019 (base) y en 2025
  (prueba), y ambas sobreviven (R_base = 0.000308).
- CUW es un **fallo del modelo**: b = −3.799 (predice baja), obs = +1
  (subió). Es la única contraparte con serie < 10 puntos tras quitar
  breaks (las siguientes más cortas: FSM 13, MNE 13, SRB 14, TUV 14).

El filtro del nulo (`len(pts) >= N_MIN` y `R_base > 0`) se aplica sobre
la serie **de la variante**, mientras que la población no exige longitud
mínima de serie. Ahí nace la discrepancia.

## Réplica y corrección (cómputo propio)

- **Réplica exacta del análisis original** (`analizar`, mismo flujo de
  rng, semilla 20261208): n=206, acc_b=0.4417, nulo_n=205, p=0.0075.
  Los números reportados se reproducen al decimal.
- **p corregido (n=206, CUW con parámetros AR(1) de su serie primaria)**:
  p = **0.006**, media del nulo 0.3618 (original 0.3613). La diferencia
  con el p reportado (0.0075) es **0.0015, dentro del ruido Monte Carlo**
  (EE ≈ 0.0019 con 2,000 réplicas para p ≈ 0.0075).
- **Dirección del sesgo:** el p reportado es ligeramente
  **conservador** (0.0075 > 0.006), no favorecedor. Mi primera intuición
  (que al quitar un fallo el p se veía mejor) era incorrecta: al corregir
  con el mismo flujo de rng, el p baja, no sube, y el movimiento es ruido.

## Recomendación

1. **Retro (ya fusionado, PR #123):** no re-correr. Registrar en la
   adenda: «en `sin_filas_break` el nulo AR(1) se calculó sobre n=205
   (CUW excluida por serie de 9 puntos tras quitar breaks) mientras
   acc_b se reporta sobre n=206; p corregido a n=206 es 0.006; el
   veredicto no cambia».
2. **H3-BIS-P (antes de descargar 2026-Q4):** fijar en su adenda la
   **regla de muestra emparejada**: el nulo se calcula sobre exactamente
   la misma población que la estadística reportada. Opción recomendada
   (A): excluir de la población de cada variante las contrapartes con
   menos de 10 puntos en la serie de esa variante (en retro, eso habría
   dejado `sin_filas_break` en n=205, acc_b=0.4439, p=0.0075, todo
   consistente, sin tocar el nulo). Opción (B): mantener n=206 con un
   fallback documentado para los parámetros AR(1) (serie primaria).
   La opción A es más limpia y no exige cambiar el código del nulo.
3. **General:** toda variante debe reportar `n_pob` y `n_nulo` juntos;
   si difieren, la adenda lo explica con la contraparte y el motivo.

## Archivos y reproducibilidad

- JSON: `~/workspace/snt-taxonomia/bis-congelar/bis_retro_resultado.json`
- Detalles: `bis_retro_detalle_<variante>.csv` (4 archivos, mismo dir.)
- b congelados: `reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv`
  (SHA-256 `76fe604d…97cd8`, ADENDA2)
- Matriz: `~/workspace/snt-taxonomia/datasets-nuevos-dominios/finanzas/bis/bis-lbs-transfronterizo.csv`
  (SHA-256 `bd8b7206…629e3`, verificado por el script)
- La réplica y la corrección se corrieron con el script local sin
  modificarlo; el parche del nulo fue solo un cálculo aparte, no un
  cambio al archivo.
