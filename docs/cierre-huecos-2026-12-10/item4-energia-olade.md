# Ítem 4 — Energía: series separadas de ANDE, Itaipú, Yacyretá y Acaray, y base OLADE

**Tarea 4 de 5 — Orden de cierre de huecos del Capitán (2026-12-10).**
**Fecha del reporte:** 2026-12-10.
**Alcance:** solo recuperación e inventario. No se corrió ningún análisis SNT nuevo. Nada sustituido: lo que no existe o no se pudo obtener se reporta como «no obtenido» con URL y motivo. Cada archivo lleva nombre, bytes, SHA-256 y fecha de hallazgo o descarga.

**Carpeta de entrega:** `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/energia/`

## Respuesta corta

| Serie / base | ¿Existe separada? | ¿Obtenida? | Estado |
|---|---|---|---|
| ANDE — generación por origen (Itaipú / Yacyretá / Acaray / térmicas) | Sí, en Compilación Estadística | Parcial | Compilación 2001–2021 obtenida. Compilación 2005–2025 y Resumen 2021–2025 existen pero sin URL directa localizada (ver §4) |
| Itaipú — generación y suministro | Sí, en Memoria Anual + comunicados mensuales | Parcial | Memoria Anual 2025 obtenida (producción 2025 y tabla mensual 2025). Serie mensual multianual en CSV/XLSX: no localizada como descarga directa |
| Yacyretá — energía mensual | Sí, en PDFs de la EBY | Parcial | Serie mensual obtenida, pero **solo hasta junio de 2012** (archivos de época). Datos posteriores: solo prensa, sin descarga directa |
| Acaray — generación propia | No como serie separada publicada | No | Sus cifras solo aparecen dentro de la ANDE (Memoria / Compilación) y en comunicados mensuales de la ANDE |
| OLADE sieLAC — base de datos energética (27 países, desde 1970) | Sí, pero con registro obligatorio | **No obtenida** | Portal exige registro; no se creó cuenta. API documentada pero las llamadas directas devuelven HTTP 500 |
| OLADE — Reporte mensual de Generación Eléctrica ALC | Sí | Sí | Reporte N.º 10 (datos 2025) obtenido; es regional por fuente, no por central |

## 1. Inventario local — lo que YA existía

Búsqueda en `~/workspace/snt-taxonomia/`, `~/workspace/snt-repo/`, `~/workspace/` en general (archivos de energía, ANDE, Itaipú, Yacyretá, Acaray, OLADE). Hashes recalculados el 2026-12-10; coinciden con el análisis previo `~/workspace/snt-taxonomia/energia-analisis-previos-2026-12-07.md`. No hay otros archivos de series de energía en `~/workspace/snt-repo/data`, `reconstruction_real` ni `drive-descargado-2026-12-04`. (Los matches de «ande» en archivos de Estado son del MEF — ANDE como entidad pública en presupuesto — no series de energía.)

| Archivo | Bytes | SHA-256 | Fecha | Contenido |
|---|---|---|---|---|
| `datasets-nuevos-dominios/energia/owid_energy.csv` | 9,081,888 | `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` | 2026-11-07 | OWID Energy, Paraguay 46 filas 1980–2025; generación 2025 45,35 TWh, hidro 45,11 (99,47%), demanda 29,65, importaciones netas −15,7, per cápita 6.466 kWh. Licencia CC BY 4.0. Origen: https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv. **No distingue ANDE / Itaipú / Yacyretá / Acaray** |
| `datasets-nuevos-dominios/energia/hubenergia-metadatos-generacion-capacidad-consumo.pdf` | 221,501 | `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2` | 2026-11-07 | Metadatos BID/OLADE sieLAC, 10 págs., series 1991–2021, 27 países. **Metadatos, NO la base.** Origen: https://hubenergia.org/sites/default/files/2023-03/Metadatos_%20generaci%C3%B3n%2C%20capacidad%20y%20consumo%20de%20energ%C3%ADa_ES.pdf. La descarga masiva de sieLAC es interactiva (sin URL directa); el PDF del Reporte OLADE 2025 devolvió HTTP 403 el 2026-11-07 (URL no localizada entonces; ver §2, Reporte N.º 10) |
| `datasets-nuevos-dominios/energia/PROCEDENCIA-owid-energy.md` | 1,372 | `2585d8da07844a1222e89f73434c7f97681d8112626d0a83c091d7ab9feb22b3` | 2026-11-07 | Nota de procedencia OWID |
| `datasets-nuevos-dominios/energia/PROCEDENCIA-hubenergia-olade.md` | 1,772 | `1a0b68b2b0d59cb5f647732e8acbd7d89931143959ff58857341686f45717048` | 2026-11-07 | Nota de procedencia hubenergía/OLADE |

