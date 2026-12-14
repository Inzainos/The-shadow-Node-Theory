# Preregistro — dominio Energía (Paraguay y mundo: país + plantas/regiones)

**Fecha de sellado:** 2026-12-14. **Estado: SELLADO.** El sello es el commit git que agrega este archivo; desde ese commit, solo adendas (append-only), con fecha y motivo, sin tocar este texto. El sellado externo es el release de Zenodo que contenga este commit. Origen: borrador del 2026-12-10 (`docs/cierre-huecos-2026-12-10/PREREGISTRO_ENERGIA_BORRADOR_2026-12-10.md`, se conserva como histórico), con las decisiones del Capitán del 2026-12-14 aplicadas.

**Vocabulario.** «Dominio Energía» nombra este dominio de datos; «generación eléctrica» nombra el dato (TWh generados). Ninguno de los dos es la «energía» metafórica del glosario (`docs/GLOSARIO_SNT.md`), que no entra aquí.

**Historial de decisiones que rigen este texto:**
- 2026-12-10 ~04:02 CST — opción (b): **un solo preregistro, país + subnacional** (por planta/región: ANDE, Itaipú, Yacyretá, Acaray). El expediente recomendaba la (c); el Capitán eligió la (b).
- 2026-12-10 ~04:17 CST — **D-LIC-1:** sieLAC solo consulta con cita; no se almacena, transforma ni distribuye (§6).
- 2026-12-14 — **D-02, opción (a):** se sella sobre la maquinaria R/b/Roche, **sin nombrar hub** en la parte confirmatoria. ANDE (hub central propuesto) e Itaipú/Yacyretá/Acaray (Nivel 1 propuesto) quedan en la parte subnacional, exploratoria y pendiente de verificación, con su disparador (§5.3).
- 2026-12-14 — **D-LIC-2:** ANDE, Itaipú, EBY y el Reporte OLADE: **uso interno con cita y fecha de consulta; no se redistribuye** (ni los archivos ni sus tablas). DIGIES queda para el dominio Salud.
- 2026-12-14 — **D-LIC-3:** se declara solo el uso de la **compilación OWID (CC BY 4.0)** con su cita; no se republican series crudas de los proveedores subyacentes.
- 2026-12-14 — **D-LIC-4** (BIS, condición de no cobrar adicional): sigue vigilándose; hoy no aplica (§6).
- 2026-12-14 — **Elecciones fijadas:** ventana de prueba 2019→2024; semilla 20261210; variable `electricity_generation_twh`; n ≥ 10 años por país.
- 2026-12-14 — **Orden de trabajo:** sellado → adenda 1 → adenda 2 → una corrida → resultado (§2.1).
- 2026-12-14 — **Criterio:** igual que BIS y Estado, y el caso «IC95 entero por debajo de la mejor línea base» se reporta explícitamente como tal (§3).
- 2026-12-14 — **Denominador:** panel constante como análisis **principal**; total con entradas como sensibilidad (§3).
- 2026-12-14 — **Parte subnacional:** se queda en este documento, exploratoria (§5).

## 0. Qué es este documento

Un solo preregistro, país + subnacional. Sigue la estructura de los preregistros de Estado (`PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md`) y BIS (`PREREGISTRO_BIS_FINANZAS_2026-12-07.md`):

1. Datos y procedencia (fuentes, licencias, SHA-256 de cada entrada verificado por script antes de leer, logs).
2. Unidad de análisis.
3. Reparto ya visto / sin ver (lo visto es exploratorio; solo lo no visto puede ser confirmatorio).
4. Hipótesis confirmatoria (estadístico, criterio explícito, líneas base obligatorias, IC).
5. Exploratorio declarado (sin valor de contraste).
6. Fuera de alcance.
7. Lo que se reporta pase lo que pase.

**Regla del precedente:** el nivel del preregistro sigue la unidad del dato en mano. La parte país es ejecutable (OWID en el repo). La parte subnacional se escribe aquí en dos mitades: lo especificable con lo que hay en mano (exploratorio, §5.1) y lo **PENDIENTE DEL DATO** (§5.2). Ninguna hipótesis confirmatoria subnacional se sella en este texto.

## 1. Qué datos ya se vieron

