# Preregistro (BORRADOR) — dominio Energía (Paraguay: país + plantas/regiones)

> **Histórico.** Este borrador quedó sustituido por el texto sellado el 2026-12-14: `reconstruction_real/preregistro/PREREGISTRO_ENERGIA_2026-12-14.md`. No se edita más.

**Fecha del borrador:** 2026-12-10 · **Estado: BORRADOR — PARA REVISIÓN DEL CAPITÁN. No es un preregistro sellado.** Se sella solo con el commit git que fije este texto, tras la revisión del Capitán. Después del sellado, solo adendas (append-only). El sellado externo (Zenodo) queda pendiente. **Las elecciones de diseño marcadas «(elección)» se pueden cambiar antes de sellar, no después.**

**Historial de decisiones que rigen este borrador:**
- Opción (b) elegida por el Capitán el 2026-12-10 ~04:02 CST: **un solo preregistro, país + subnacional** (por planta/región: ANDE, Itaipú, Yacyretá, Acaray). La recomendación del expediente era la opción (c) — país ahora, subnacional después en documento aparte —; el Capitán eligió (b). Este borrador ejecuta esa decisión sin reabrirla.
- D-LIC-1 decidida por el Capitán el 2026-12-10 ~04:17 CST: **sieLAC solo consulta con cita** — no almacenar, no transformar, no distribuir datos sieLAC (ver §6).

## 0. Qué es este documento

Un solo preregistro, país + subnacional, en un solo documento (opción (b)). Su contenido estándar sigue los dos preregistros de dominio más recientes (`PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md` y `PREREGISTRO_BIS_FINANZAS_2026-12-07.md`):

1. Datos y procedencia (fuentes, licencias, SHA-256 de cada entrada verificado por script antes de leer, logs).
2. Unidad de análisis (el nivel al que se miden las hipótesis).
3. Reparto ya visto / sin ver (lo visto es exploratorio; solo lo no visto puede ser confirmatorio).
4. Hipótesis confirmatorias (estadístico, criterio explícito de sostiene/falsa, líneas base obligatorias, IC).
5. Exploratorio declarado (sin valor de contraste).
6. Fuera de alcance (conceptos sin operacionalizar no entran como evidencia).
7. Lo que se reporta pase lo que pase (fallos con la misma prominencia que aciertos).

**La regla del precedente que se respeta aquí:** el nivel del preregistro sigue la unidad del dato en mano, no la ambición. La parte país es ejecutable hoy (OWID en mano). La parte subnacional se escribe en este mismo documento con dos mitades: lo especificable con lo que hay en mano (exploratorio declarado, §5.1) y lo **PENDIENTE DEL DATO** (§5.2), sin congelar hipótesis a ciegas sobre series que no están en mano. Ninguna hipótesis confirmatoria subnacional se sella en este texto.

## 1. Qué datos ya se vieron

- **OWID energía (`owid_energy.csv`):** solo la fila Paraguay 2025 y las dimensiones del archivo (19.494 filas × 130 columnas; Paraguay 46 filas, 1980–2025). Fila Paraguay 2025, vista: generación 45,35 TWh, hidro 45,11 TWh (99,47%), demanda 29,65 TWh, importaciones netas −15,7 TWh, per cápita 6.466 kWh. **Todo lo demás de la serie OWID está sin ver** (los demás países, años y columnas).
- **Documentos de Energía descargados el 2026-12-10:** se vieron sus portadas, tamaños y metadatos (ver §2). No se ha calculado R, b ni bandas sobre ninguno de ellos. No existe ningún análisis SNT previo de Energía: no hay `energia-snt.md`, ni R(t) por nodo, ni b, ni bandas Roche, ni hubs medidos.
- **Fuga parcial, declarada:** la fila Paraguay 2025 vista informa, de lejos, el sentido del cambio de R de Paraguay en el último año. Por eso la ventana de prueba de H3-E (§3) es 2019→2024 y **excluye 2025 para todos los países**: ningún valor visto entra en el contraste. La réplica prospectiva H3-E-P (§4) usa 2025 solo en el ajuste y contrasta 2026 (sin ver), con su salvedad declarada.