## 2. Lo obtenido en esta jornada (descargas 2026-12-10)

Todos HTTP 200, archivos válidos, guardados en `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/energia/`:

| Archivo | Bytes | SHA-256 | Fuente |
|---|---|---|---|
| `eby-yacyreta-energias-mensuales-desde-puesta-en-marcha.pdf` | 1,096,506 | `61ce683c5e04ca8d0c91cf02bfbade8aad6a7b65d5270c29271f014febf7d81d` | https://www.eby.gov.py/wp-content/uploads/2019/12/YacyretaEnergiasMensualesDesdePuestaenMarcha.pdf (página: https://www.eby.gov.py/generacion-de-energia/) |
| `eby-yacyreta-potencias-medias-mensuales-desde-puesta-en-marcha.pdf` | 1,094,764 | `912122ef1136241410e8714003d70e481d3a827544e0edd181bca244d6245c94` | Misma página de generación de la EBY |
| `itaipu-memoria-anual-2025.pdf` | 11,263,028 | `498e60e075cc6c03461dae432cec45a000f2d812dad8d34558cfd11f9bfd6184` | https://www.itaipu.gov.py/wp-content/uploads/2026/08/Memoria-Anual-2025_ES.pdf (enlace «Descargar Memoria Anual 2025» de https://www.itaipu.gov.py/institucional/comunicacion-social/publicaciones/memoria-anual) |
| `ande-compilacion-estadistica-2001-2021.pdf` | 2,409,672 | `e8f628128bf233558656b1c32aa78e7a823a81e2134cef322cae62bc3bdf2bff` | https://www.ande.gov.py/finanzas/2.%20COMPILACION%20ESTADISTICA%202001-2021/ANDE%20-%20Compilacion%20Estadistica%202001-2021.pdf |
| `olade-reporte-generacion-electrica-alc-n10-datos-2025.pdf` | 12,177,467 | `955a1ed180ed226340b3c598a035348484dbc643ac44777701e1e510c6585ef2` | https://www.olade.org/wp-content/uploads/2026/01/Reporte-N10-Generacion-Electrica-ALC-Datos-2025.pdf |

Archivos de evidencia (términos OLADE y API sieLAC), misma carpeta:

| Archivo | Bytes | SHA-256 | Contenido |
|---|---|---|---|
| `sielac-terminos.html` | 24,454 | `48f4e6bc3d5892f02c8977ee11f71f3fb9b7a7ac59e05ed9dae854dafd5d0326` | HTML crudo de los términos de uso OLADE (URL en §5) |
| `sielac-terminos.txt` | 8,763 | `7015c0196512caf85ee3b674925e0eb19800386b68057b00375367da984826a3` | Texto extraído de los términos (base del §5) |
| `sielac-api-root.html` | 5,826 | `7fdb2684bd52f1979d2801586456afd7eaf58dc60cdcaf71e70a4fadba8796c1` | Página raíz de la API sieLAC («SIE - API») |
| `sielac-api-help.html` | 5,901 | `d198d64dbe3ca6d4f0808c11fb83057f4db3f659cc77271bb5e19e9222995248` | Página /Help de la API (endpoints documentados) |
| `sielac-api-probe-api_energyBalance_times.out` | 36 | — | Respuesta a `GET api/energyBalance/times`: HTTP 500 `{"Message":"An error has occurred."}` |
| `sielac-api-probe-api_indicators_types.out` | 36 | — | Respuesta a `GET api/indicators/types`: HTTP 500 `{"Message":"An error has occurred."}` |

### 2.1 EBY — Yacyretá, energías mensuales desde puesta en marcha