- **OWID (`owid_energy.csv`):** solo la fila Paraguay 2025 y las dimensiones del archivo (19.494 filas × 130 columnas; Paraguay 46 filas, 1980–2025). Fila Paraguay 2025, vista: generación eléctrica 45,35 TWh, hidro 45,11 TWh (99,47 %), demanda 29,65 TWh, importaciones netas −15,7 TWh, per cápita 6.466 kWh. **Todo lo demás de la serie OWID está sin ver.** El archivo se versionó en el repo el 2026-12-14 sin leer ningún valor.
- **Documentos del dominio Energía descargados el 2026-12-10:** se vieron portadas, tamaños y metadatos (§2.2). No se ha calculado R, b ni bandas sobre ninguno. No existe análisis SNT previo del dominio Energía.
- **Fuga parcial, declarada:** la fila Paraguay 2025 informa, de lejos, el sentido del cambio de R de Paraguay en el último año. Por eso la ventana de prueba de H3-E es 2019→2024 y **excluye 2025 para todos los países**. La réplica prospectiva H3-E-P (§4) usa 2025 solo en el ajuste y contrasta 2026 (sin ver).
- **Lo que se leerá antes de la corrida, declarado:** (a) en la adenda 1, la estructura del archivo (nombres de columnas, códigos y etiquetas de entidad) y **qué celdas de `electricity_generation_twh` están vacías o no** por país y año 1980–2024, para fijar el panel constante; es disponibilidad, no valores; (b) en la adenda 2, los **valores de 1980–2019** (ventana de ajuste), con los que se congelan los b y se elige el top-5 de 2019. Ningún valor de 2020–2024 se lee antes de la corrida única.

## 2. Datos y verificación

### 2.1 Parte país — OWID

- Fuente: Our World in Data, *Energy dataset*, `https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv`, descargado el 2026-11-07. En el repo: `reconstruction_real/data/energia/owid_energy.csv`, 9.081.888 B, SHA-256 `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` (también en `docs/cierre-huecos-2026-12-10/MANIFIESTO-EVIDENCIA-ENERGIA-2026-12-10.md`).
- Licencia: **CC BY 4.0** (compilación OWID), con cita a Our World in Data y a sus fuentes (Energy Institute, Statistical Review of World Energy 2026; Ember, Yearly Electricity Data 2026; U.S. EIA; Maddison Project Database). **D-LIC-3:** solo se usa y se redistribuye la compilación OWID; si algún día se republican las series crudas de esos proveedores, sus términos se revisan antes, por adenda.
- Variable confirmatoria: `electricity_generation_twh` (generación eléctrica total, TWh).
- Cada script comprueba el SHA-256 de cada entrada y aborta si no coincide; guarda los hashes junto a cada resultado y escribe log (hora, archivo, filas leídas, filas descartadas y por qué).
- Unidad: **país**. La parte país no distingue plantas ni empresas (OWID no separa ANDE / Itaipú / Yacyretá / Acaray).
- **Orden de trabajo (obligatorio):**
  1. Se sella este texto (commit propio, sin cálculo).
  2. **Adenda 1 — estructura, sin calcular:** fija el mapeo de columnas; la lista de entidades excluidas por no ser un solo país (agregados regionales, de ingreso o de organizaciones, entidades históricas, «no asignado»), decidida por códigos y etiquetas; la lista del **panel constante** (§3) leída de la disponibilidad de celdas; y el SHA-256 del script de análisis. No se calcula R, b ni ningún valor.
  3. **Adenda 2 — congelamiento:** el script, en modo de congelamiento, lee solo 1980–2019 (descarta las demás filas al leer), calcula los b por país para el análisis principal y para la sensibilidad, elige el **top-5 de generadores de 2019 leyendo los valores de 2019, dentro de la ventana de ajuste**, y escribe un CSV. La adenda 2 registra ese CSV con su SHA-256 **antes** de leer cualquier valor de 2020–2024.
  4. **Una sola corrida** de la prueba, que exige el SHA-256 del CSV de la adenda 2.
  5. **Resultado** por adenda, tal como salga.
  Si el script se cambia después de ver resultados, el cambio es una adenda y el resultado anterior se reporta igual.

### 2.2 Parte subnacional — documentos en mano

