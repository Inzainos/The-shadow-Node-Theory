# Ítem 8 — Medios: ventana fijada con descarga bulk GDELT 2.0

**Orden:** Cierre de huecos del Capitán, 2026-12-10. Tarea 8 (ventana de Medios).
**Autorización:** descarga masiva GDELT autorizada por el Capitán el 2026-12-10 ~04:12 CST.
**Reglas aplicadas:** solo recuperación e inventario. Ningún análisis SNT nuevo. Lo no encontrado se reporta como no encontrado; no se sustituyen datos faltantes.
**Fecha de ejecución:** 2026-12-10, 10:14–10:27 UTC (04:14–04:27 CST).
**Método:** reporte ítem 5 (`item5-medios-gdelt.md`, §5), ruta bulk ya probada el 2026-11-07. Solo archivos export (`.export.CSV.zip`); no se descargaron mentions ni GKG porque el conteo no los exigió.

## 1. Ventana fijada de Medios

**2026-11-10 10:15 UTC → 2026-12-10 10:15 UTC (30 días, 2.881 slots de 15 minutos).**

- Cobertura medida **todos los días** de la ventana (mínimo 1 slot con Paraguay por día: 2026-11-29 y 2026-12-06).
- No hizo falta extender la ventana: la cobertura es sostenida en los 30 días (límite autorizado: 90 días).
- Días parciales por los bordes de la ventana: 2026-11-10 con 55 slots (desde las 10:15 UTC) y 2026-12-10 con 42 slots (hasta las 10:15 UTC). Los 29 días intermedios tienen 96 slots cada uno.
- Último slot según `lastupdate.txt` al iniciar: `20261210101500` (verificado 10:13 UTC); al terminar la descarga ya marcaba `20261210103000`.

## 2. Corrección de código: PY no es el código de Paraguay en GDELT (medido)

El método del ítem 5 suponía `ActionGeo_CountryCode == 'PY'`. **Ese conteo dio 0 porque PY no es un código válido en esos campos.** Verificación empírica en los datos descargados:

- Los campos geográficos de GDELT 2.0 usan **FIPS 10-4**: el campo 54 trae valores `AJ` (Azerbaiyán en FIPS; en ISO sería AZ), `AS` (Australia en FIPS; en ISO sería AU) y `CH` (China en FIPS; en ISO sería CN). **Paraguay en FIPS es `PA`.**
- Los campos de actor usan **ISO alfa-3**: fila verificada (slot `20261110111500`, evento 1332376458) con `Actor1Code=PRY`, `Actor1Name=PARAGUAY`, `Actor1CountryCode=PRY` y `ActionGeo_CountryCode=PA`, `ActionGeo_FullName=Paraguay`.
- Por eso el primer conteo de esta tarea (con `PY`) dio 0/0 en los 2.881 slots: es un artefacto del código, no una medición de cobertura. El conteo válido es con `PA` (geo) y `PRY` (actor), y es el que se reporta abajo.
- El slot previo del 2026-11-07 06:00 UTC se re-verificó con los códigos correctos: **0 en todos los criterios** (0 PA en geo, 0 PRY en actor, 0 menciones de «paraguay» en el texto). Su registro de «0 filas» se mantiene.

Criterios por fila (export TSV, 61 columnas, sin encabezado):
- **pa_actiongeo:** campo 54 (ActionGeo_CountryCode) == `PA` — criterio principal, mismo que el del 2026-11-07.
- **pa_any_geo:** alguno de los campos 38/46/54 (Actor1Geo/Actor2Geo/ActionGeo CountryCode) == `PA`.
- **pa_actor:** alguno de los campos 8/18 (Actor1CountryCode/Actor2CountryCode) == `PRY`.
- **text_paraguay:** la línea contiene «paraguay» (insensible a mayúsculas).

