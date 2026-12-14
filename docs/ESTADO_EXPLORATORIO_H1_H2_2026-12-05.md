# Estado — resultados exploratorios H1 y H2 (2012–2025)

**Fecha:** 2026-12-05 · **Estatus: EXPLORATORIO, sin valor de contraste** (preregistro de Estado §4: estos años ya se vieron). Calculado con `reconstruction_real/code/estado_exploratorio_h1_h2.py` sobre las tablas de Muse (`NOTA_TABLAS_ESTADO_2026-12-05.md`). **No incluye 2026**: es un corte parcial (ene–ago) y no es comparable.

## Entradas

| Tabla (de Muse) | Bytes | SHA-256 |
|---|---|---|
| `estado_series_R_2012_2026.csv` | 139402 | `0ef1384206c272c6ff096c23fbfe67e044ea5c572d11be4186ae77951c7ee0c2` |
| `estado_licitado_por_entidad_anio.csv` | 302954 | `49d26f031ff11eec0c1be978878a19bf7ede0470d80d1b8badd53ad32f779bff` |

Comprobaciones hechas aquí sobre esas tablas: los hashes coinciden con los de la nota de Muse; los totales anuales de licitado coinciden con `docs/estado-snt.md` (p. ej. 2025: Gs 24.98 billones); R recalculado desde el licitado coincide con la serie (diferencia relativa máxima 2.6e-4, por el redondeo a 12 decimales); `R_ultimo` del CSV congelado coincide con la serie en las 372 entidades. Las tablas no están en el repo; se guardan con Muse y en Drive.

## H1 — estabilidad del núcleo (τ de Kendall entre años consecutivos)

| Par | Entidades comunes | τ | Mismo top-3 |
|---|---|---|---|
| 2012-2013 | 27 | 0.3447 | False |
| 2013-2014 | 149 | 0.4051 | False |
| 2014-2015 | 181 | 0.4756 | False |
| 2015-2016 | 181 | 0.4617 | False |
| 2016-2017 | 230 | 0.4947 | False |
| 2017-2018 | 242 | 0.5033 | True |
| 2018-2019 | 249 | 0.4319 | True |
| 2019-2020 | 261 | 0.3990 | True |
| 2020-2021 | 269 | 0.4770 | True |
| 2021-2022 | 282 | 0.5228 | True |
| 2022-2023 | 110 | 0.5402 | True |
| 2023-2024 | 93 | 0.5562 | True |
| 2024-2025 | 184 | 0.5181 | True |

- El top-3 es el mismo conjunto de entidades de 2017-2018 en adelante (siete pares seguidos); antes cambia de composición cada año.
- τ va de 0.34 a 0.56 y nunca llega a 0.70. Con el umbral que el preregistro había propuesto para H1 (τ ≥ 0.70), esto habría sido «no se sostiene». Como H1 es exploratoria, no hay veredicto; **si algún día se convierte en confirmatoria por adenda, el umbral se tiene que fijar de nuevo antes de mirar 2026 y justificarse por qué τ ≈ 0.5 es lo esperable, no por lo que salió aquí** (cambiarlo a la medida de este resultado sería ajustar el criterio a los datos).

## H2 — porción municipal del licitado por año

| Año | Municipalidades con licitado | Porción municipal (%) |
|---|---|---|
| 2012 | 8 | 0.06 |
| 2013 | 145 | 18.05 |
| 2014 | 181 | 9.62 |
| 2015 | 169 | 8.70 |
| 2016 | 207 | 12.65 |
| 2017 | 225 | 8.63 |
| 2018 | 216 | 5.28 |
| 2019 | 218 | 3.45 |
| 2020 | 208 | 2.66 |
| 2021 | 193 | 10.72 |
| 2022 | 216 | 4.24 |
| 2023 | 32 | 5.54 |
| 2024 | 92 | 2.43 |
| 2025 | 232 | 5.73 |

- 2025: 5.73 % (262 municipalidades), consistente con el 5.35 % de las 191 con n ≥ 8 y con la cifra de `estado-snt.md` (diferencia de redondeo documentada por Muse).
- La serie no es estable: 18.05 % en 2013, 12.65 % en 2016, 10.72 % en 2021 y 0.06 % en 2012. El umbral del preregistro (< 15 %) se habría roto en 2013. Los años tempranos tienen pocas entidades en el registro (el bulk 2010–2022 es parcial), así que no se interpreta como cambio de régimen sin revisar la cobertura de cada año.
- Por esa variabilidad, lo hallado en 2025 (5.35 %) no es un valor típico de la serie sino un punto de ella.

## Prueba de humo de H3 (sin 2026)

Se corrió `estado_h3_prueba.py` con las series truncadas a 2025, solo para verificar que el script lee las tablas reales. Resultado esperado y correcto: población primaria n = 0 con 232 excluidas («sin tenders en el release 2026»). La sensibilidad (que cuenta los ausentes como R₂₀₂₆ = 0) da cifras sin sentido porque no hay 2026; **no son un resultado y no se registran**. No se usó ningún dato de 2026.

## Fe de erratas (2026-12-14)

Al anclar estas cifras en `reconstruction_real/claims.yaml` se regeneraron las dos tablas desde `reconstruction_real/data/estado_paraguay/estado_licitado_por_entidad_anio.csv` (SHA-256 sin cambios) y coinciden con las de arriba. Dos frases del texto no coinciden con sus propias tablas; las tablas son las correctas y el texto original se conserva como registro:

- **H1:** «siete pares seguidos» → son **8** pares con el mismo top-3, de 2017-2018 a 2024-2025 (la tabla marca `True` en los ocho).
- **H2:** «2025: 5.73 % (262 municipalidades)» → son **232** municipalidades con licitado en 2025 (columna «Municipalidades con licitado» de la tabla y `estado_exploratorio_h2.csv`).

Las tablas quedan versionadas en `reconstruction_real/data/estado_paraguay/estado_exploratorio_h1.csv` y `_h2.csv` (incluyen la fila 2026 que produce el script; no se usa) y `reconstruction_real/tests/test_estado_h1_h2_real.py` exige que se regeneren byte a byte.