- Primera página: «ENERGIA DE YACYRETÁ DESDE PUESTA EN FUNCIONAMIENTO PRIMERA UNIDAD — MENSUALES / ANUALES». «Total desde inicio 226,757,194 MWh», «Año móvil 20,332,866 MWh», «MWh Máximo: 20,866,302 MWh-2011».
- **Cobertura verificada: mensual desde la puesta en marcha (1994) hasta JUNIO DE 2012.** Evidencia: metadatos del PDF — Title «Datos Mensuales UN ARCHIVO a Junio_12 CHY.xls», CreationDate 2012-07-23; las etiquetas de año extraídas del texto llegan solo hasta 2012 (ninguna posterior); el máximo anual es 2011 (2012 es año parcial). El archivo sigue servido en la página actual de generación de la EBY, pero **los datos son de época (junio 2012), no actuales**.
- Serie mensual de Yacyretá obtenida, con ese límite de cobertura.

### 2.2 EBY — Yacyretá, potencias medias mensuales desde puesta en marcha

- «POTENCIA MEDIA MENSUAL DE YACYRETÁ…», «Promedio desde inicio 1,445 MW», «Año móvil 2,315 MW», 3 páginas, mismo origen (junio 2012). Misma cobertura: hasta junio de 2012.

### 2.3 Itaipú — Memoria Anual 2025

- Producción 2025: **72,879 GWh**. Producción acumulada: **3,124,679 GWh**.
- Tabla «ENERGÍA SUMINISTRADA AL PARAGUAY Y BRASIL (GWh) - 2025», mensual, ANDE vs ENBPar: total 2025 **72,447 GWh** (ANDE 25,768; ENBPar 46,679). Ej.: enero 7,289 GWh (ANDE 2,202 / ENBPar 5,087); diciembre 7,515 GWh (ANDE 2,610 / ENBPar 4,906).
- Suministro al Paraguay 2025: 26,4% superior a 2024 (20,383 GWh en 2024). Suministro al Brasil 2025: 0,8% mayor que 2024 (46,329 GWh).
- No se localizó tabla histórica multianual de producción en la extracción de texto (solo 2025 + acumulada + facturación 1985–2025). Existe otra URL de la misma memoria (2026/06/Memoria Anual ITAIPU 2025_Español.pdf), no descargada, probablemente duplicada.

### 2.4 ANDE — Compilación Estadística 2001–2021

- Contiene generación por origen (**Itaipú, Yacyretá, Acaray y térmicas**), balance de energía, transmisión, distribución, comercialización, tarifas, RRHH y finanzas. Dirección de Planificación y Estudios, Depto. de Estudios Estadísticos, julio 2021.
- Es la fuente que **sí separa las cuatro fuentes** (incluida Acaray) en serie anual 2001–2021.

### 2.5 OLADE — Reporte mensual de Generación Eléctrica ALC N.º 10 (datos 2025)

- 9 páginas; creado 2026-01-21. Reporte mensual de generación eléctrica de América Latina y el Caribe, datos a **septiembre de 2025**: generación total ALC 156 TWh en sep 2025; hidroenergía 45,7% del total; índice de renovabilidad 65%.
- **Regional por fuente, no por central ni serie por país**: no es serie de Itaipú/Yacyretá/Acaray. Figuras elaboradas con información del sieLAC – OLADE.
- Este archivo resuelve el reintento del «Reporte OLADE 2025» que el 2026-11-07 devolvió HTTP 403 en una URL nunca localizada: se obtuvo por la ruta de uploads de olade.org (enero 2026).

## 3. Estado por fuente — ¿serie separada? ¿se puede obtener?

### 3.1 ANDE (Administración Nacional de Electricidad, Paraguay)

- **Sí publica series separadas por origen.** La Compilación Estadística (Depto. de Estudios Estadísticos, Dirección de Planificación y Estudios) trae generación por origen — Itaipú, Yacyretá, Acaray y térmicas — además de balance de energía, transmisión, distribución, comercialización, tarifas, RRHH y finanzas.
- **Obtenido:** Compilación Estadística 2001–2021 (§2.4).
- **Existe pero no obtenido:** Compilación Estadística 2004–2024 y **2005–2025**, Resumen Estadístico 2020–2024 y **2021–2025**, Statistical Summary 2020–2024 y 2021–2025 — todos listados en la página de Estados Contables https://www.ande.gov.py/contables.php?cat=3 (índice de búsqueda, consultado 2026-12-10). URL directa no localizada (ver §4).
- **Vía alterna (no descargada como serie):** comunicados mensuales de la ANDE con el desglose por fuente. Ejemplos publicados: octubre 2026 — Itaipú 2,502,587 MWh; Yacyretá 176,398 MWh; Acaray 33,694 MWh. Enero 2026 — Itaipú 2,619,365 MWh; Yacyretá 508,366 MWh; Acaray 95,563 MWh. Son cifras de prensa, no una serie descargable en CSV/XLSX.

