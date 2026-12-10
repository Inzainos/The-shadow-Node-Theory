# Ítem 5 — Medios: inventario GDELT / Paraguay

**Orden:** Cierre de huecos del Capitán, 2026-12-10. Tarea 5 de 5 (Medios).
**Reglas aplicadas:** solo recuperación e inventario. Ningún análisis SNT nuevo. Ninguna descarga en masa y ningún scraping: solo sondeos pequeños a la DOC API (7 llamadas). Lo no encontrado se reporta como no encontrado; no se sustituyen datos faltantes.
**Fecha del sondeo:** 2026-12-10, 09:54–10:10 UTC (03:54–04:10 CST).
**Evidencia bruta:** `sondeo-llamada1-count-429.txt` … `sondeo-llamada7-artlist-7d.txt` en este mismo directorio (headers + cuerpo completos, con SHA-256 en §2.2).

## 1. Inventario local previo (lo que YA existe)

### 1.1 Único slot GDELT descargado: 2026-11-07 06:00 UTC (ventana de 15 minutos)

Ubicación: `~/workspace/snt-taxonomia/datasets-nuevos-dominios/medios/`

| Archivo | Bytes | SHA-256 (calculado 2026-12-10) | MD5 (lastupdate.txt, verificado 2026-11-07) | Filas |
|---|---|---|---|---|
| `20261107060000.export.CSV` | 209.640 | `fba2444ac5ce52d8e9aaac8808a7423bec32454dd1a0e278a3ec56e7f29a7a61` | — | 510 |
| `20261107060000.export.CSV.zip` | 32.876 | `91f4998efe9f8649756784fca2ce8bf9b1dcd79c48f51ba9aba0d5dbc4e6de9f` | `762e1d4291c37ffae19d52f8fe604c52` | — |
| `20261107060000.mentions.CSV` | 388.084 | `412408721012964aa896bf167c849827d902b0e5f17098339e9f97087ae2f2da` | — | 1.768 |
| `20261107060000.mentions.CSV.zip` | 53.978 | `1491dfc7fdda0ae045119a39db0597dc6929ce30314cf019ad988408542b0084` | `beaab410acd2f1487667fea84e26913f` | — |
| `20261107060000.gkg.csv` | 7.246.369 | `37e0e12a8d9c317c8358079cfff7aca3924a7eb4fb6571f7379adf6b0c69c1d0` | — | 573 |
| `20261107060000.gkg.csv.zip` | 2.343.149 | `a5d8e3cf0fc40e49c33a4b7f62b01bd75e872a5b0328ccfbf7162d8fafa5a519` | `79a79c2510f576aff4f44e2e0baded04` | — |
| `PROCEDENCIA-gdelt-20261107060000.md` | 2.286 | `83aa326be76b2f2f118a4ed88ad365edcb506fed149c15502458628edd8dfeb2` | — | — |
| `lastupdate.txt` | 319 | `3772ee8e7e6ff3add281a682ce96a43b7625bb72d88c6913cd3848be32141895` | — | — |

- **Paraguay en este slot: 0 filas** (0 con ActionGeo_CountryCode PY en export; 0 menciones de «paraguay» en GKG). Verificado 2026-11-07, registrado en `PROCEDENCIA-gdelt-20261107060000.md`.
- Formato: TSV sin encabezado. Events 61 columnas, Mentions 16, GKG 27. Slots cada 15 minutos (`YYYYMMDDHHMMSS`).
- Fuente: GDELT Project 2.0 — https://data.gdeltproject.org/gdeltv2/ . Licencia: uso libre con fines de investigación (citar GDELT Project).
- Nota operativa registrada: `masterfilelist.txt` es de 128 MB — no descargarla nunca en un temporizador; los slots se piden por fecha/hora directas.

### 1.2 Plantilla de Medios (nombres, sin medición)

Fuente: `drive-descargado-2026-12-04/taxonomia-por-dominio-llenada-2026-11-10.md`, §4 Medios.

| Elemento | Llenado | Estado |
|---|---|---|
| Flujo | Atención y legitimidad | ACORDADO (Elán, msg `7054b77f`) |
| Hub (instancias) | ABC, Nación, canal grande | EJEMPLO NOMBRADO — sin medición |
| Sombra (casos) | Cuenta anónima; canal de WhatsApp; página que replica sin firmar | EJEMPLO NOMBRADO — sin dataset ni medición |
| Puente (casos) | Influencer que traduce lo del hub a su comunidad y cobra por eso | EJEMPLO NOMBRADO — sin medición (D-06: depende de Media Cloud, cuenta de Elán) |

**Análisis SNT del dominio Medios: NO existe** (`medios-analisis-previos-2026-12-07.md`: sin `medios-snt.md`, sin R(t), sin ajustes de b, sin hubs medidos). **No hay cuenta Media Cloud** (`estado-snt.md:322`: «Medios espera la cuenta Media Cloud»). La sombra (WhatsApp, cuentas anónimas) no tiene dataset en GDELT.

### 1.3 Intento DOC API previo (2026-11-07): 429 en ambas llamadas