| Archivo | Bytes | SHA-256 | Contenido verificado |
|---|---|---|---|
| `ande-compilacion-estadistica-2001-2021.pdf` | 2.409.672 | `e8f628128bf233558656b1c32aa78e7a823a81e2134cef322cae62bc3bdf2bff` | Compilación Estadística 2001–2021 (Dirección de Planificación y Estudios, julio 2021). Generación eléctrica por origen (Itaipú, Yacyretá, Acaray, térmicas) + balance, transmisión, distribución, comercialización, tarifas, RRHH, finanzas. Serie anual 2001–2021. |
| `ANDE-Compilacion-Estadistica-2005-2025.pdf` | 23.624.696 | `3b3b68e7513f441c88ce248bbc03ebce9a1dc84af7ef98c0cb0cf3f343bb5f41` | Compilación Estadística 2005–2025, 71 pp. (portada verificada). Sus tablas por origen se verifican al extraerla; hasta entonces no se afirma su contenido por origen. |
| `ANDE-Resumen-Estadistico-2021-2025.pdf` | 7.325.666 | `427cc98ccb564a226ec3f76ac96df352026709f4e1098e3c649599ba5ea65ffb` | Resumen Estadístico 2021–2025, 16 pp. (portada verificada). Mismo tratamiento. |
| `itaipu-memoria-anual-2025.pdf` | 11.263.028 | `498e60e075cc6c03461dae432cec45a000f2d812dad8d34558cfd11f9bfd6184` | Memoria Anual 2025. Producción 2025: 72.879 GWh; acumulada 3.124.679 GWh. Tabla mensual 2025 de suministro ANDE/ENBPar (total 72.447 GWh; ANDE 25.768; ENBPar 46.679). Sin tabla histórica multianual localizada. |
| `eby-yacyreta-energias-mensuales-desde-puesta-en-marcha.pdf` | 1.096.506 | `61ce683c5e04ca8d0c91cf02bfbade8aad6a7b65d5270c29271f014febf7d81d` | Generación eléctrica mensual de Yacyretá desde la puesta en marcha. Total 226.757.194 MWh; máximo anual 20.866.302 MWh (2011). **Cobertura: solo hasta junio de 2012.** |
| `eby-yacyreta-potencias-medias-mensuales-desde-puesta-en-marcha.pdf` | 1.094.764 | `912122ef1136241410e8714003d70e481d3a827544e0edd181bca244d6245c94` | Potencias medias mensuales de Yacyretá. Promedio 1.445 MW. Hasta junio de 2012. |
| `olade-reporte-generacion-electrica-alc-n10-datos-2025.pdf` | 12.177.467 | `955a1ed180ed226340b3c598a035348484dbc643ac44777701e1e510c6585ef2` | Reporte mensual de Generación Eléctrica ALC N.º 10 (datos a sep 2025; 9 pp.). Regional por fuente. Contexto solamente (§6). |
| `hubenergia-metadatos-generacion-capacidad-consumo.pdf` | 221.501 | `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2` | Metadatos BID/OLADE sieLAC (10 pp.). **Metadatos, no la base de datos.** |

- **Licencias (D-LIC-2, decidida):** ANDE, Itaipú, EBY y el Reporte OLADE no tienen licencia expresa localizada (`docs/cierre-huecos-2026-12-10/item9-licencias-por-indicador.md`). Se usan **internamente, con cita a la fuente y fecha de consulta; no se redistribuyen** los archivos ni sus tablas. Los PDF no están en el repo; sus hashes viven en el manifiesto de evidencia. La ANDE es empresa pública; Itaipú Binacional y la EBY son entes binacionales; sus publicaciones son públicas (Ley 5282/14), lo que no equivale a una licencia de reutilización.
- Acaray no tiene publicación propia; sus cifras viven en documentos de la ANDE (generación 2024: 767.745 MWh; 2023: 692.119 MWh; comunicados mensuales). Son cifras de comunicados, no una serie descargable.

## 3. Hipótesis confirmatoria única — H3-E (nivel país)

**Enunciado.** El signo de b del ajuste R(t) = a·t^b, congelado con la serie anual 1980–2019, predice la dirección del cambio de R entre 2019 y 2024.