### 3.2 Itaipú Binacional

- **Sí publica.** Memoria Anual (obtenida la 2025, §2.3) y comunicados mensuales de la Dirección Técnica Margen Derecha con generación y suministro. Ejemplos: 2025 — 72,879 GWh generados, 36% suministrado al Paraguay; enero–octubre 2026 — 66,071 GWh generados, 24,121 GWh al Paraguay.
- **Serie mensual multianual en CSV/XLSX/API como descarga directa: no localizada.** Lo obtenido es la Memoria Anual 2025 en PDF (tabla mensual solo de 2025 + acumulada histórica).

### 3.3 Yacyretá (Entidad Binacional Yacyretá, EBY)

- **Serie mensual obtenida, pero solo hasta junio de 2012** (§2.1, §2.2). La página de generación de la EBY (https://www.eby.gov.py/generacion-de-energia/) sirve 6 PDFs (caudales, cota, salto, energías mensuales, potencias medias mensuales); los dos de energía son de época (2012).
- **Datos posteriores a 2012: no hay descarga directa.** Las cifras llegan por prensa y por fuentes argentinas de la EBY y CAMMESA. Totales anuales según prensa: 16,071 GWh (2024), 16,103 GWh (2025), 16,778 GWh enero–noviembre 2026. La Tribuna reportó 20,000 GWh brutos anuales 2025 — **discrepancia entre fuentes, sin resolver**. El lado paraguayo es hermético con los datos de generación (ABC: «restricciones del lado paraguayo para difundir este tipo de informaciones»).
- Veredicto: serie separada de Yacyretá **sí existe como publicación, pero desactualizada (hasta junio 2012)**; la serie 2013–2026 no está disponible como descarga directa.

### 3.4 Acaray (Central Hidroeléctrica Acaray)

- **No existe serie separada publicada.** Acaray es central propia de la ANDE y sus cifras aparecen solo dentro de la Memoria Anual / Compilación Estadística de la ANDE y en los comunicados mensuales de la ANDE.
- Cifras localizadas dentro de la ANDE: generación Acaray 2024 — 767,745 MWh; 2023 — 692,119 MWh. Desglose mensual en comunicados ANDE (ej. octubre 2026: 33,694 MWh; enero 2026: 95,563 MWh).
- Veredicto: serie separada de Acaray **no obtenible como publicación propia**; la única vía es extraerla de los documentos de la ANDE (la Compilación 2001–2021 ya obtenida la trae en serie anual).

### 3.5 OLADE — sieLAC (Sistema de Información Energética de Latinoamérica y el Caribe)

- Portal: https://sielac.olade.org/. Base con datos desde 1970 hasta la actualidad (balances, GEI, indicadores, oferta/demanda, precios, reservas, potenciales, infraestructura), 27 países.
- **Base NO obtenida. Motivo: acceso gratuito pero con registro obligatorio** (login.aspx?mostrarRegistro=true). No se registró ninguna cuenta en esta tarea. La descarga masiva es interactiva (sin URL directa de la base).
- API: https://sielacapi.olacde.org/ («SIE - API», HTTP 200). La página /Help documenta endpoints reales: `GET api/indicators`, `api/indicators/types`, `api/indicators/{indicatorId}`, `api/energyBalance/times`, `api/energyBalance/units`, `api/energyBalance/informationUnits`, `api/energyBalance/{timeId}/{informationUnitId}`. **Pero las llamadas directas a `api/energyBalance/times` y `api/indicators/types` devuelven HTTP 500 `{"Message":"An error has occurred."}`** (respuestas guardadas en §2). No verificado si con registro/autenticación funciona; tampoco se verificó si es pública sin clave.
- Nota de marca: el sitio ahora se presenta como **OLACDE** (Organización Latinoamericana y Caribeña de Energía), aunque los términos de uso dicen OLADE. Contacto de la API: sielac@olacde.org.
- Publicación OLADE obtenida: Reporte mensual de Generación Eléctrica ALC N.º 10, datos 2025 (§2.5) — regional, no por central.

## 4. No obtenidos — con URL y motivo

| Ítem | URL | Motivo |
|---|---|---|
| ANDE — Compilación Estadística 2005–2025 | https://www.ande.gov.py/contables.php?cat=3 (listado) | Existe, listado en la página. URL directa no localizada: la página es paginada (págs. 1–4 revisadas: solo estados contables mensuales 2025–2026) y los archivos se sirven como `/documentos_contables/<id>/<archivo>.pdf` con id desconocido. Se probaron 6 URLs candidatas con el patrón antiguo `/finanzas/2. COMPILACION ESTADISTICA 2005-2025/...` (con/sin acentos, `2.`/`02`, archivo directo): todas HTTP 404. Requiere navegación en vivo del listado |
| ANDE — Compilación Estadística 2004–2024 | Misma página | Mismo motivo (2 URLs candidatas probadas, 404) |
| ANDE — Resumen Estadístico 2021–2025 / Statistical Summary 2021–2025 | Misma página | Mismo motivo; nombre de carpeta desconocido, no se probaron candidatas |
| Base de datos sieLAC (OLADE) | https://sielac.olade.org/ | Registro obligatorio de usuario; no se creó cuenta en esta tarea. Descarga masiva interactiva, sin URL directa |
| API sieLAC (datos por API) | https://sielacapi.olacde.org/ | Endpoints documentados en /Help, pero llamadas directas HTTP 500. Acceso con autenticación no verificado |
| Serie Yacyretá 2013–2026 (descarga directa) | https://www.eby.gov.py/generacion-de-energia/ | Los PDFs de la página son de época (hasta junio 2012). Datos posteriores solo en prensa |
| Serie separada de Acaray | — | No existe publicación propia; solo dentro de documentos ANDE |
| Reporte OLADE de Generación Eléctrica 2025 (URL con HTTP 403 del 2026-11-07) | URL nunca localizada | No reintentable por no conocerse la URL; en su lugar se obtuvo el Reporte N.º 10 (datos 2025) por la ruta de uploads de olade.org (§2.5) |

## 5. Términos de uso de OLADE — texto íntegro

**Fuente:** https://sielac.olade.org/WebForms/Utilidades/contenido.aspx?archivo=contenido5.1.html
**Consultado:** 2026-12-10, HTTP 200, 24,454 B (HTML crudo guardado en `energia/sielac-terminos.html`, SHA-256 `48f4e6bc3d5892f02c8977ee11f71f3fb9b7a7ac59e05ed9dae854dafd5d0326`).
**Nota de transcripción:** el texto se reproduce íntegro, sin resumir. Los saltos de línea del maquetado HTML que partían palabras («La / Organización», «a / fines», «EXENCION DE / RESPONSABILIDAD») se reunieron para restituir las oraciones; el contenido, el orden y las palabras son los del original.

---

SIER
TÉRMINOS Y CONDICIONES DE ACCESO A PLATAFORMAS Y HERRAMIENTAS INFORMÁTICAS DE OLADE

1. INTRODUCCIÓN

La Organización Latinoamericana de Energía, OLADE, es titular legal de las plataformas y herramientas informáticas SIER (SIEL, SIEE, SIEN), SAME, SUPER, Informe de Estadísticas Energéticas y otras publicaciones electrónicas que forman parte de su patrimonio intelectual.

La titularidad de OLADE abarca: contenidos, programación, organización y clasificación de estadísticas; así como el diseño de sus marcas, logotipos, herramientas informáticas, publicaciones electrónicas, las que se encuentran plenamente protegidas por los correspondientes derechos de autor.

OLADE, en cumplimiento del objetivo establecido en el Convenio de Lima, en lo que respecta a "Fomentar entre los Estados Miembros la cooperación técnica, el intercambio y divulgación de la información científica, legal y contractual y propiciar el desarrollo y difusión de tecnologías en las actividades relacionadas con la energía"; pone a libre disposición del público en general, todo su acervo de información estadística, legal, económica y de prospectiva, incluyendo publicaciones electrónicas.

2. REGISTRO DE USUARIO

La realización del correspondiente registro de usuario y el acceso a las Plataformas informáticas de OLADE implica, sin reservas, la aceptación de las presentes condiciones y términos generales de uso que el USUARIO autorizado afirma comprender en su totalidad, comprometiéndose a no utilizar el sitio web, su ingeniería, diseño e información contenida para la realización de actividades no permitidas o contrarias a los fines informativos y de investigación permitidos por OLADE, respetando en todo momento las presentes condiciones generales.

Las condiciones de acceso y uso de las plataformas y herramientas informáticas de OLADE se rigen estrictamente por los Tratados Internacionales que regulan esta materia así como por la legalidad y la buena fe, entendidos estos como principios fundamentales del Derecho Internacional, sobre la base de los cuales el USUARIO autorizado se compromete a realizar un buen uso de los software y su contenido; quedando de esta forma prohibidos todos los actos que vulneren la legalidad, derechos o intereses tanto de OLADE como de sus Países Miembros tales como derecho a la protección de datos, propiedad intelectual, etc.

3. PROHIBICIONES

A fines de garantizar la protección y uso adecuado de la información suministrada por los Países Miembros, almacenada y clasificada en las plataformas informáticas de OLADE, la Organización prohíbe de manera expresa al usuario la realización de las siguientes acciones:

a) Readaptación, transformación, o almacenamiento en cualquier otro sistema o tecnología creada o por crearse de cualquiera de sus contenidos y/o elementos protegidos sin autorización previa de OLADE.