Registrado en `PROCEDENCIA-gdelt-20261107060000.md` y en `medios-analisis-previos-2026-12-07.md` §1.1: GDELT DOC API 2.0 (`api.gdeltproject.org/api/v2/doc/doc`, artlist + timelinevol, query «Paraguay», ventana 3 meses) devolvió **HTTP 429 en ambas llamadas el 2026-11-07** (límite de peticiones). No se reintentó. Quedó como vía para la muestra Paraguay (máx. 250 registros por llamada, ventana 3 meses), a ejecutar con pausa entre llamadas.

## 2. Sondeo DOC API 2026-12-10 (7 llamadas pequeñas, espaciadas)

Endpoint: `https://api.gdeltproject.org/api/v2/doc/doc`. Método: `curl -i` (headers + cuerpo). Sin clave (la API no la pide). Latencia por llamada: 11,5–14,9 s.

### 2.1 Tabla de llamadas

| # | Hora UTC (CST) | Espera previa | Consulta exacta | HTTP | Resultado |
|---|---|---|---|---|---|
| 1 | 09:54:05 (03:54:05) | — | `query=Paraguay&mode=count&timespan=3months&format=json` | **429** | Too Many Requests (444 B) |
| 2 | 09:55:33 (03:55:33) | 60 s | misma que 1 | 200 | `Invalid mode.` (204 B) |
| 3 | 09:56:25 (03:56:25) | 30 s | `query=Paraguay&mode=timelinevol&timespan=3months&format=json` | 200 | cuerpo `{}` (2 B) |
| 4 | 09:57:20 (03:57:20) | 30 s | `query=Paraguay&mode=artlist&timespan=3months&maxrecords=5&format=json` | **429** | Too Many Requests (444 B) |
| 5 | 10:02:52 (04:02:52) | 300 s | `query=Paraguay&mode=timelinevol&timespan=1month&format=json` | 200 | cuerpo `{}` (2 B) |
| 6 | 10:05:17 (04:05:17) | 120 s | `query=Paraguay&mode=TimelineVolRaw&startdatetime=20261203000000&enddatetime=20261210000000&format=json` | **429** | Too Many Requests (444 B) |
| 7 | 10:10:42 (04:10:42) | 300 s | `query=Paraguay&mode=artlist&timespan=7d&maxrecords=5&sort=datedesc&format=json` | **429** | Too Many Requests (444 B) |

Total descargado en el sondeo: 7 respuestas pequeñas (~2 KB de cuerpos JSON/texto + 4 × 444 B de mensaje 429). Ninguna descarga en masa, ningún scraping.

### 2.2 Evidencia bruta (headers + cuerpo completos)

| Archivo | Bytes | SHA-256 |
|---|---|---|
| `sondeo-llamada1-count-429.txt` | 597 | `37ed4be89ffde17c118a65eb72fc9b3dcba306931ceca5424f6993708c1b6a4d` |
| `sondeo-llamada2-count.txt` | 507 | `24f1cb41f71b50219cc84144104c0b3c0a0346d8e29c11f0d7209a9deda34466` |
| `sondeo-llamada3-timelinevol.txt` | 319 | `3ae172cac982d49b19e0db3006d2b6abe461cda53856611eb8c1ac5a3fed1542` |
| `sondeo-llamada4-artlist.txt` | 597 | `87d72a16a438bcc5eaee2f6f383c97cb77f6b2a7d313f000a3cddd9079ffb304` |
| `sondeo-llamada5-timelinevol-1mes.txt` | 319 | `6ed1205f0bf3cd606a7d553939b3bceedb432d2b00a7ec2fcb7f3b1a8f1abcb6` |
| `sondeo-llamada6-timelinevolraw-7d.txt` | 597 | `039cb75e168f71f6aedd5be044c85e920909c9d7baa763a9b8be9f7d35d306fe` |
| `sondeo-llamada7-artlist-7d.txt` | 597 | `de096b72b1447f4b33c158d1e82452f44e6af7aa90fd80611bc66d4db7695fb2` |

## 3. Comportamiento del HTTP 429 (medido)