## 2. Datos y verificación

### 2.1 Parte país — OWID

- Fuente: Our World in Data, Energy dataset, `https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv`. Archivo en mano: `datasets-nuevos-dominios/energia/owid_energy.csv`, 9.081.888 B, SHA-256 `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` (recalculado el 2026-12-10; coincide con PROCEDENCIA y manifiesto).
- Licencia: **CC BY 4.0** (compilación OWID). Exige citar a Our World in Data como fuente y a los autores. Matiz (D-LIC-3, pendiente): los proveedores subyacentes (Energy Institute Statistical Review 2026, Ember Yearly Electricity Data 2026, EIA, Maddison Project) tienen sus propios términos; si el proyecto republica sus series crudas en lugar de la compilación OWID, hay que verificarlos.
- Variable confirmatoria (elección): `electricity_generation_twh` (generación eléctrica, TWh; columna 31 del archivo; `country` columna 1, `year` columna 2 — estructura verificada, sin mirar valores).
- Cada script comprueba el SHA-256 de cada entrada contra el manifiesto y aborta si no coincide; guarda los hashes junto a cada resultado y escribe log (hora, archivo, filas leídas, filas descartadas y por qué).
- Unidad: **país**. Cero personas, cero plantas y cero empresas en la parte país (OWID no distingue ANDE / Itaipú / Yacyretá / Acaray).
- **Orden de trabajo:** (1) se sella este texto; (2) una **adenda 1** fija el mapeo de columnas y la lista de países excluidos mirando solo la **estructura** del archivo (nombres de columnas, códigos y etiquetas), sin calcular R ni b, y registra el SHA-256 del script de análisis; (3) solo entonces se corre el script, una vez. Si el script se cambia después de ver resultados, el cambio es una adenda y el resultado anterior se reporta igual.

### 2.2 Parte subnacional — documentos en mano

| Archivo | Bytes | SHA-256 | Contenido verificado |
|---|---|---|---|
| `energia/ande-compilacion-estadistica-2001-2021.pdf` | 2.409.672 | `e8f628128bf233558656b1c32aa78e7a823a81e2134cef322cae62bc3bdf2bff` | Compilación Estadística 2001–2021 (Dirección de Planificación y Estudios, Depto. de Estudios Estadísticos, julio 2021). Generación por origen (Itaipú, Yacyretá, Acaray, térmicas) + balance, transmisión, distribución, comercialización, tarifas, RRHH, finanzas. Serie anual 2001–2021. |
| `energia/ANDE-Compilacion-Estadistica-2005-2025.pdf` | 23.624.696 | `3b3b68e7513f441c88ce248bbc03ebce9a1dc84af7ef98c0cb0cf3f343bb5f41` | Compilación Estadística 2005–2025, 71 pp. (portada verificada). Sus tablas por origen se verifican al extraerla (adenda por estructura); hasta entonces no se afirma su contenido por origen. |
| `energia/ANDE-Resumen-Estadistico-2021-2025.pdf` | 7.325.666 | `427cc98ccb564a226ec3f76ac96df352026709f4e1098e3c649599ba5ea65ffb` | Resumen Estadístico 2021–2025, 16 pp. (portada verificada). Mismo tratamiento que la compilación 2005–2025. |
| `energia/itaipu-memoria-anual-2025.pdf` | 11.263.028 | `498e60e075cc6c03461dae432cec45a000f2d812dad8d34558cfd11f9bfd6184` | Memoria Anual 2025. Producción 2025: 72.879 GWh; acumulada 3.124.679 GWh. Tabla mensual 2025 de suministro ANDE/ENBPar (total 72.447 GWh; ANDE 25.768; ENBPar 46.679). No se localizó tabla histórica multianual de producción en la extracción de texto. |
| `energia/eby-yacyreta-energias-mensuales-desde-puesta-en-marcha.pdf` | 1.096.506 | `61ce683c5e04ca8d0c91cf02bfbade8aad6a7b65d5270c29271f014febf7d81d` | Energías mensuales de Yacyretá desde puesta en marcha. Total desde inicio 226.757.194 MWh; máximo anual 20.866.302 MWh (2011). **Cobertura: solo hasta junio de 2012** (metadatos del PDF; ninguna etiqueta de año posterior). |
| `energia/eby-yacyreta-potencias-medias-mensuales-desde-puesta-en-marcha.pdf` | 1.094.764 | `912122ef1136241410e8714003d70e481d3a827544e0edd181bca244d6245c94` | Potencias medias mensuales de Yacyretá. Promedio desde inicio 1.445 MW. Misma cobertura: hasta junio de 2012. |
| `energia/olade-reporte-generacion-electrica-alc-n10-datos-2025.pdf` | 12.177.467 | `955a1ed180ed226340b3c598a035348484dbc643ac44777701e1e510c6585ef2` | Reporte mensual de Generación Eléctrica ALC N.º 10 (datos a sep 2025; 9 pp.). Regional por fuente, no por central ni serie por país. Contexto solamente (§6). |
| `datasets-nuevos-dominios/energia/hubenergia-metadatos-generacion-capacidad-consumo.pdf` | 221.501 | `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2` | Metadatos BID/OLADE sieLAC (10 pp., series 1991–2021, 27 países). **Metadatos, NO la base de datos.** |