b) Transferencia del sitio o sus partes, incluyendo códigos de programación, ya sea de manera onerosa o gratuita.

c) Reversar la ingeniería, descompilar, desensamblar, modificar o crear sistemas derivados.

d) Venta, renta, duplicación y uso de los recursos para fines privados, personales, lúdicos, comerciales, publicitarios o cualquier otro que no esté estrictamente relacionado con las actividades propias de OLADE.

e) Remoción u ocultamiento de los derechos de autor, los logos, marcas o cualquier otra información o leyenda relacionada con la propiedad y derechos de OLADE, de sus Países Miembros, patrocinadores, cooperantes u otros proveedores de información.

f) Distribución por cualquier medio, retransmisión o transferencia, onerosa o gratuita, sin contar con la previa y expresa autorización formal de OLADE.

g) Exploración de claves de acceso de administradores, usuarios o cualquier intento de encontrar y utilizar fallos en la seguridad de los sistemas informáticos de OLADE, para acceder a competencias no autorizadas y/o ataques a las plataformas informáticas de la Organización.

h) Publicación, cita o referencia de la información sin citar a OLADE como fuente oficial de los datos obtenidos.

i) Cualquier uso contrario o excesivo a los servicios informativos e investigativos para los cuales se autorizó la cuenta.

4. RESPONSABILIDAD Y OBLIGACIONES DEL USUARIO