**Construcción de R.**
- X_c(t): generación eléctrica (`electricity_generation_twh`, TWh) del país c en el año t.
- Entidades: solo las que son un solo país; las excluidas se fijan en la adenda 1 por códigos y etiquetas.
- **Análisis PRINCIPAL — panel constante.** P = países con celda no vacía de `electricity_generation_twh` en **todos** los años 1980–2024 (lista fijada en la adenda 1). T_P(t) = Σ_{c∈P} X_c(t). **R_c(t) = X_c(t) / (T_P(t) − X_c(t))** para c ∈ P. Así el denominador no cambia de composición entre años.
- **Sensibilidad — total con entradas.** T(t) = suma de X_c sobre todos los países con dato en el año t; R_c(t) = X_c(t) / (T(t) − X_c(t)). El denominador crece cuando entran países a la cobertura, lo que empuja los b hacia abajo por construcción; por eso no es el análisis principal.
- **Sesgo declarado del panel constante:** favorece países estables con series largas; excluye los nacidos o reconfigurados después de 1991 (ex URSS, ex Yugoslavia, ex Checoslovaquia y otros) y los que tengan huecos. El resultado principal se refiere a esa población, no a «todos los países».
- Celdas vacías quedan vacías: no se interpola ni se imputa.
- Ajuste log-log R = a·t^b por mínimos cuadrados, t = año − 1979 (1980 → t = 1), solo valores > 0, **n ≥ 10 años** con dato en 1980–2019 por país para tener b.

**Congelamiento.** Los b por país se calculan una sola vez con 1980–2019 y se guardan en un CSV cuyo SHA-256 registra la adenda 2, **antes de leer cualquier valor de 2020–2024**. Si el CSV no se registra antes, H3-E no es confirmatoria.

**Resultado por país.** Dirección observada = signo de (R₂₀₂₄ − R₂₀₁₉). Entran los países con b congelado y R > 0 en 2019 y 2024; los excluidos se listan con su motivo.

**Estadístico.** Tasa de acierto del signo de b y acierto balanceado (promedio por clase).

**Líneas base obligatorias.**
- (i) Clase mayoritaria de la dirección observada en esa población.
- (ii) Persistencia: se repite la dirección de (R₂₀₁₉ − R₂₀₁₄). Si falta R₂₀₁₄ (solo posible en la sensibilidad total con entradas), la persistencia no predice y cuenta como fallo, como en `estado_h3_prueba.py`.
- (iii) Nulo AR(1) sobre log₁₀ R: parámetros ajustados con 1980–2019, cinco pasos simulados hasta 2024, φ acotado a [0; 0,995], 2 000 réplicas, semilla 20261210, p = P(acierto nulo ≥ acierto observado). Mismo procedimiento que `estado_h3_prueba.py` y H3-BIS, con la ventana adaptada.
- IC95 por bootstrap sobre países (10 000 réplicas, misma semilla).

**Criterio (igual que BIS y Estado).** Se **sostiene** si el límite inferior del IC95 de la tasa de acierto de b supera la mejor de las líneas base (i) y (ii) y p(AR1) < 0,05. Se **falsa** si el IC95 incluye la mejor línea base. Si no, es **no concluyente**. **Además, si el límite superior del IC95 queda por debajo de la mejor línea base, el veredicto se reporta como «no concluyente — por debajo de la línea base»**, con esas palabras, en el resumen y en la adenda del resultado: el signo de b acierta menos que la base, y esa regla no lo llama «falsa» solo por cómo está escrita. Un acierto sobre el 50 % que no supere las bases no cuenta a favor de la teoría. No se ajusta ningún umbral después de ver datos.

**Sensibilidades declaradas (se reportan, no deciden).**
- Total con entradas (arriba).
- Sin los cinco mayores generadores de 2019 (elegidos en la adenda 2 leyendo valores de 2019, dentro de la ventana de ajuste): se quitan de la población puntuada, como en H3-BIS; el denominador T_P no cambia.
- Ponderada: acierto ponderado por X_c(2019).

**Salvedades que viajan con el resultado.** R está autocorrelacionada; 1980–2019 contiene la crisis de 2008 y la transición energética, y 2020–2024 la pandemia y el choque de precios: un cambio de régimen entre ventanas reduce el acierto de cualquier signo congelado, no solo el de b. R es sobre generación eléctrica total, no por fuente. Los b ≥ 1 son banda descriptiva, no prueba de superlinealidad. R es un **R-análogo** (cuota de un país frente al resto del panel): b < 0 puede salir por construcción cuando el total crece o unos pocos países crecen mucho; no se lee como «el nodo gana terreno».

## 4. Réplica prospectiva — H3-E-P