- Licencias de los documentos subnacionales: **no localizada licencia expresa** en ninguno (ítem 9, D-LIC-2 pendiente). Uso interno con cita a la fuente + fecha/documento; la republicación de los archivos o sus tablas no está cubierta por una licencia expresa localizada. La ANDE es empresa pública del Estado paraguayo; Itaipú Binacional y la EBY son entes binacionales; sus publicaciones son documentos públicos (Ley 5282/14, acceso a la información pública), lo que no equivale a una licencia de reutilización localizada.
- Acaray: no tiene publicación propia; sus cifras viven dentro de los documentos de la ANDE (Compilación y comunicados mensuales). Cifras localizadas dentro de la ANDE: generación Acaray 2024, 767.745 MWh; 2023, 692.119 MWh. Desglose mensual en comunicados ANDE (ej. octubre 2026: 33.694 MWh; enero 2026: 95.563 MWh). Son cifras de prensa/comunicados, no una serie descargable en CSV/XLSX.

## 3. Hipótesis confirmatoria única — H3-E (nivel país)

**Enunciado.** El signo de b del ajuste R(t) = a·t^b, congelado con la serie anual 1980–2019, predice la dirección del cambio de R entre 2019 y 2024.

**Construcción de R (elección).**
- X_c(t): generación eléctrica (`electricity_generation_twh`, TWh) del país c en el año t, de OWID.
- T(t): suma de X_c sobre todos los países que son un solo país (se excluyen agregados regionales, organizaciones internacionales y «no asignado»; la lista concreta se fija en la adenda 1 por estructura).
- **R_c(t) = X_c(t) / (T(t) − X_c(t))**, misma forma parte/resto que Estado, Finanzas-mundo y BIS. Celdas vacías quedan vacías: no se interpola ni se imputa.
- Ajuste log-log R = a·t^b por mínimos cuadrados, t = año − 1979 (1980 → t = 1), solo valores > 0, **n ≥ 10 años** con dato en 1980–2019 para tener b.

**Congelamiento.** Los b por país se calculan una sola vez con 1980–2019 y se guardan en un CSV con su SHA-256 en la adenda 1, **antes de calcular cualquier valor de 2020–2024**. Si el CSV no se registra antes, H3-E no es confirmatoria.