El usuario es responsable exclusivo y directo del uso que realice de los servicios y recursos ofrecidos. OLADE cuenta con los instrumentos y procedimientos suficientes para analizar el historial de navegación de sus usuarios.

Por tanto, ante la evidencia de cualquier violación a las disposiciones establecidas en el presente documento OLADE podrá suspender el acceso al sistema de determinado usuario, sin perjuicio de la interposición de las correspondientes acciones administrativas, civiles o penales a que hubiere lugar según el caso.

El usuario se obliga a notificar inmediatamente a OLADE sobre cualquier evidencia que detecte de uso no autorizado del sistema o de cualquier otro fallo de seguridad, usando los medios habilitados a tal efecto.

Toda utilización de los sistemas y herramientas de información de OLADE con propósitos no autorizados o ajenos al destino para el cual fueron provistos será considerada como un uso indebido de los mismos. En tal sentido y por razones de seguridad y operatividad OLADE puede monitorear el uso de estos recursos, a fin de verificar el cumplimiento de estas las disposiciones y otras vigentes, pudiendo de manera ordinaria realizar el seguimiento y registro de la actividad de las cuentas de los usuarios. OLADE podrá interrumpir en cualquier momento el acceso a sus sitios web si detecta un uso contrario a la legalidad, la buena fe o a las presentes condiciones generales sin perjuicio de las acciones administrativas y judiciales que correspondan.

5. EXENCION DE RESPONSABILIDAD

Se hace constar que los contenidos incorporados a las plataformas y herramientas informáticas de OLADE han sido obtenidos de manera oficial por las coordinaciones nacionales de los Países Miembros, por ende OLADE a instancia y/o solicitud de los responsables oficiales en los Países Miembros se reserva el derecho a modificar en cualquier momento los contenidos existentes en sus plataformas y herramientas informáticas.

La información estadística, legal o prospectiva sistematizada en las plataformas informáticas de OLADE constituyen información oficial proporcionada por los Países Miembros de la Organización por lo que a solicitud o disposición de estos puede variar razón por la cual el usuario al utilizar estos datos con fines noticiosos, informativos o investigativos está obligado a citar la fuente y la fecha de obtención de la información.