- **Qué se congela:** los b ajustados con 1980–2025 (mismo panel y misma regla). El CSV con su SHA-256 se registra por adenda **antes** de descargar los datos de 2026.
- **Qué se predice:** el signo de (R₂₀₂₆ − R₂₀₂₅), con los datos de 2026 de OWID.
- **Cuándo:** después de que OWID publique 2026; se registran la fecha de corte y el SHA-256 del archivo. **Fecha límite: 2027-06-30**; si no está disponible, adenda.
- **Mismas líneas base, mismo criterio que §3** (persistencia: dirección de R₂₀₂₅ − R₂₀₂₄; un paso en el nulo AR(1)).
- **Salvedad declarada:** la fila Paraguay 2025, ya vista, entra en el ajuste; el contraste es 2026 (sin ver). H3-E-P se reporta también sin Paraguay. Si el panel constante pierde países en 2025–2026, se reporta con el panel que tenga dato y se declara.

## 5. Parte subnacional (por planta/región: ANDE, Itaipú, Yacyretá, Acaray) — exploratoria

### 5.1 Lo especificable con lo que hay en mano — EXPLORATORIO, sin valor de contraste

- **R por origen (anual), desde las Compilaciones ANDE.** R_o(t) = generación eléctrica del origen o / (generación total − generación del origen o); orígenes = Itaipú, Yacyretá, Acaray, térmicas. Serie anual 2001–2021 y, una vez verificadas sus tablas por extracción, 2005–2025. b por origen como **descripción solamente** (n = 4 orígenes; sin prueba de signo).
- **Concentración por origen y año** (cuota de cada origen sobre el total).
- **Itaipú, tabla mensual 2025** (Memoria Anual 2025) como descripción.
- **Yacyretá, estacionalidad mensual 1994–2012** como descripción.
- Cualquier hallazgo de esta sección es una hipótesis para un preregistro posterior, no un resultado.

### 5.2 PENDIENTE DEL DATO — no se congela ninguna hipótesis confirmatoria subnacional

| Lo que falta | Estado | Qué lo desbloquearía |
|---|---|---|
| Serie mensual multianual por planta en CSV/XLSX (Itaipú, Yacyretá, Acaray) | **No localizada como descarga directa.** Itaipú: solo tabla mensual 2025. Yacyretá: solo hasta junio 2012. Acaray: solo dentro de la ANDE. | Localizar la serie o extraerla de los PDF con script versionado y SHA registrado |
| Yacyretá 2013–2026 | **No disponible como descarga directa.** Solo prensa y fuentes argentinas (16.071 GWh 2024; 16.103 GWh 2025; discrepancia sin resolver con La Tribuna, 20.000 GWh brutos 2025) | Fuente oficial EBY actualizada o recopilación de comunicados con procedencia |
| Serie separada de Acaray | **No existe publicación propia** | Extracción de la Compilación ANDE |
| Pérdidas de la ANDE, técnicas vs no técnicas | **No verificado en los documentos en mano.** OWID no las trae | Extracción de las Compilaciones; si no está, gestión de acceso a la ANDE |
| Registros de despacho ANDE/CND | **No en mano** | Gestión de acceso a la ANDE/CND |
| Concesiones y tarifas por unidad | **No en mano** | Gestión de acceso / localización |

**Disparador para un preregistro confirmatorio subnacional futuro:** series por nodo en mano con (i) procedencia documentada, (ii) SHA-256 registrado en el manifiesto de evidencia, (iii) licencia revisada por indicador y (iv) taxonomía D-02 verificada por el Capitán. Sin las cuatro, no se escribe. Ese documento futuro no reabre este preregistro.

### 5.3 Hub y nodos — D-02, opción (a): no se nombran en la parte confirmatoria

La parte confirmatoria (§3–§4) usa solo la maquinaria R/b/Roche y **no nombra hub ni nodos**. La taxonomía D-02 (propuesta del 2026-11-12) queda aquí, **exploratoria y pendiente de verificación**: hub central propuesto = ANDE (distribuye a todos los consumidores); Nivel 1 propuesto = Itaipú, Yacyretá y Acaray (concentran generación eléctrica, no distribuyen a todos); sombra propuesta por pérdidas no técnicas; puente propuesto por eventos de despacho. Ninguno de esos nombres entra como evidencia hasta que se cumpla el disparador de §5.2, punto (iv).

## 6. OLADE / sieLAC y BIS