**Resultado por país.** Dirección observada = signo de (R₂₀₂₄ − R₂₀₁₉). Entran los países con b congelado y R > 0 en 2019 y 2024; los excluidos se listan con su motivo.

**Estadístico.** Tasa de acierto del signo de b y acierto balanceado (promedio por clase), porque la clase mayoritaria puede dominar.

**Líneas base obligatorias.**
- (i) Clase mayoritaria de la dirección observada en esa población.
- (ii) Persistencia: se repite la dirección de (R₂₀₁₉ − R₂₀₁₄) (cinco años previos, misma longitud que el contraste).
- (iii) Nulo AR(1) sobre log₁₀ R: parámetros ajustados con 1980–2019, cinco pasos simulados hasta 2024, φ acotado a [0; 0,995], 2 000 réplicas, semilla 20261210 (elección), p = P(acierto nulo ≥ acierto observado). Mismo procedimiento que `estado_h3_prueba.py` y H3-BIS, con la ventana adaptada.
- IC95 por bootstrap sobre países (10 000 réplicas), no sobre observaciones.

**Criterio.** Se **sostiene** si el límite inferior del IC95 de la tasa de acierto de b supera la mejor de las líneas base (i) y (ii) y p(AR1) < 0,05. Se **falsa** si el IC95 incluye la mejor línea base. Si no, es **no concluyente**. Un acierto sobre el 50 % que no supere las bases no cuenta a favor de la teoría. No se ajusta ningún umbral después de ver datos.

**Sensibilidades declaradas (se reportan, no deciden).**
- Sin los cinco mayores generadores de 2019 (la lista se fija en la adenda 1 por estructura, sin calcular R ni b).
- Solo con países presentes en todos los años 1980–2024.
- Valor ponderado: acierto ponderado por X_c(2019).

**Salvedades que viajan con el resultado.** R está autocorrelacionada; la ventana 1980–2019 contiene la crisis de 2008 y la transición energética, y 2020–2024 contiene la pandemia y el choque de precios: un cambio de régimen entre ventanas reduce el acierto de cualquier signo congelado, no solo el de b. La generación OWID mezcla fuentes (hidro, térmica, etc.): R es sobre generación total, no por fuente. Los b ≥ 1 son banda descriptiva, no prueba de superlinealidad. La ventana de prueba 2019→2024 se eligió para que ningún valor visto entre en el contraste (Paraguay 2025 es la única fila vista y queda fuera de entrenamiento y de prueba).

## 4. Réplica prospectiva — H3-E-P

- **Qué se congela:** los b ajustados con 1980–2025. El CSV con su SHA-256 se registra por adenda **antes** de descargar los datos de 2026.
- **Qué se predice:** el signo de (R₂₀₂₆ − R₂₀₂₅), con los datos de 2026 de OWID.
- **Cuándo:** después de que OWID publique 2026; se registra la fecha de corte y el SHA-256 del archivo. Si no está disponible el 2027-06-30, adenda.
- **Mismas líneas base, mismo criterio que §3.**
- **Salvedad declarada:** la fila Paraguay 2025, ya vista, entra en el ajuste de b de la réplica; el contraste es 2026 (sin ver). Sensibilidad declarada: H3-E-P se reporta también sin Paraguay.

## 5. Parte subnacional (por planta/región: ANDE, Itaipú, Yacyretá, Acaray)

### 5.1 Lo especificable con lo que hay en mano — EXPLORATORIO, sin valor de contraste

