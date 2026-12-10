# Ítem 9 — Revisión de la licencia por indicador / por fuente

**Orden de cierre de huecos del Capitán, 2026-12-10. Tarea 9 (adicional).**
**Alcance:** solo revisión e inventario. No se corrió ningún análisis SNT nuevo. Nada
sustituido: lo que no se localizó se reporta como «no encontrada» con dónde se buscó.
**Fecha de la revisión:** 2026-12-10 (consultas de términos hechas este día).
**Fuentes de inventario:** `item3-salud-siciap.md`, `item4-energia-olade.md`,
`item5-medios-gdelt.md`, notas de procedencia en
`~/workspace/snt-taxonomia/datasets-nuevos-dominios/` y
`~/workspace/snt-repo/docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md` (PR #118).

## Resumen — veredicto por fuente

| # | Fuente / indicador | Licencia o términos | Uso | Transformación | Almacenamiento | Distribución / publicación | Bloqueo o riesgo |
|---|---|---|---|---|---|---|---|
| 1 | SICIAP (6 CSV, datos.gov.py) | Licencia de Uso de la Información y los Datos Abiertos Públicos del Estado Paraguayo (Decreto 4064, Ley 5282/2014) | Sí | Sí | Sí | Sí | Ninguno de licencia. Bloqueo de acceso (portal caído, ítem 3), no de licencia |
| 2 | DIGIES establecimientos PDF (1.577) y mapa KML/CSV (1.510) | No localizada en el documento | Sí, con cita | Sí, con cita | Sí | Sí, con cita | Sin licencia expresa localizada; uso con cita a MSPBS/DIGIES + fecha |
| 3 | OLADE sieLAC (base + API) | Términos de uso OLADE (texto íntegro en ítem 4 §5) | Sí, con cita | **No sin autorización previa (§3a)** | **No sin autorización previa (§3a)** | **No sin autorización formal (§3f)** | **BLOQUEO REAL**: almacenar/transformar/distribuir exige autorización previa de OLADE |
| 4 | OLADE Reporte Generación Eléctrica ALC N.º 10 | No localizada (ni en el documento ni página de términos de olade.org) | Sí, con cita | Sí, con cita | Sí | Sí, con cita | Sin licencia expresa; se aplica por analogía la exigencia de cita OLADE |
| 5 | OWID energía (`owid_energy.csv`) | CC BY 4.0 (compilación OWID) | Sí, incl. comercial | Sí | Sí | Sí | Ninguno; citar OWID + proveedores subyacentes (EI, Ember, EIA, Maddison) |
| 6 | ANDE (Compilaciones 2001–2021 y 2005–2025; Resúmenes 2021–2025) | **No encontrada** | Sí, con cita | Sí, con cita | Sí | Con cita; republicación del archivo sin licencia expresa | Sin licencia localizada; riesgo bajo para uso interno, medio si se republica el archivo |
| 7 | Itaipú (Memoria Anual 2025) | **No encontrada** | Sí, con cita | Sí, con cita | Sí | Con cita; sin licencia expresa | Igual que ANDE |
| 8 | Yacyretá / EBY (series mensuales) | **No encontrada** | Sí, con cita | Sí, con cita | Sí | Con cita; sin licencia expresa | Igual que ANDE |
| 9 | Acaray | Sin publicación propia; sigue a ANDE (§6) | — | — | — | — | — |
| 10 | GDELT (DOC API + bulk 2.0) | Términos de uso GDELT (uso ilimitado y sin restricciones) | Sí, incl. comercial | Sí | Sí | Sí, con cita + enlace | Ninguno. Condición operativa: 1 petición/5 s en DOC API |
| 11 | BIS LBS / CBS | Términos de uso permitido de estadísticas BIS | Sí | Sí | Sí | Sí, con cita; en comercial, sin cargo adicional por los datos BIS | Ninguno para uso de investigación; vigilar la condición de no-cargo-adicional si algún producto se vende |
| 12 | Banco Mundial (Finanzas-mundo: WDI/GFDD, API v2) | CC BY 4.0 (+ cláusulas WB de mediación/arbitraje) | Sí, incl. comercial | Sí | Sí | Sí | Ninguno; citar «The World Bank: Dataset name: Data source» e indicar cambios |

**Lectura rápida:** 5 de 12 fuentes tienen términos que permiten el uso del proyecto (filas 1, 5, 10, 11, 12); 5 más no tienen licencia localizada y se usan con cita (filas 2, 4, 6, 7, 8); 1 está bloqueada (fila 3, OLADE sieLAC) y 1 no publica por sí misma (fila 9, Acaray). *[Corregido en la revisión del PR #129, 2026-12-10: el texto original decía «8 de 12 limpias», que no coincide con la tabla.]*
El único bloqueo de licencia es **OLADE sieLAC (§3a/§3f)**. En 5 fuentes
(ANDE, Itaipú, EBY, Reporte OLADE, DIGIES) no se localizó licencia expresa:
no hay prohibición localizada, pero tampoco una autorización expresa; el uso
con cita es la práctica estándar para documentos públicos y el riesgo es bajo
para investigación interna.

---

## 1. SICIAP — 6 CSV de datos.gov.py (Salud)

- **Indicadores / archivos:** Productos; Establecimientos; Disponibilidad por
  Establecimiento; Disponibilidad histórica; Servicios; Disponibilidad de
  Servicios. Estado: **no descargados** (portal en mantenimiento, ítem 3).
- **Licencia:** **Licencia de Uso de la Información y los Datos Abiertos
  Públicos propiedad del Estado Paraguayo** (Decreto 4064, Ley Nro. 5282/2014).
- **Fuente del texto:** https://datos.csj.gov.py/views/license.html (consultada
  2026-12-10; mismo texto en https://ministeriopublico.gov.py/licencias-y-preguntas-frecuentes-).
- **Texto (cita):**
  > «Esta licencia otorga la autorización gratuita, perpetua y no exclusiva de
  > uso y/o transformación de la información y los datos abiertos públicos
  > propiedad del Estado Paraguayo a cualquier persona física o jurídica que
  > haga uso de los mismos.»
  > «Para efectos de la presente licencia, se entiende por uso y/o
  > transformación autorizada […] las actividades tales como: copia,
  > extracción, reproducción, distribución, comunicación pública, adaptación,
  > transformación y todo aquel uso lícito en cualquier modalidad y bajo
  > cualquier formato, por el plazo máximo permitido por la Ley.»
- **Exige:**
  1. Citar a la fuente pública que proveyó la información o los datos, y que
     el contenido se rige por la presente licencia.
  2. Citar la fecha de la última actualización de la información o los datos,
     siempre y cuando esto fuera conocido.
  3. No usar la información de forma que sugiera o simule un uso oficial o
     patrocinado por el Estado Paraguayo.
  - Exclusión de responsabilidad: el uso es bajo exclusiva responsabilidad y
    riesgo del usuario; la fuente no responde por el uso ni por daños derivados.
- **Permite para el proyecto:** uso, transformación, almacenamiento,
  distribución y publicación, sin autorización previa y sin costo.
- **Bloqueo o riesgo:** ninguno de licencia. El bloqueo es de acceso (el portal
  no sirve los CSV desde al menos 2026-11-07; ítem 3).
- **Precisiones:**
  - El texto de la licencia se verificó en el portal de datos abiertos de la
    Corte Suprema (CSJ) y en el del Ministerio Público. En datos.gov.py mismo
    no se pudo confirmar el campo de licencia por conjunto de datos porque el
    portal está en mantenimiento (todas las rutas devuelven la página de
    mantenimiento). La licencia es la licencia general del Estado para sus
    datos abiertos; los conjuntos SICIAP se publican en datos.gov.py como
    datos abiertos, por lo que caen bajo ella, pero la confirmación a nivel de
    conjunto de datos queda pendiente de que el portal vuelva.
  - Discrepancia de número de decreto registrada, no resuelta: las páginas de
    la CSJ y del Ministerio Público titulan «Decreto 4064», mientras que
    municipios.gov.py cita «Decreto N° 4046/2015, art. 38» para la misma
    licencia. El texto de la licencia es idéntico en ambas fuentes; el número
    difiere. No afecta al contenido de la licencia.

## 2. DIGIES — establecimientos de salud (PDF 1.577 y mapa KML/CSV 1.510)

- **Archivos:** `establecimientos-salud-mspybs-2025.pdf` (476.552 B, SHA-256
  `cb7d9440…`, DIGIES/MSPBS, 2026-11-07) y
  `establecimientos-salud-georreferenciados-digies.kml` (3.008.973 B, SHA-256
  `b09536a7…`) + CSV (727.919 B, SHA-256 `f974a6f5…`), exportación de Google
  My Maps.
- **Licencia:** **no encontrada** en el documento. Verificado por extracción
  de texto del PDF el 2026-12-10: sin menciones de licencia, derechos de
  autor ni copyright. La nota de procedencia lo registra como «documento
  público oficial (MSPBS)».
- **Dónde se buscó:** texto íntegro del PDF (pdftotext); nota de procedencia
  `PROCEDENCIA-digies-establecimientos.md`; sitio digies.mspbs.gov.py
  (la página de datos abiertos no menciona SICIAP ni licencia).
- **Régimen aplicable (contexto, no licencia localizada):** documento público
  de un organismo del Estado paraguayo; la Ley 5282/14 garantiza el acceso a
  la información pública. La licencia de datos abiertos del §1 rige los datos
  publicados como datos abiertos; este PDF es una publicación, no un conjunto
  de datos publicado bajo esa licencia, y no lleva aviso de licencia. No se
  afirma que la licencia del §1 le aplique formalmente.
- **Permite para el proyecto (práctica estándar, sin licencia expresa):** uso,
  transformación y almacenamiento con cita a MSPBS/DIGIES + fecha de los
  datos (corte 2025, procesados 24/03/2025). Publicación de derivados con
  cita. La republicación del archivo tal cual no está cubierta por una
  licencia expresa localizada.
- **Mapa KML/CSV:** la exportación es de Google My Maps; los términos de
  Google rigen el servicio del mapa, no los datos. Los datos subyacentes son
  de DIGIES; mismo tratamiento que el PDF. Licencia del conjunto como tal:
  no encontrada.
- **Bloqueo o riesgo:** bajo para uso interno de investigación con cita.
  Medio si el proyecto republica los archivos o sus tablas sin más: no hay
  licencia expresa que lo cubra.

## 3. OLADE sieLAC — base de datos energética (27 países, desde 1970) + API

- **Licencia / términos:** **Términos y Condiciones de Acceso a Plataformas y
  Herramientas Informáticas de OLADE.** Texto íntegro en ítem 4 §5.
- **Fuente:** https://sielac.olade.org/WebForms/Utilidades/contenido.aspx?archivo=contenido5.1.html
  (consultado 2026-12-10, HTTP 200; HTML guardado en
  `energia/sielac-terminos.html`, SHA-256 `48f4e6bc…`).
- **Cláusulas clave (cita):**
  - §1: OLADE «pone a libre disposición del público en general, todo su
    acervo de información estadística, legal, económica y de prospectiva,
    incluyendo publicaciones electrónicas».
  - §2: «La realización del correspondiente registro de usuario y el acceso a
    las Plataformas informáticas de OLADE implica, sin reservas, la
    aceptación de las presentes condiciones y términos generales de uso».
  - §3(a): prohibido «Readaptación, transformación, o almacenamiento en
    cualquier otro sistema o tecnología creada o por crearse de cualquiera de
    sus contenidos y/o elementos protegidos **sin autorización previa de
    OLADE**».
  - §3(f): prohibida la «Distribución por cualquier medio, retransmisión o
    transferencia, onerosa o gratuita, **sin contar con la previa y expresa
    autorización formal de OLADE**».
  - §3(h), §5 y §7: toda publicación, cita o referencia debe citar a OLADE
    como fuente oficial de los datos; el usuario «está obligado a citar la
    fuente y la fecha de obtención de la información».
  - §4: OLADE monitorea el uso y puede suspender el acceso; el usuario debe
    notificar evidencias de uso no autorizado o fallos de seguridad.
  - §7: «el USUARIO acepta que no adquiere la propiedad intelectual ni
    derechos alguno sobre […] la información que obtenga o descargue».
  - §8: el documento «constituye un acuerdo formal entre OLADE y el USUARIO
    autorizado […] que genera responsabilidad y obligaciones».
- **Permite para el proyecto:** consulta y uso con fines informativos y de
  investigación, citando a OLADE como fuente oficial + fecha de obtención.
- **Prohíbe sin autorización previa:** transformar, readaptar o **almacenar
  los datos en otro sistema** (§3a); distribuir, retransmitir o transferir
  (§3f).
- **Bloqueo o riesgo — BLOQUEO REAL:** el flujo normal del proyecto
  (descargar → guardar en el workspace → transformar en indicadores →
  publicar derivados) choca de frente con §3(a) y §3(f). Guardar la base
  sieLAC en el workspace o en el repo, o distribuirla o publicar derivados
  que la re-sistematicen, exige **autorización previa de OLADE**. Sin ella,
  el uso lícito se limita a consulta y cita. La API está bajo los mismos
  términos y hoy devuelve HTTP 500 sin autenticación.
- **Contexto de decisión:** el Capitán aprobó el registro en sieLAC
  (2026-12-10). El registro mismo implica la aceptación sin reservas de
  estos términos (§2 y §8). El registro no es la autorización del §3(a):
  son dos cosas distintas. Decisión pendiente: solicitar a OLADE la
  autorización previa para almacenamiento/transformación, o limitar el uso
  de sieLAC a consulta con cita.
- **Nota de marca:** el sitio hoy se presenta como OLACDE, aunque los
  términos dicen OLADE. No cambia el contenido de los términos.

## 4. OLADE — Reporte mensual de Generación Eléctrica ALC N.º 10 (datos 2025)

- **Archivo:** `olade-reporte-generacion-electrica-alc-n10-datos-2025.pdf`
  (12.177.467 B, SHA-256 `955a1ed1…`, 9 págs., creado 2026-01-21).
- **Licencia:** **no encontrada.** Verificado por extracción de texto del PDF
  el 2026-12-10: sin menciones de licencia, derechos de autor ni copyright.
  Búsqueda web de una página de términos de olade.org: no devolvió página
  de términos propia de OLADE (los resultados fueron de otros organismos).
- **Dónde se buscó:** texto íntegro del PDF; búsqueda web «OLADE términos de
  uso sitio web publicaciones citar fuente» (2026-12-10).
- **Régimen aplicable (por analogía, no verificado como propio del reporte):**
  es una publicación de OLADE; la referencia verificada más cercana son los
  términos sieLAC (§3), que exigen citar a OLADE como fuente oficial con
  fecha de obtención. El reporte no es la plataforma sieLAC, así que §3(a)
  no le aplica literalmente, pero tampoco hay una licencia propia localizada
  que autorice expresamente su redistribución.
- **Permite para el proyecto:** uso y cita con «OLADE como fuente oficial +
  fecha de obtención». La redistribución del PDF tal cual no está cubierta
  por una licencia expresa localizada.
- **Bloqueo o riesgo:** bajo para uso con cita. La publicación es regional
  por fuente, no por central; su valor para el proyecto es contextual.

## 5. OWID energía — `owid_energy.csv`

- **Archivo:** 9.081.888 B, SHA-256 `9d8efc4a…`, 19.494 filas × 130 columnas;
  Paraguay 46 filas 1980–2025. Origen:
  https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv.
- **Licencia:** **CC BY 4.0** (Creative Commons Attribution 4.0 International),
  para los datos producidos por Our World in Data.
- **Fuente:** FAQ de Our World in Data (consultada vía búsqueda 2026-12-10):
  > «All data produced by Our World in Data is completely open access under
  > the Creative Commons BY license. You have the permission to use,
  > distribute, and reproduce these in any medium, provided the source and
  > authors are credited.»
  > «All data, visualizations, and code produced by Our World in Data are
  > completely open access under the Creative Commons BY license.»
- **Permite para el proyecto:** uso, distribución y reproducción en cualquier
  medio, **incluido uso comercial**, con atribución a OWID.
- **Exige:** citar a Our World in Data como fuente y a los autores.
- **Matiz importante (de la propia FAQ):** «All charts and data produced by
  third parties and made available by Our World in Data are subject to the
  license terms from the original third-party authors.» Los proveedores
  subyacentes de `owid_energy.csv` (según la nota de procedencia) son:
  Energy Institute Statistical Review 2026, Ember Yearly Electricity Data
  2026, EIA y Maddison Project. **Las licencias individuales de esos
  proveedores no se verificaron en esta revisión.** La compilación OWID es
  CC BY 4.0; si el proyecto republica las series crudas subyacentes en lugar
  de la compilación OWID, queda pendiente verificar sus términos.
- **Bloqueo o riesgo:** ninguno para el uso del proyecto (investigación,
  transformación, publicación con cita).

## 6. ANDE — Compilaciones y Resúmenes Estadísticos

- **Archivos:** `ande-compilacion-estadistica-2001-2021.pdf` (2.409.672 B,
  SHA-256 `e8f62812…`); `ANDE-Compilacion-Estadistica-2005-2025.pdf`
  (23.624.696 B, SHA-256 `3b3b68e7…`, 71 págs.);
  `ANDE-Resumen-Estadistico-2021-2025.pdf` (7.325.666 B, SHA-256
  `427cc98c…`, 16 págs.). Fuente: https://www.ande.gov.py/ (listado
  contables.php?cat=3; URLs reales con `/finanzas/`).
- **Licencia:** **no encontrada.**
- **Dónde se buscó:** extracción de texto íntegro de los tres PDFs
  (2026-12-10): sin menciones de licencia, derechos de autor, copyright,
  reproducción ni prohibición. Búsqueda web «ANDE Itaipú Yacyretá aviso
  legal términos de uso» (2026-12-10): solo devolvió la **política de
  privacidad del sitio web de la ANDE**
  (https://www.ande.gov.py/politicas/politicas.html), que rige el uso del
  sitio y la privacidad, **no es una licencia de datos**.
- **Régimen aplicable (contexto, no licencia localizada):** la ANDE es una
  empresa pública del Estado paraguayo; sus publicaciones son documentos
  públicos y la Ley 5282/14 garantiza el acceso a la información pública.
  La licencia de datos abiertos del §1 rige los datos publicados como datos
  abiertos; estas compilaciones son publicaciones, no conjuntos publicados
  bajo esa licencia, y no llevan aviso de licencia. No se afirma que la
  licencia del §1 les aplique formalmente.
- **Permite para el proyecto (práctica estándar, sin licencia expresa):** uso,
  transformación y almacenamiento interno con cita a ANDE + fecha/documento.
  La republicación de los archivos o de sus tablas sin más no está cubierta
  por una licencia expresa localizada.
- **Bloqueo o riesgo:** bajo para uso interno de investigación con cita.
  Medio si el proyecto republica los archivos o tablas públicamente: no hay
  licencia localizada que lo cubra. No es un bloqueo de acceso (los archivos
  se descargaron sin registro).

## 7. Itaipú Binacional — Memoria Anual 2025

- **Archivo:** `itaipu-memoria-anual-2025.pdf` (11.263.028 B, SHA-256
  `498e60e0…`). Fuente:
  https://www.itaipu.gov.py/wp-content/uploads/2026/08/Memoria-Anual-2025_ES.pdf.
- **Licencia:** **no encontrada.**
- **Dónde se buscó:** extracción de texto íntegro del PDF (2026-12-10): las
  únicas menciones de «licencias» son incidentales (licencias de software
  Microsoft Office en compras de equipos); sin declaración de licencia de
  la publicación ni de sus datos. Búsqueda web conjunta con ANDE/EBY
  (2026-12-10): sin página de términos de Itaipú localizada.
- **Régimen aplicable (contexto):** Itaipú Binacional es un ente binacional
  creado por tratado; su Memoria Anual es una publicación institucional
  pública. Sin licencia expresa localizada.
- **Permite para el proyecto:** uso, transformación y almacenamiento interno
  con cita a Itaipú Binacional + fecha. Republicación del archivo sin
  licencia expresa localizada.
- **Bloqueo o riesgo:** igual que ANDE: bajo para uso interno con cita.

## 8. Yacyretá / EBY — series mensuales

- **Archivos:** `eby-yacyreta-energias-mensuales-desde-puesta-en-marcha.pdf`
  (1.096.506 B, SHA-256 `61ce683c…`) y
  `eby-yacyreta-potencias-medias-mensuales-desde-puesta-en-marcha.pdf`
  (1.094.764 B, SHA-256 `912122ef…`). Cobertura: hasta junio de 2012.
  Fuente: https://www.eby.gov.py/generacion-de-energia/.
- **Licencia:** **no encontrada.**
- **Dónde se buscó:** extracción de texto íntegro de ambos PDFs
  (2026-12-10): sin menciones de licencia ni derechos. Búsqueda web
  conjunta con ANDE/Itaipú (2026-12-10): sin página de términos de la EBY
  localizada.
- **Régimen aplicable (contexto):** la EBY es un ente binacional; la Ley
  5282/14 art. 2(i) contempla a las entidades binacionales a efectos del
  acceso a la información pública. Sin licencia expresa de reutilización
  localizada.
- **Permite para el proyecto:** uso interno con cita a EBY + fecha.
- **Bloqueo o riesgo:** igual que ANDE/Itaipú. Sin bloqueo de acceso a los
  archivos de época; los datos posteriores a 2012 solo existen en prensa.

## 9. Acaray — Central Hidroeléctrica Acaray

- **Serie separada publicada: no existe** (ítem 4 §3.4). Sus cifras viven
  dentro de los documentos de la ANDE (Compilación y comunicados mensuales).
- **Licencia:** sigue a la ANDE (§6): no encontrada; uso interno con cita
  a ANDE.

## 10. GDELT — DOC API 2.0 y archivos bulk 2.0

- **Archivos / vías:** slot único descargado 2026-11-07 06:00 UTC
  (`20261107060000.export.CSV`, `.mentions.CSV`, `.gkg.csv` + zips;
  SHA-256 en ítem 5 §1.1); DOC API
  `https://api.gdeltproject.org/api/v2/doc/doc` (sin clave); bulk en
  https://data.gdeltproject.org/gdeltv2/.
- **Licencia / términos:** **Términos de uso del GDELT Project.**
- **Fuente:** https://www.gdeltproject.org/about.html#termsofuse
  (consultada 2026-12-10).
- **Texto (cita):**
  > «The GDELT Project is an open platform for research and analysis of
  > global society and thus all datasets released by the GDELT Project are
  > available for **unlimited and unrestricted use for any academic,
  > commercial, or governmental use of any kind without fee**.»
  > «You may redistribute, rehost, republish, and mirror any of the GDELT
  > datasets in any form. However, any use or redistribution of the data
  > must include a citation to the GDELT Project and a link to this website
  > (https://www.gdeltproject.org/).»
- **Permite para el proyecto:** uso, transformación, almacenamiento,
  distribución y publicación, **incluido uso comercial**, sin costo y sin
  autorización previa.
- **Exige:** citar al GDELT Project e incluir un enlace a
  https://www.gdeltproject.org/ en cualquier uso o redistribución.
- **Condición operativa (no es licencia):** la DOC API pide limitarse a 1
  petición cada 5 segundos; el sondeo del ítem 5 midió 429 en 4 de 7
  llamadas desde la IP compartida de esta caja (sin `Retry-After`).
  No es un bloqueo de licencia.
- **Matiz:** los datos GDELT son codificación de noticias; el texto y las
  imágenes de los artículos pertenecen a cada medio. Los términos cubren
  los *datasets* GDELT (eventos, menciones, GKG codificados), no el texto
  de los artículos. El proyecto usa los datasets codificados, no texto de
  artículos.
- **Bloqueo o riesgo:** ninguno de licencia. Es la licencia más permisiva
  del conjunto.

## 11. BIS — Locational Banking Statistics (LBS) y Consolidated Banking Statistics (CBS)

- **Archivos:** bulk oficiales `WS_LBS_D_PUB_csv_flat.zip` (365.590.895 B,
  SHA-256 `7233743b…`) y `WS_CBS_PUB_csv_flat.zip` (87.127.105 B, SHA-256
  `323b0649…`); limpios `bis-lbs-transfronterizo.csv` (680.583 filas),
  `bis-lbs-por-pais.csv`, `bis-lbs-sector.csv`, `bis-cbs-por-pais.csv`
  (862.061 filas), `bis-cbs-sector.csv`. Origen:
  https://data.bis.org/static/bulk/WS_LBS_D_PUB_csv_flat.zip y
  https://data.bis.org/static/bulk/WS_CBS_PUB_csv_flat.zip.
- **Licencia / términos:** **Terms of permitted use of BIS statistics**
  (términos de uso permitido de las estadísticas del BIS).
- **Fuente:** https://data.bis.org/help/legal (consultada 2026-12-10).
- **Texto (cita):**
  > «The use of the statistics is unrestricted, provided that:
  > 1. if the statistics are reproduced, the BIS must be cited in your
  > publication or product as the source of the statistics;
  > 2. if the statistics will be translated into another language, a
  > statement must be included in your publication or product that the
  > translation is not an official BIS translation;
  > 3. your use of the statistics must not be potentially misleading, for
  > example by implying endorsement or affiliation with the BIS or any body
  > affiliated with the BIS;
  > 4. if the statistics will be used in a commercial publication or
  > product, their inclusion in the publication or product will not result
  > in any additional charge to subscribers or other users;
  > 5. the BIS does not warrant or guarantee the accuracy, completeness or
  > fitness for any contemplated purpose of any statistics on this website.
  > […] 6. nothing in these statistics shall be construed as containing any
  > investment recommendation or advice.
  > No other use is permissible.»
- **Permite para el proyecto:** uso, transformación, almacenamiento,
  distribución y publicación sin restricciones, con las 6 condiciones.
- **Exige:** citar al BIS como fuente al reproducir («Source: Bank for
  International Settlements»); no implicar respaldo o afiliación; si se
  traduce, declarar que no es traducción oficial; en uso comercial, que la
  inclusión de los datos BIS no genere cargo adicional a suscriptores o
  usuarios.
- **Matiz (dos regímenes BIS, no confundir):** los términos generales del
  sitio bis.org
  (https://www.bis.org/about/terms-conditions) limitan *otro* material BIS
  (no estadísticas del Data Portal) a fines no comerciales y a extractos
  limitados (≤400 palabras o 2 tablas/gráficos, ≤10% de la publicación).
  Los datos LBS/CBS son estadísticas del Data Portal y se rigen por los
  términos citados arriba, no por el límite de extracto.
- **Bloqueo o riesgo:** ninguno para uso de investigación. Vigilar la
  condición 4 si algún producto del proyecto se vendiera con datos BIS
  dentro (no puede cobrarse cargo adicional por ellos). La cláusula «No
  other use is permissible» significa que usos fuera de las 6 condiciones
  requerirían permiso escrito del BIS.

## 12. Banco Mundial — Finanzas-mundo (WDI / GFDD, API v2)

- **Archivos / indicadores:** `banco-mundial-finanzas-limpio.csv`
  (2.800.477 B, SHA-256 `6d7e350c…`); `banco-mundial-decaimiento-metricas.csv`
  (101.133 B, SHA-256 `cb870ebf…`); `wb-finanzas-pry-wld-2000-2024.csv`
  (SHA-256 `a424855a…`) y `.json` (SHA-256 `8e843b69…`); indicadores
  `FS.AST.PRVT.GD.ZS`, `FB.CBK.BRCH.P5`, `FB.AST.NPER.ZS`,
  `FS.AST.DOMS.GD.ZS` (sustituido por `FS.AST.PRVT.GD.ZS`, sin valores);
  indicadores GFDD en `finanzas/banco-mundial/PROCEDENCIA-*.md`.
  Fuente: API v2 `https://api.worldbank.org/v2/country/PRY;WLD/indicator/{código}`.
- **Licencia:** **CC BY 4.0** (Creative Commons Attribution 4.0
  International), licencia por defecto de los datasets del Banco Mundial.
- **Fuentes:**
  https://datacatalog.worldbank.org/public-licenses y
  https://data.worldbank.org/summary-terms-of-use (consultadas vía búsqueda
  2026-12-10).
- **Texto (cita):**
  > «The World Bank Group makes data publicly available according to open
  > data standards and licenses datasets under the Creative Commons
  > Attribution 4.0 International license (CC-BY 4.0).»
  > «you are free to copy, distribute, adapt, display or include the data
  > in other products for commercial or noncommercial purposes at no cost
  > under a Creative Commons Attribution 4.0 International License.»
- **Permite para el proyecto:** copiar, modificar y distribuir en cualquier
  formato y para cualquier fin, **incluido comercial**.
- **Exige:**
  - Atribución en el formato del Banco: «The World Bank: Dataset name:
    Data source (if known)» (p. ej. «The World Bank: World Development
    Indicators: …»).
  - Indicar si se hicieron cambios, incluidas traducciones.
  - No afirmar ni implicar que el Banco Mundial respalda el uso; no usar su
    nombre, logos ni marcas para sugerir asociación.
  - Cláusulas adicionales obligatorias del Banco (no forman parte de CC BY
    4.0 estándar): las disputas bajo la licencia van a mediación no
    vinculante y, si no se resuelven en 45 días, a arbitraje (reglas
    UNCITRAL). El Banco no da garantías sobre los datos.
- **Matiz:** algunos datasets del catálogo del Banco usan otras licencias
  (ODbL, licencias de microdatos). Los indicadores WDI/GFDD usados aquí son
  CC BY 4.0. Cada indicador trae su licencia en sus metadatos; si se añade
  un indicador nuevo, verificar su licencia en sus metadatos.
- **Bloqueo o riesgo:** ninguno.

---

## Decisiones y bloqueos que quedan (para el Capitán)

| # | Asunto | Estado | Qué se necesita |
|---|---|---|---|
| D-LIC-1 | **OLADE sieLAC §3(a)/§3(f)** | **Bloqueo** | Decidir: solicitar a OLADE autorización previa para almacenar/transformar/distribuir datos sieLAC, o limitar su uso a consulta con cita (sin guardar la base en el workspace ni publicar derivados que la re-sistematicen). El registro en sieLAC (aprobado por el Capitán 2026-12-10) implica aceptar los términos, pero no es la autorización del §3(a). |
| D-LIC-2 | **Sin licencia localizada: ANDE, Itaipú, EBY, Reporte OLADE, DIGIES** | Riesgo bajo/medio | Decidir el criterio: uso interno con cita (práctica estándar, riesgo bajo) y, si se republican archivos o tablas, aceptar que no hay licencia expresa que lo cubra, o pedir autorización/confirmación a cada organismo. |
| D-LIC-3 | **OWID: licencias de los proveedores subyacentes** | Pendiente menor | Si el proyecto republica las series crudas de Energy Institute, Ember, EIA o Maddison en lugar de la compilación OWID, verificar sus términos. Para la compilación OWID (CC BY 4.0) no hace falta. |
| D-LIC-4 | **BIS: condición de no-cargo-adicional** | Vigilar | Solo aplica si algún producto con datos BIS se vende. Hoy no aplica. |

## Registro de «no encontrada» (dónde se buscó cada licencia faltante)

| Fuente | Búsqueda realizada |
|---|---|
| ANDE | Texto íntegro de los 3 PDFs (pdftotext, 2026-12-10): sin menciones. Búsqueda web de términos/aviso legal de ANDE: solo política de privacidad del sitio (ande.gov.py/politicas/politicas.html). |
| Itaipú | Texto íntegro de la Memoria Anual 2025 (pdftotext, 2026-12-10): solo menciones incidentales de licencias de software. Búsqueda web conjunta ANDE/Itaipú/EBY: sin página de términos localizada. |
| EBY / Yacyretá | Texto íntegro de los 2 PDFs (pdftotext, 2026-12-10): sin menciones. Búsqueda web conjunta: sin página de términos localizada. |
| OLADE Reporte ALC N.º 10 | Texto íntegro del PDF (pdftotext, 2026-12-10): sin menciones. Búsqueda web de términos de olade.org: sin página de términos propia localizada. |
| DIGIES PDF y mapa | Texto íntegro del PDF (pdftotext, 2026-12-10): sin menciones. Sitio digies.mspbs.gov.py/datos-abiertos/: sin mención de licencia. La licencia general del Estado (§1) no lleva aviso en el documento. |
| SICIAP (campo de licencia por conjunto) | Portal datos.gov.py en mantenimiento: no se pudo confirmar la licencia a nivel de conjunto de datos. Texto de la licencia general verificado en CSJ y Ministerio Público. |

## Fuentes consultadas (2026-12-10)

- https://data.bis.org/help/legal — Terms of permitted use of BIS statistics.
- https://www.bis.org/about/terms-conditions — Terms & conditions (régimen general BIS).
- https://www.gdeltproject.org/about.html#termsofuse — Terms of Use GDELT.
- https://datos.csj.gov.py/views/license.html — Licencia de Uso de la Información y los Datos Abiertos Públicos (Decreto 4064, Ley 5282/2014).
- https://ministeriopublico.gov.py/licencias-y-preguntas-frecuentes- — misma licencia (texto idéntico).
- https://datacatalog.worldbank.org/public-licenses — Data Access and Licensing (CC BY 4.0).
- https://data.worldbank.org/summary-terms-of-use — Summary Terms of Use (CC BY 4.0 + cláusulas WB).
- FAQ de Our World in Data (vía búsqueda) — CC BY para datos producidos por OWID.
- Texto íntegro de los términos OLADE en ítem 4 §5 (fuente: https://sielac.olade.org/WebForms/Utilidades/contenido.aspx?archivo=contenido5.1.html).
- Notas de procedencia locales: `PROCEDENCIA-gdelt-20261107060000.md`,
  `PROCEDENCIA-owid-energy.md`, `PROCEDENCIA-hubenergia-olade.md`,
  `PROCEDENCIA-digies-establecimientos.md`, `PROCEDENCIA-wb-finanzas.md`,
  `PROCEDENCIA-bis-lbs.md`, `PROCEDENCIA-bis-cbs.md`.
- Reportes de cierre de huecos: `item3-salud-siciap.md`, `item4-energia-olade.md`,
  `item5-medios-gdelt.md`.

## Notas de método

- Solo revisión e inventario: no se corrió análisis SNT nuevo, no se descargó
  nada en masa (solo consultas de texto de términos y extracciones de texto de
  PDFs ya descargados).
- Las citas de cláusulas son textuales de las fuentes consultadas el
  2026-12-10. Los términos pueden cambiar; el BIS y OLADE se reservan
  expresamente el derecho de modificarlos.
- Este reporte no es asesoría legal: es inventario de licencias y términos
  con sus fuentes, para que el Capitán decida (D-LIC-1 a D-LIC-4).
- Archivos no cubiertos por esta revisión (existen en el inventario pero fuera
  del alcance encargado): series de salud OWID/GHO/UNICEF/Banco Mundial en
  `datasets-nuevos-dominios/salud/` — no se revisaron sus licencias aquí;
  quedan como «no revisadas».

*Fin del reporte — Tarea 9, 2026-12-10.*