- **sieLAC no es insumo de ningún cómputo** (D-LIC-1): no se descarga su base, no se almacena, no se transforma, no se distribuye. Uso permitido: consulta con cita a OLADE y fecha de obtención, conforme a §3(h), §5 y §7 de sus términos (texto íntegro en `docs/cierre-huecos-2026-12-10/item4-energia-olade.md` §5; HTML guardado, 24.454 B, SHA-256 `48f4e6bc3d5892f02c8977ee11f71f3fb9b7a7ac59e05ed9dae854dafd5d0326`). El registro en sieLAC no es la autorización previa de su §3(a); pedirla sería una decisión nueva y una adenda.
- **Reporte OLADE Generación Eléctrica ALC N.º 10:** contexto solamente; D-LIC-2 (uso interno con cita y fecha de consulta; no se redistribuye).
- **Metadatos BID/OLADE sieLAC:** metadatos, no datos.
- **D-LIC-4 (BIS):** la condición de no cobrar adicional solo aplica si algún producto con datos del BIS se vende. Hoy no aplica; se vigila y, si cambia, se registra por adenda en el preregistro del BIS.

## 7. Exploratorio (declarado, sin valor de contraste)

- Concentración de la generación eléctrica (Herfindahl y cuota de los cinco mayores por año, a nivel país).
- Generación eléctrica por fuente (hidro, térmica, etc.) como descripción.
- Hindcast de H3-E con otras ventanas (por ejemplo, 1980–2014 contra 2014–2024), solo después de la corrida única.
- R por origen y concentración subnacional (§5.1).

## 8. Fuera de alcance

D-03 (luz como energía liberada, sin operacionalizar); hub distribuidor, sombra por fórmula (retirada), puente, disonancia, fractura, breach, switchover y semáforo: sin operacionalización (glosario §4–§5, §8). No entran como evidencia. El hub por cuota de generación eléctrica queda como exploración de concentración, no como definición de hub.

## 9. Lo que se reporta pase lo que pase

H3-E con n, exclusiones, IC95 y las tres líneas base, para el análisis principal y las tres sensibilidades; H3-E-P cuando exista; los fallos con la misma prominencia que los aciertos; los hashes de entrada y del script; el log. Si H3-E no supera las bases, el resumen lo dice. La parte subnacional reporta el R por origen descriptivo y el estado de la tabla PENDIENTE DEL DATO (§5.2).

## 10. Qué cambia después de sellar

Nada de §3, §4 y §5.2 (hipótesis, estadístico, líneas base, criterio, panel, ventana, semilla, variable, regla n ≥ 10 y la condición de PENDIENTE DEL DATO). Todo cambio es una adenda con fecha y motivo, sin tocar este texto.

## Fuentes citadas

- `docs/cierre-huecos-2026-12-10/PREREGISTRO_ENERGIA_BORRADOR_2026-12-10.md` — borrador de origen (histórico).
- `docs/cierre-huecos-2026-12-10/item7-energia-preregistro.md` — expediente de decisión (opciones, recomendación, decisión (b)).
- `docs/cierre-huecos-2026-12-10/item4-energia-olade.md` — inventario del dominio Energía (series obtenidas con hashes; términos OLADE íntegros §5).
- `docs/cierre-huecos-2026-12-10/item9-licencias-por-indicador.md` — revisión de licencias (D-LIC-1 a D-LIC-4).
- `docs/cierre-huecos-2026-12-10/MANIFIESTO-EVIDENCIA-ENERGIA-2026-12-10.md` — manifiesto de evidencia (bytes y SHA-256 de todas las entradas).
- `reconstruction_real/data/energia/LEEME.md` y `PROCEDENCIA-owid-energy.md` — procedencia del CSV de OWID.
- `reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md` y `PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md` — modelos de estructura y de criterio.
- `docs/GLOSARIO_SNT.md` — vocabulario fuera de alcance.
- La propuesta D-02 (2026-11-12) vive en Drive (`drive-descargado-2026-12-04/propuesta-D01-D02-2026-11-12.md`), no en el repo; aquí solo se cita su contenido como propuesta pendiente.
- `AGENTS.md` — reglas del repo.

---

*Texto sellado el 2026-12-14, sin análisis estadístico previo y sin inventar datos ni cifras. Todas las cifras citadas vienen de los documentos fuente indicados, con su hash.*