- **R por origen (anual), desde las Compilaciones ANDE.** R_o(t) = generación del origen o / (generación total − generación del origen o), orígenes = Itaipú, Yacyretá, Acaray, térmicas. Serie anual 2001–2021 (Compilación 2001–2021) y, una vez verificadas sus tablas por extracción, 2005–2025 (Compilación 2005–2025). b por origen como **descripción solamente** (n = 4 orígenes; no hay prueba de signo con n = 4).
- **Concentración por origen y año** (cuota de cada origen sobre el total).
- **Itaipú, tabla mensual 2025** (suministro ANDE/ENBPar, Memoria Anual 2025) como descripción; producción acumulada 3.124.679 GWh como contexto.
- **Yacyretá, estacionalidad mensual 1994–2012** (series EBY hasta junio de 2012) como descripción.
- Cualquier hallazgo de esta sección es una hipótesis para un preregistro posterior, no un resultado.

### 5.2 PENDIENTE DEL DATO — no se congela ninguna hipótesis confirmatoria subnacional

Lo siguiente **no se puede especificar** con lo que hay en mano y queda marcado así, sin congelar a ciegas:

| Lo que falta | Estado | Qué lo desbloquearía |
|---|---|---|
| Serie mensual multianual por planta en CSV/XLSX (Itaipú, Yacyretá, Acaray) | **No localizada como descarga directa.** Itaipú: solo tabla mensual 2025 en la Memoria. Yacyretá: solo hasta junio 2012. Acaray: solo dentro de la ANDE. | Localizar la serie o extraerla de los PDFs con script versionado y SHA registrado |
| Yacyretá 2013–2026 | **No disponible como descarga directa.** Solo prensa y fuentes argentinas (totales anuales 16.071 GWh 2024; 16.103 GWh 2025; discrepancia sin resolver con La Tribuna, 20.000 GWh brutos 2025) | Fuente oficial EBY actualizada o recopilación de comunicados con procedencia |
| Serie separada de Acaray | **No existe publicación propia.** Solo dentro de la ANDE (anual y comunicados mensuales) | Extracción de la Compilación ANDE; no hay serie propia que localizar |
| Pérdidas de la ANDE, técnicas vs no técnicas (proxy de sombra, D-02) | **No verificado en los documentos en mano.** OWID no las trae (el balance anual cierra exacto, sin término residual). La desagregación técnica vs no técnica en las Compilaciones ANDE no está verificada: se verifica al extraerlas y, si no está, queda PENDIENTE DEL DATO | Extracción de las Compilaciones; si no está, gestión de acceso a la ANDE |
| Registros de despacho ANDE/CND (puente, D-02) | **No en mano** | Gestión de acceso a la ANDE/CND |
| Concesiones y tarifas por unidad | **No en mano** | Gestión de acceso / localización |

**Disparador explícito para un preregistro confirmatorio subnacional futuro:** series por nodo en mano con (i) procedencia documentada, (ii) SHA-256 registrado en el manifiesto, (iii) licencia revisada por indicador, y (iv) taxonomía D-02 verificada por el Capitán. Sin esas cuatro, no se escribe. Ese futuro documento no reabre este preregistro; es un documento aparte.

### 5.3 Nombramiento de hub y nodos — PENDIENTE DE VERIFICACIÓN D-02

La taxonomía D-02 (propuesta del 2026-11-12, §4) propone: hub central ANDE (distribuye activamente a todos los consumidores); generadores Itaipú/Yacyretá/Acaray como Nivel 1, NO hub (concentran, no distribuyen a todos); sombra por pérdidas no técnicas; puente por eventos de despacho. **D-02 es propuesta pendiente de verificación del Capitán y no está verificada.**

Este borrador está escrito sobre la maquinaria R/b/Roche, que no necesita la definición de hub: la parte confirmatoria (§3–§4) **no nombra a la ANDE como hub ni a las plantas como nodos**. El nombramiento queda como **punto pendiente de decisión del Capitán (§11, punto 1)**: sellar así (maquinaria solamente) o verificar D-02 primero y nombrar hub/nodos en el texto sellado. No se resuelve aquí.

## 6. OLADE / sieLAC — solo consulta con cita (D-LIC-1, decidida)