OLADE deja expresa constancia de que los datos almacenados en sus sistemas de información no constituyen consejo profesional de ninguna índole por ende no asume ninguna responsabilidad sobre las decisiones que se tomen con fundamento en la información publicada en sus sitios.

6. DATOS PARA REGISTRO DE USUARIO

El USUARIO responderá, en cualquier caso, por la veracidad de los datos personales facilitados a OLADE para su registro como usuario autorizado al acceso a las plataformas informáticas de la Organización. Adicionalmente, autoriza la utilización de los mismos para la adecuada prestación de los servicios informáticos; para la realización de estudios estadísticos sobre el acceso a datos, que permitan diseñar mejoras en los servicios prestados; para la gestión de tareas básicas de administración; así como para mantenerle informado, de novedades, productos y servicios relacionados con las plataformas informáticas de la Organización. En tal sentido OLADE se compromete a custodiar y prestar la debida confidencialidad sobre la información personal receptada en el registro de usuarios.

7. PROPIEDAD INTELECTUAL Y DERECHOS DE AUTOR

El USUARIO acepta que no adquiere la propiedad intelectual ni derechos alguno sobre la ingeniería del sistema, ni la información que obtenga o descargue de las bases de datos de OLADE.

Adicionalmente acepta que para utilizar o referir, los datos contenidos en las plataformas informáticas, publicaciones, estudios de investigación o cualquier otro medio informativo o docente que conste en el sistema, debe citar a OLADE como fuente generadora de la información obtenida.

8. ACEPTACIÓN

El presente documento constituye un acuerdo formal entre OLADE y el USUARIO autorizado a acceder a uno, varios o todos sus sistemas informáticos, que genera responsabilidad y obligaciones cuya vulneración implicará las correspondientes acciones administrativas, civiles o penales según el caso.

Acepto los Términos de Uso de claves de acceso a Plataformas y Herramientas Informáticas de OLADE.

---

## 6. Consecuencias de los términos para el proyecto (lectura del texto, no análisis SNT)

- **§1:** OLADE pone su acervo «a libre disposición del público en general» — el acceso es gratuito, pero el §2 lo condiciona al registro.
- **§2:** el registro y el acceso implican, sin reservas, la aceptación de las condiciones.
- **§3(a):** prohibido «readaptación, transformación, o almacenamiento en cualquier otro sistema o tecnología creada o por crearse de cualquiera de sus contenidos y/o elementos protegidos sin autorización previa de OLADE». Guardar o re-sistematizar datos sieLAC en otro sistema requeriría autorización previa de OLADE.
- **§3(f):** prohibida la distribución/retransmisión/transferencia sin previa y expresa autorización formal de OLADE.
- **§3(h), §5 y §7:** toda publicación, cita o referencia debe citar a OLADE como fuente oficial, con la fecha de obtención de la información.
- **§4:** OLADE monitorea el uso y puede suspender el acceso; el usuario debe notificar evidencias de uso no autorizado o fallos de seguridad.
- **§7:** el usuario no adquiere propiedad intelectual ni derecho alguno sobre la información descargada.

## 7. Vías que quedan para completar

1. **ANDE Compilación 2005–2025 y Resumen 2021–2025:** navegación en vivo del listado https://www.ande.gov.py/contables.php?cat=3 (las páginas 1–4 muestran solo estados mensuales; los archivos se sirven como `/documentos_contables/<id>/<archivo>.pdf`). Requiere agente con navegador o revisión manual del listado.
2. **Base sieLAC:** crear cuenta de usuario en https://sielac.olade.org/ (decisión del Capitán: registro con sus datos) y reintentar descarga y API con sesión. Tener presente el §3(a) de los términos antes de almacenar la base en otro sistema.
3. **Serie mensual reciente (2013–2026):** recopilación manual desde comunicados mensuales de la ANDE (desglose por fuente) y de Itaipú (Dirección Técnica Margen Derecha); para Yacyretá, solo prensa/fuentes argentinas, con discrepancias entre fuentes sin resolver.
4. **Acaray:** sin vía de serie propia; extraer de la Compilación ANDE (la 2001–2021 ya obtenida la trae) y de los comunicados mensuales.

*Fin del reporte — Tarea 4 de 5, 2026-12-10.*