Nota: las filas dentro de un slot pueden traer `SQLDATE` anterior (reporte tardío normal de GDELT; p. ej. en el slot `20261210101500` hay 7 filas con SQLDATE 20251210). El slot se cuenta por su ventana de ingesta de 15 minutos (`DATEADDED` = timestamp del slot, verificado en 4 slots muestreados).

## 3. Descarga

- **Archivos:** 2.881 `.export.CSV.zip`, slots `20261110101500` … `20261210101500`, desde `https://data.gdeltproject.org/gdeltv2/`.
- **Bytes descargados:** 189.859.678 (suma del log de descarga).
- **No obtenidos:** 0. Todos los slots devolvieron HTTP 200 con ZIP válido (magic bytes `PK\x03\x04`, tamaño > 1.000 B); 3 reintentos por slot, 16 hilos, 459 s en total.
- **Total en disco del directorio `gdelt-bulk/`:** 190.387.281 B (zips + scripts + logs + manifiesto + agregación).
- **Manifiesto por slot** (nombre, bytes, SHA-256, filas totales, filas PA por criterio, estado): `gdelt-bulk/manifest-gdelt-30d.csv`, 2.882 líneas (2.881 + encabezado), SHA-256 `a0bc9a08250fda4ded7cbb9ccd88d05caaf059c7697ce3cc4146622ab3fe9330`.
- **Agregación diaria:** `gdelt-bulk/agregacion-diaria.csv`, 32 líneas (31 + encabezado), SHA-256 `98b4c27813b1f36e736fb61af6f4991aaaff791f93ddc30ed7ced5fdc3cfa42a`.
- Scripts: `gdelt-bulk/download-30d.py` (descarga), `gdelt-bulk/count-30d-v2.py` (conteo corregido). Logs: `download-30d.log`, `download-log.jsonl`, `count-30d-v2.log`.
- Velocidad medida: tras un primer intento lento (~30 s por archivo, calentamiento del proxy), cada archivo descargó en ~0,5 s; 8 en paralelo en 1,7 s.

## 4. Conteo de slots con Paraguay > 0 filas, por día (UTC)

| Fecha | Slots | ActionGeo PA > 0 | Cualquier geo PA > 0 | Actor PRY > 0 | Texto «paraguay» > 0 | Filas totales | Filas PA (ActionGeo) |
|---|---|---|---|---|---|---|---|
| 2026-11-10 | 55 | 13 | 13 | 9 | 14 | 74.864 | 36 |
| 2026-11-11 | 96 | 6 | 7 | 6 | 7 | 118.737 | 25 |
| 2026-11-12 | 96 | 13 | 14 | 9 | 15 | 120.768 | 61 |
| 2026-11-13 | 96 | 8 | 9 | 7 | 9 | 111.095 | 29 |
| 2026-11-14 | 96 | 5 | 6 | 4 | 6 | 74.232 | 45 |
| 2026-11-15 | 96 | 2 | 2 | 1 | 2 | 61.540 | 11 |
| 2026-11-16 | 96 | 9 | 10 | 8 | 10 | 107.963 | 23 |
| 2026-11-17 | 96 | 7 | 7 | 10 | 10 | 127.432 | 37 |
| 2026-11-18 | 96 | 10 | 12 | 9 | 12 | 128.905 | 44 |
| 2026-11-19 | 96 | 8 | 8 | 6 | 9 | 130.634 | 43 |
| 2026-11-20 | 96 | 5 | 5 | 3 | 5 | 119.392 | 17 |
| 2026-11-21 | 96 | 3 | 3 | 2 | 3 | 73.341 | 13 |
| 2026-11-22 | 96 | 2 | 2 | 2 | 2 | 59.805 | 10 |
| 2026-11-23 | 96 | 3 | 3 | 2 | 4 | 101.301 | 8 |
| 2026-11-24 | 96 | 7 | 7 | 5 | 8 | 112.458 | 24 |
| 2026-11-25 | 96 | 5 | 6 | 4 | 6 | 116.928 | 25 |
| 2026-11-26 | 96 | 7 | 8 | 9 | 9 | 95.311 | 49 |
| 2026-11-27 | 96 | 6 | 7 | 7 | 7 | 88.137 | 22 |
| 2026-11-28 | 96 | 6 | 6 | 3 | 6 | 62.526 | 19 |
| 2026-11-29 | 96 | 1 | 1 | 2 | 1 | 56.566 | 10 |
| 2026-11-30 | 96 | 3 | 4 | 8 | 4 | 96.259 | 31 |
| 2026-12-01 | 96 | 13 | 13 | 17 | 14 | 117.151 | 68 |
| 2026-12-02 | 96 | 14 | 15 | 16 | 18 | 112.725 | 78 |
| 2026-12-03 | 96 | 9 | 10 | 11 | 11 | 116.455 | 60 |
| 2026-12-04 | 96 | 5 | 8 | 7 | 8 | 108.705 | 34 |
| 2026-12-05 | 96 | 2 | 4 | 3 | 4 | 73.417 | 5 |
| 2026-12-06 | 96 | 1 | 2 | 2 | 2 | 61.700 | 2 |
| 2026-12-07 | 96 | 5 | 6 | 6 | 6 | 104.187 | 24 |
| 2026-12-08 | 96 | 3 | 4 | 4 | 4 | 115.643 | 15 |
| 2026-12-09 | 96 | 12 | 12 | 9 | 15 | 113.552 | 23 |
| 2026-12-10 | 42 | 2 | 2 | 4 | 5 | 47.394 | 8 |