- **sieLAC NO es un insumo de ningún cómputo de este preregistro.** No se descarga su base, no se almacena en el workspace ni en el repo, no se transforma y no se distribuye.
- **Uso permitido (D-LIC-1, decisión del Capitán 2026-12-10):** consulta con cita a OLADE como fuente oficial + fecha de obtención de la información, conforme a §3(h), §5 y §7 de los términos de uso de OLADE (texto íntegro en ítem 4 §5; HTML guardado, 24.454 B, SHA-256 `48f4e6bc3d5892f02c8977ee11f71f3fb9b7a7ac59e05ed9dae854dafd5d0326`).
- **El registro en sieLAC no es la autorización del §3(a).** El registro (aprobado por el Capitán 2026-12-10) implica aceptar los términos sin reservas (§2 y §8), pero la autorización previa para almacenar/transformar/distribuir exige una solicitud aparte a OLADE (§3(a)/§3(f)). Si en el futuro se solicita y se obtiene, es una decisión nueva y una adenda; este texto no la anticipa.
- **Reporte OLADE Generación Eléctrica ALC N.º 10:** contexto solamente (regional por fuente, no por central). Se cita a OLADE como fuente oficial + fecha. Sin licencia expresa localizada (ítem 9 §4); no se redistribuye el PDF.
- **Metadatos BID/OLADE sieLAC (221.501 B):** metadatos solamente, no son datos.

## 7. Exploratorio (declarado, sin valor de contraste)

- Concentración por cuota de generación (índice de Herfindahl y cuota de los cinco mayores por año, a nivel país).
- Generación por fuente (hidro, térmica, etc.) como descripción, por país.
- Hindcast de H3-E con otras ventanas (por ejemplo, 1980–2014 contra 2014–2024).
- R por origen y concentración subnacional (§5.1).
- Cualquier hallazgo nuevo aquí es una hipótesis para un preregistro posterior, no un resultado.

## 8. Fuera de alcance

D-03 (luz como energía liberada, sin operacionalizar); hub distribuidor, sombra por fórmula (retirada), puente, disonancia, fractura, breach, switchover y semáforo del autor: sin operacionalización (glosario §4–§5, §8; D-03 y D-04 pendientes). No entran como evidencia. El hub por cuota de generación queda como exploración de concentración, no como definición de hub del marco.

## 9. Lo que se reporta pase lo que pase

H3-E con n, exclusiones, IC95 y las tres líneas base; H3-E-P cuando exista; los fallos con la misma prominencia que los aciertos; los hashes de entrada; el log. Si H3-E no supera las bases, el estudio lo dice en el resumen. La parte subnacional reporta el R por origen descriptivo y el estado actualizado de la tabla PENDIENTE DEL DATO (§5.2).

## 10. Qué cambia después de sellar

Nada de §3, §4 y §5.2 (hipótesis, estadístico, líneas base, criterio, y la condición de PENDIENTE DEL DATO). Todo cambio = adenda con fecha y motivo, sin tocar el texto original. Las marcas «(elección)» se pueden cambiar antes de sellar, no después.

## 11. Puntos pendientes de decisión del Capitán (antes de sellar)

1. **Nombramiento de hub/nodos (D-02).** El borrador no nombra a la ANDE como hub en la parte confirmatoria. Decidir: (a) sellar así, sobre la maquinaria R/b/Roche, o (b) verificar D-02 primero y nombrar hub/nodos en el texto sellado.
2. **D-LIC-2.** Criterio para las 5 fuentes sin licencia expresa localizada (ANDE, Itaipú, EBY, Reporte OLADE, DIGIES): uso interno con cita (práctica estándar, riesgo bajo) o pedir autorización/confirmación a cada organismo antes de republicar archivos o tablas.
3. **D-LIC-3.** Verificar los términos de los proveedores subyacentes de OWID (Energy Institute, Ember, EIA, Maddison) solo si el proyecto republica sus series crudas en lugar de la compilación OWID.
4. **D-LIC-4.** BIS, condición de no-cargo-adicional: solo aplica si algún producto con datos BIS se vende. Hoy no aplica; se vigila.
5. **Marcas «(elección)»:** ventana de prueba 2019→2024, semilla 20261210, generación (`electricity_generation_twh`) como variable X, regla n ≥ 10 años. Cambiables antes de sellar, no después.
6. **Alcance subnacional en este documento:** la opción (b) elegida pone la parte subnacional (exploratoria + PENDIENTE DEL DATO) en este mismo documento. El Capitán puede confirmar que se queda aquí o moverla al futuro documento subnacional.