- **Frecuencia en este sondeo: 4 de 7 llamadas (57 %) → 429.** Llamadas 1, 4, 6 y 7.
- **No depende de mi espaciamiento.** Los 429 llegaron tras esperas de 30 s, 30 s, 120 s y 300 s; los 200 llegaron tras esperas de 60 s, 30 s y 300 s. No hay correlación entre espera y resultado. La explicación consistente es que el límite es **por dirección IP de salida compartida** (el proxy de esta caja): el cupo lo consumen también otros usuarios/procesos detrás de la misma IP. Esto coincide con reportes de terceros (200 y 429 alternados aun con ~10 s de separación) y con el intento del 2026-11-07 (429 en ambas llamadas).
- **No hay bloqueo sostenido medible.** Un 429 fue seguido por un 200 ~74 s después (llamada 1 → 2), y un 200 fue seguido por un 429 ~45 s después (llamada 3 → 4). No se observó una ventana de bloqueo con duración fija; el throttle es intermitente, por petición, no un baneo temporal. **Duración del bloqueo: no determinada (no se observó bloqueo sostenido).**
- **Headers del 429 (idénticos en los 4 casos):** `HTTP/1.1 429 Too Many Requests`, `Date`, `Server: GDELT Server`, `Content-Length: 444`. **No trae `Retry-After` ni ningún header `X-RateLimit-*` ni `Content-Type`.**
- **Texto del cuerpo 429 (444 bytes, íntegro):** «Please limit requests to one every 5 seconds or contact kalev.leetaru5@gmail.com for larger queries. All high-traffic users should switch to our ngrams dataset: https://blog.gdeltproject.org/using-the-new-web-ngrams-dataset-to-find-relevant-coverage/. For trend analysis, please see our daily newsletter briefings: https://blog.gdeltproject.org/announcing-our-new-daily-todays-trends-on-capitol-hill-todays-media-trends-newsletter-briefings/.»
- **La regla que prescribe GDELT es 1 petición cada 5 segundos.** Desde esta IP compartida, cumplirla no basta: hubo 429 con 300 s de espera.
- **Persistencia:** el mismo mensaje 429 ya apareció el 2026-11-07 (ambas llamadas) y el 2026-12-10 (4 de 7). El problema no es nuevo ni transitorio de un día.

## 4. Ventana con cobertura y slots con Paraguay > 0 filas: NO determinados en este sondeo

- **`mode=count` NO existe.** La llamada 2 devolvió HTTP 200 con el texto `Invalid mode.` El modo de conteo por intervalo en la DOC API es `TimelineVolRaw` (conteos crudos por intervalo), no `count`.
- **`mode=timelinevol` devolvió `{}` vacío dos veces** (ventanas 3 meses y 1 mes, llamadas 3 y 5). Sin serie temporal, **no se pueden contar los intervalos (slots) con Paraguay > 0 filas**. El `{}` vacío es un comportamiento documentado de la API (los modos discrepan entre sí: una misma consulta puede dar una línea temporal poblada en un modo y `{}` en otro), así que **no se puede leer como «cero cobertura»**: es «sin dato», no «cero».
- **`mode=artlist` nunca tuvo éxito en este sondeo** (2 intentos, llamadas 4 y 7, ambos 429). No se obtuvo ninguna muestra de artículos de Paraguay.
- **`mode=TimelineVolRaw` (conteos crudos, ventana explícita 2026-12-03–2026-12-10) tampoco tuvo éxito** (llamada 6, 429).
- **Resultado neto: ventana con cobertura = no determinada; slots con Paraguay > 0 filas = no contables con este sondeo.** No se inventa ningún número.
- Lo que dicen los docs sobre ventanas (no medido aquí, solo referencia para el próximo intento): ArtList cubre solo los últimos 3 meses; los modos de línea temporal llegan hasta el 2017-01-01. Pasos de la línea temporal: 15 minutos (< 72 h), por hora (hasta 1 semana), por día (más de 1 semana). ArtList devuelve 75 registros por defecto, máx. 250 por llamada.

## 5. Qué haría falta para contar los slots (sin hacerlo — falta confirmación del Capitán)

Dos vías, ninguna ejecutada:

1. **DOC API `TimelineVolRaw` desde una IP no compartida** (o con reintentos espaciados durante horas, aceptando ~50 % de 429 por llamada). Consulta exacta propuesta: `query=Paraguay&mode=TimelineVolRaw&startdatetime=YYYYMMDDHHMMSS&enddatetime=YYYYMMDDHHMMSS&format=json`. Cada punto de la serie es un intervalo; los de valor > 0 son los slots con Paraguay. Ventana máxima útil para ArtList: 3 meses; para líneas temporales: desde 2017-01-01.
2. **Archivos bulk GDELT 2.0 (ruta ya probada el 2026-11-07).** Descargar slots por fecha/hora directa desde `https://data.gdeltproject.org/gdeltv2/` y contar los que tengan Paraguay (ActionGeo_CountryCode `PY` en export; `paraguay` en GKG). Tamaños medidos en el slot 2026-11-07 06:00 UTC (por slot, comprimidos): export 32.876 B, mentions 53.978 B, GKG 2.343.149 B — total 2.430.003 B/slot. A razón de esos tamaños, un día completo (96 slots) de los tres archivos serían ~233 MB; los tamaños varían por hora, es orden de magnitud, no medida. **Esto es descarga en masa y NO se hizo: requiere confirmación del Capitán.**

## 6. Límites y no hecho

- No se descargó ningún slot nuevo, ningún corpus, ningún artículo. Solo 7 llamadas pequeñas a la DOC API.
- No se corrió ningún análisis SNT nuevo (sin R(t), sin ajustes de b, sin hubs).
- No se tocó la plantilla de Medios ni ningún otro archivo fuera de este directorio.
- La ventana con cobertura y el conteo de slots con Paraguay > 0 quedan como **no determinados** hasta que exista una vía que devuelva datos (DOC API desde IP no compartida, o bulk con confirmación del Capitán).