## 5. Totales

| Medida | Valor |
|---|---|
| Slots revisados | 2.881 |
| Filas totales revisadas | 3.009.123 |
| Slots con ActionGeo PA > 0 | **195 (6,8 %)** |
| Slots con cualquier geo PA > 0 | 216 (7,5 %) |
| Slots con actor PRY > 0 | 195 (6,8 %) |
| Slots con texto «paraguay» > 0 | 236 (8,2 %) |
| Filas con ActionGeo PA | 899 |
| Filas con cualquier geo PA | 1.163 |
| Filas con actor PRY | 876 |
| Filas con texto «paraguay» | 1.715 |

Lectura (solo inventario): Paraguay aparece en GDELT export todos los días de la ventana, en una minoría de slots (6,8 % por ActionGeo). El día con más slots con Paraguay fue 2026-12-02 (14 por ActionGeo, 18 por texto); los días con menos fueron 2026-11-29 y 2026-12-06 (1 slot por ActionGeo cada uno). No se extiende la ventana.

## 6. Verificaciones hechas en esta tarea

- Manifiesto: 2.882 líneas; suma de `rows_total` = 3.009.123; suma de `rows_pa_actiongeo` = 899 (coinciden con el conteo).
- SHA-256 del manifiesto verificados contra disco en 2 slots (`20261110101500`, `20261202000000`): coinciden.
- Muestra de filas PA verificada a mano (slot `20261110111500`, 6 filas PA; `ActionGeo_FullName=Paraguay`, códigos de evento 028/036/046).
- Slot previo 2026-11-07 re-verificado con códigos correctos: 0 en todos los criterios.
- `lastupdate.txt` consultado al inicio (último slot `20261210101500`) y al final (ya `20261210103000`).

## 7. Límites y no hecho

- Solo archivos export. No se descargaron mentions ni GKG (el conteo no los exigió); el criterio de «mención de paraguay en GKG» del ítem 5 no se aplicó a esta ventana.
- No se corrió ningún análisis SNT nuevo (sin R(t), sin ajustes de b, sin hubs, sin series temporales para el marco).
- No se tocó ningún archivo fuera de `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/gdelt-bulk/` salvo este reporte.
- La ventana fijada es de ingesta GDELT (slots de 15 min por `DATEADDED`); las filas dentro de un slot pueden traer fechas de evento anteriores por reporte tardío.