## Fuentes citadas

- `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/item7-energia-preregistro.md` — expediente de decisión (opciones, precedente, recomendación, caveats; decisión (b) del Capitán 2026-12-10 ~04:02 CST).
- `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/item4-energia-olade.md` — inventario de Energía (series obtenidas con hashes; términos OLADE íntegros §5).
- `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/item9-licencias-por-indicador.md` — revisión de licencias (D-LIC-1 decidida 2026-12-10 ~04:17 CST: sieLAC solo consulta con cita; D-LIC-2/3/4 pendientes).
- `~/workspace/snt-repo/reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md` — modelo de estructura (sellado 2026-12-07; H3-BIS; adenda 1 por estructura).
- `~/workspace/snt-repo/reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md` — modelo de estructura (sellado 2026-12-05; H3 única confirmatoria; adendas append-only).
- `~/workspace/snt-taxonomia/energia-analisis-previos-2026-12-07.md` — estado de Energía: sin análisis SNT previo; archivos, hashes y «ya visto vs sin ver».
- `~/workspace/snt-taxonomia/drive-descargado-2026-12-04/propuesta-D01-D02-2026-11-12.md` — D-02 Energía (§4.1–§4.7): flujo, hub ANDE, sombra, puente, proxies y GAPs (propuesta pendiente de verificación).
- `~/workspace/snt-repo/AGENTS.md` — reglas del repo (datos reales primero; sin valores fabricados; reproducibilidad y procedencia).
- Manifiesto de entradas (§2): OWID `owid_energy.csv` 9.081.888 B, SHA-256 `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` (CC BY 4.0); ANDE Compilación 2001–2021 2.409.672 B, SHA-256 `e8f628128bf233558656b1c32aa78e7a823a81e2134cef322cae62bc3bdf2bff`; ANDE Compilación 2005–2025 23.624.696 B, SHA-256 `3b3b68e7513f441c88ce248bbc03ebce9a1dc84af7ef98c0cb0cf3f343bb5f41`; ANDE Resumen 2021–2025 7.325.666 B, SHA-256 `427cc98ccb564a226ec3f76ac96df352026709f4e1098e3c649599ba5ea65ffb`; Itaipú Memoria Anual 2025 11.263.028 B, SHA-256 `498e60e075cc6c03461dae432cec45a000f2d812dad8d34558cfd11f9bfd6184`; EBY energías mensuales 1.096.506 B, SHA-256 `61ce683c5e04ca8d0c91cf02bfbade8aad6a7b65d5270c29271f014febf7d81d`; EBY potencias medias 1.094.764 B, SHA-256 `912122ef1136241410e8714003d70e481d3a827544e0edd181bca244d6245c94`; OLADE Reporte ALC N.º 10 12.177.467 B, SHA-256 `955a1ed180ed226340b3c598a035348484dbc643ac44777701e1e510c6585ef2`; metadatos BID/OLADE 221.501 B, SHA-256 `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2`.

---

*Borrador preparado el 2026-12-10 sin análisis estadístico nuevo y sin inventar datos ni cifras. Todas las cifras citadas vienen de los documentos fuente indicados, con su hash. No es un preregistro sellado.*
