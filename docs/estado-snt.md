# Estado (Paraguay): la Teoría del Nodo Sombra aplicada al aparato estatal

**Fractal Core Research** — Segunda aplicación SNT a un dominio nuevo después de Ueno (tras Finanzas-mundo)
**Fecha:** 2026-11-07 · **Fuentes:** DNCP (OCDS, bulk 2010–2022 + releases 2025/2026) y MEF API v1 (PGN 2023–2026, deuda al 2026-10-21), datos públicos · **Licencia:** datos públicos (DNCP OCDS / MEF datos abiertos)
**Archivos:** `datasets-nuevos-dominios/estado/slim/dncp_2022/` a `dncp_2026/` (64 tablas slim, 4,833,645 filas), `datasets-nuevos-dominios/estado/mef-api/salida/` (PGN + deuda), `estado-snt-valores.csv` (R-análogo por entidad compradora), `estado-snt-valores-proveedores.csv` (R-análogo por proveedor), `aplicar_snt_estado.py` (script de esta aplicación), `aplicar_snt_estado_proveedores.py` (extensión proveedores), `estado-snt-verificacion.json` y `estado-snt-verificacion-proveedores.json` (verificación)
**Documento base:** `finanzas-mundo-snt.md` (molde: plantilla por dominio, R-análogo, bandas Roche, fichas)

**Principio (Elán):** la teoría es invariante de escala y universal; misma aritmética, datos distintos por dominio. La taxonomía es PER DOMINIO: cada entidad se mide con su propia serie y su propio umbral, normalizado dentro de su dominio. **Entidades y agregados ÚNICAMENTE, cero personas** (regla de nombres de Elán). Todo lo estimado va etiquetado **ESTIMADO**; nunca es fecha de quiebra. b es descriptor de deriva, no prueba de mecanismo; b ≥ 1 es banda descriptiva sin clasificar, NUNCA prueba de superlinealidad.

## 0. Qué es esto y qué no es

Este documento somete el dominio Estado (Paraguay) a la SNT con la plantilla por dominio (flujo, luz, hub, sombra, puente) y la ficha por nodo (origen, posición, naturaleza, patrón), usando como molde el caso Ueno (`modelo-ueno-resultados-v2.md`, `rastro-del-dinero-ueno.md`) y la aplicación Finanzas-mundo. Es el segundo dominio nuevo sometido completo a la SNT después de Ueno, y el primero que baja al nivel de entidad dentro de un Estado: aquí el nodo es la entidad compradora, no el país.

**Lo que SÍ hace:** define el flujo, la luz, el hub y la sombra del aparato estatal paraguayo con los datos DNCP + MEF; construye el análogo de R(t) por entidad; define bandas tipo Roche desde la serie propia de cada entidad; identifica los nodos sombra por observables; lee la red estatal como red micelial/fractal en el nivel municipal (sin competencia entre municipios, regla de Elán).

**Lo que NO hace:** no prueba mecanismos (la deriva describe, no explica); no predice fechas de falla; no ve los fondos que no pasan por DNCP (el MEF como Tesoro, Itaipú/Yacyretá, los fideicomisos y fondos que no licitan — ver §9, gaps 1–3); no mide ASI (sin datos de eventos conductuales) ni u (NULL en todos los dominios); no mide el puente (sin dataset).

**El caso plantilla (Ueno) como referencia:** R(t) = fondos públicos en el hub / fondos públicos en el resto del sistema. Cruce Roche-R (0.10) en dic 2024 (R = 0.1021); b = 0.383/0.436 (dic 2024–nov 2025); Roche-C = 1.08 (dic 2024); Roche-S = 0.463 (2 nov 2026); ACO-A con resolución BCP 2 nov 2026 y absorción por 7 bancos. La lección metodológica que se traslada: el hub se ve a nivel de entidad, la deriva se mide con ventana + origen de t + n, y el umbral no se transfiere mecánicamente de un sistema a otro. **La conexión directa con este documento:** el IPS es el hub de Ueno (sus fondos estaban en Ueno; Roche-C se mide sobre fondos IPS) y aquí el IPS es uno de los tres macro-hubs del Estado (15.08% del valor licitado 2025).

## 1. La plantilla aplicada a Estado

| Elemento | Estado (este documento) | Ueno (molde) |
|---|---|---|
| **Flujo** | Fondos públicos contratados: valor licitado (tender) y valor adjudicado (award) por entidad compradora, en guaraníes | Dinero y crédito; fondos públicos en Ueno |
| **Luz** | Licitar (modalidad competitiva), rendir cuentas (ejecución del PGN), dejar trazabilidad (registro DNCP completo, oferentes) | Capital, provisión, auditoría, cuota al FGD, límite a partes relacionadas |
| **Hub** | Las entidades que concentran el valor licitado (Nivel 0: MSPBS 27.71%, MOPC 16.52%, IPS 15.08% en 2025; top 3 = 59.3%) | Continental, Itaú, Ueno (híbrido) |
| **Sombra** | Las entidades que mueven flujo sin pagar la luz (no-competitiva, oferente único, ejecución baja) y las que no aparecen en DNCP teniendo PGN grande (MEF, Caja de Bancos) | Empresa salvadora, cooperativa fuera de FGD, financiera que presta a su grupo |
| **Puente** | El funcionario que mueve fondos de un lado a otro y cobra por saber dónde están (definición de Elán) — **rol definido, NO medido con estos datos** (gap, §9) | Fintech wallet, casa de bolsa que coloca CDA |

> **NOTA C-01 (2026-11-10) — desviación luz / hub / puente registrada, no corregida como redefinición.** La operacionalización de esta tabla es un **coste de cumplir la regla, no la luz de Elán** (luz vigente, 2026-11-09: energía cinética que libera un sistema complejo / nodo en movimiento que no está en decaimiento ni entró en ACO-A; **ASI la crea, nunca al revés**). El hub aquí medido es un **concentrador** (entidades que concentran el valor licitado), no un distribuidor activo (hub vigente, 2026-11-09: distribuye/redistribuye energía activamente entre TODOS sus nodos). El puente aquí nombrado (el funcionario) **no es mismo nivel + de inicio + efímero** (puente vigente, 2026-11-09); la etiqueta "(definición de Elán)" en la fila Puente es engañosa — Elán nombró al funcionario como ejemplo el 6 nov bajo la plantilla vieja, pero su definición de puente es la del 9 nov, y choca con "cero personas" (§1, línea 8): la tensión se registra en el llenado (D-04) y la decisión es de Elán. La fórmula de sombra "sin pagar la luz" está **RETIRADA**. Los números de este documento no cambian; cambia su lectura. Redefinir la luz por dominio (D-03) y el puente por dominio (D-04) son decisiones de Elán pendientes. Llenado completo en `taxonomia-por-dominio-llenada-2026-11-10.md` §3 (con la tensión del puente en §3.1). Advertencia (2026-11-10 ~20:19): no mezclar ruptura (cruzar el Muro de los 5 Eventos) con los 5 modos de decaimiento del ACO-A; la fractura es la forma visible del decaimiento, no un desenlace aparte.

## 2. FLUJO: qué se mide y por qué

El flujo son los fondos públicos contratados. Dos series, una primaria y una de contraste:

| Serie | Qué mide del flujo | Cobertura |
|---|---|---|
| **Primaria — valor LICITADO por buyer y año de publicación** (records.csv bulk + main.csv 2025/2026, status complete/active, solo PYG) | Lo que la entidad ofrece gastar: el flujo comprometido en la licitación | 45,865 tenders leídos; ventana de ajuste 2012–2025; total ventana **Gs 132.77 billones**; 2025: **Gs 24.98 billones** (8,292 procesos) |
| **Secundaria — valor ADJUDICADO por buyer y año de adjudicación** (awards.csv, con join al tender: bulk por compiledRelease/id, 2025/2026 por main_ocid; 100% en ambos) | Lo que efectivamente se comprometió con un proveedor | 109,498 awards leídos, 109,386 únicos; total sistema ventana **Gs 175.18 billones** (el año de adjudicación no coincide con el de publicación: no se comparan año a año) |
| **PGN (MEF API v1)** — vigente/ejecutado por entidad | El presupuesto asignado por ley: el techo del flujo | 430 filas entidad-año 2023–2026; 2025: vigente **Gs 142.33 billones**, ejecutado **Gs 118.89 billones (83.5%)** |
| **Deuda (MEF API v1)** — saldo por tramo al 2026-10-21 | El stock de deuda que financia el flujo | 437 tramos; total **USD 22,569.11 M** (externa 18,519.33; interna 4,049.79) |

**Por qué la serie primaria es la licitada y no la adjudicada:** el buyer viene en la fila del tender (sin joins, sin atribución perdida). El campo `awards.buyer/id` NO es el comprador: está vacío en 24,113/24,215 del bulk y no coincide con el buyer del tender en 16,545/16,545 en 2025 — no se usa. Los awards 2023/2024 no se pueden atribuir a buyer (sus tenders no están en ningún archivo: 0 joins por OCID ni por main_id; su buyer_name cubre solo 0.4% del valor 2023 y 8.0% del 2024): aportan solo al TOTAL del sistema. Cobertura de atribución del valor adjudicado por año: 2012: 83%, 2013: 51%, 2014: 59%, 2015: 68%, 2016: 70%, 2017: 81%, 2018: 75%, 2019: 70%, 2020: 71%, 2021: 56%, 2022: 68%, 2023: 61%, 2024: 62%, 2025–2026: 100%.

**El buyer es el nodo correcto.** Cuando buyer ≠ procuringEntity (10,253 filas del bulk), la segunda es una UOC (Unidad Operativa de Contratación) del primero: "Comando en Jefe UOC 1 / Ministerio de Defensa Nacional" compra para el MDN; "Facultad de Ingeniería / Universidad Nacional de Asunción" compra para la UNA. El id DNCP-SICP-CODE es estable entre archivos (339 de los 342 buyers de 2025 están en el bulk 2022).

**Los archivos son snapshots por año de release, disjuntos por OCID** (solape 0 entre bulk/2025/2026). El bulk 2010–2022 es parcial (29,607 procesos para 13 años; el registro OCP totaliza 246,686 licitaciones 2011–2026). **El pooling por año de publicación recupera lo que el bulk solo no ve:** MOPC 2019 suma Gs 0.41 billones en el bulk y Gs 9.70 billones pooled (5.82 del archivo 2025 + 3.47 del 2026) — los mega-tenders de la Ruta Nº 9 (LPI Gs 1,163 mil M) y la Franja Costera (Gs 675 mil M) se publicaron en 2019 pero sus releases se compilaron en 2025/2026. Sin pooling, el 96% del valor MOPC 2019 se pierde. **Los años 2023–2024 son DELGADOS** (1,195 y 1,719 procesos vs 8,292 en 2025: no hay main.csv 2023/2024): el ajuste se reporta con y sin esos años (sensibilidad, §6).

**Solo PYG.** Los montos en USD se EXCLUYEN y se reportan aparte: 262 awards en USD suman **USD 3,795.25 billones** — absurdo frente a un PIB de ~USD 45 mil M (top: USD 504,411,573,875 con buyer vacío) = corrupción de etiqueta de moneda, no flujo real. Tendidos USD excluidos: USD 3,117,956,141 en total (2025: USD 1,114,586,569; 2026: USD 1,856,517,466). **Excluidos por status** (cancelled/unsuccessful: no hubo flujo): Gs 2.78 billones en 2025, el mayor año; Gs 0.94 billones en 2022.

**El flujo licitado por año (Gs billones, complete/active PYG):** 2012: 3.02 (225 procesos) · 2013: 0.82 (799) · 2014: 2.88 (1,219) · 2015: 2.54 (1,192) · 2016: 4.95 (1,316) · 2017: 5.46 (1,917) · 2018: 6.17 (1,508) · 2019: 14.35 (2,057) · 2020: 10.44 (1,894) · 2021: 11.57 (2,940) · 2022: 17.80 (6,332) · 2023: 10.74 (1,195) · 2024: 17.04 (1,719) · 2025: 24.98 (8,292) · 2026: 7.49 parcial (2,858, ene–ago). El total crece ~8× entre 2012 y 2025, y el número de entidades con serie pasa de 32 (2012) a 338 (2025): **el registro se ensancha**. Ese ensanchamiento es la primera lectura del §8.

**El ritmo mensual (por `awards.date`, año de adjudicación, dedup por id, solo PYG):** el flujo adjudicado no es plano: en 2025 sube de Gs 0.56 billones (ene) a **Gs 4.54 billones (nov)**, y **octubre + noviembre concentran el 35.5% del adjudicado 2025** (Gs 8.36 billones de 23.50) — el cierre de año. Diciembre cae a 0.82. En 2026 (parcial, bulk generado 2026-08-20) el mes mayor es marzo (0.79) y agosto apenas registra Gs 0.01 billones: el año está cortado, no parado. **Caveat de conteo (no de valor):** en agosto 2026 hay 19,881 awards con fecha de main en ese mes, pero 15,084 de ellos (Gs 0.61 billones) son líneas de **5 convenios marco** (Tienda Virtual / COVID-19, 13–15 ago 2026) — cada línea es un award. El conteo de awards se dispara; el valor no (5.1% del adjudicado 2026 por fecha de main). **Julio 2026 tiene CERO procesos en `main.csv`** (ene 229, feb 543, mar 842, abr 879, may 1,659, jun 696, jul 0, ago 534): es un hueco del bulk, no un mes sin compras — los awards con `awards.date` en julio 2026 existen (609, Gs 0.40 billones). Y hay 5 awards con fecha futura (2 en oct 2026, 3 en dic 2026, valor despreciable): anomalía de fecha, registrada.

## 3. LUZ: qué cuesta estar en regla, y quién la paga

La luz en Estado es licitar, rendir cuentas y dejar trazabilidad. Umbrales de trabajo del análisis (declarados, no ley): competitiva por valor <50% alerta / <25% crisis; oferente único en competitivas >50% alerta / >75% crisis; ejecución PGN <70% alerta / <50% crisis.

| Luz | Umbral alerta | Umbral crisis | Quién NO la paga |
|---|---|---|---|
| Modalidad competitiva por valor (sistema) | <50% | <25% | **Nadie, en ningún año:** 91.5–98.5% todos los años (2012–2025, mismo denominador); **94.2% en 2025** (Gs 23.16 billones competitivos de Gs 24.98 billones; denominador: competitivo + no-competitivo, excluye la categoría "otra" — Gs 0.39 billones en 2025; sobre el total licitado sería 92.7%) [Corrección C-04, 2026-11-10: el denominador no estaba declarado; verificado en `estado-snt-verificacion.json`, `modalidad_valor_PYG_Gs_por_anio`] |
| Oferente único en competitivas (sistema, solo tenders con el dato) | >50% | >75% | **Nadie por sistema, pero con rebote en 2025:** 52.6% (2012) → 20.7% (2021) → 18.2% (2024) → **32.2% (2025, 516/1,604 con dato)**. El denominador es solo el 19% de los tenders 2025 (1,604 de 8,292): el campo numberOfTenderers no siempre se registra |
| Ejecución PGN (sistema) | <70% | <50% | **Nadie por sistema:** 84.8% (2023), 85.4% (2024), **83.5% (2025)**; 2026 parcial 61.9% (corte 2026-11-05, no comparable) |
| Ejecución PGN por entidad (2025) | <70% | <50% | **11 entidades bajo 70%:** PETROPAR 56.6% (Gs 7.29 billones), MOPC 66.2% (7.34), MUVH 68.7%, MAG 66.1%, MIC 69.5%, ANNP 65.7%, DINAC 61.9%, TSJE 67.5%, SENAVE 64.3%, MITIC 34.4%, DINAVISA 41.9% — **las dos últimas, bajo 50% (crisis): MITIC y DINAVISA** |
| Fecha de firma del contrato registrada (`contracts.dateSigned` vacío) | >10% vacío | >50% vacío | **Ruptura de régimen en 2025:** 0.01% vacío en 2022 (3/22,648) y 0.03% en 2023 (5/16,112) → **73.26% vacío en 2025 (12,405/16,933) y 66.42% en 2026 (18,366/27,651)**. El contrato existe en el registro, pero la fecha en que se firmó no: la trazabilidad del contrato se rompe justo cuando el registro se ensancha. 2024 no se puede medir (sin `contracts.csv` en el slim) |

**Lectura:** el sistema paga la luz de licitar (94.2% competitiva por valor en 2025, denominador competitivo + no-competitivo, sin la categoría "otra" — ver §3, corrección C-04) y de rendir cuentas (83.5% de ejecución). **La luz que se deja de pagar es la competencia real dentro de la licitación:** un tercio de las licitaciones competitivas con dato tuvieron un solo oferente en 2025 (32.2%), tras cuatro años bajando (18.2% en 2024). **Y la luz que se deja de pagar es la trazabilidad del contrato:** en 2022–2023 casi todos los contratos tenían fecha de firma; en 2025–2026, dos de cada tres no la tienen. No es un campo que se llenaba mal antes: es un campo que se dejó de llenar. Y la ejecución baja se concentra en dos entidades grandes (PETROPAR 56.6%, MOPC 66.2%) y en dos chicas en crisis (MITIC 34.4%, DINAVISA 41.9%). Por entidad: MDN tiene 45.4% competitiva por valor en ventana (pero 93.0% en 2025 — el dato viejo arrastra); AFD 69.6% en ventana y 54.7% en 2025 (la más baja de las grandes); IPS 52.5% de oferente único en 2025 (52/99 con dato, la más alta de las grandes); PETROPAR 41.9% en 2025.

## 4. HUB: quiénes concentran el flujo

Los hubs de Estado son las entidades que concentran el valor licitado. Niveles por cuota del licitado total 2025 (misma aritmética de niveles del repo, con los cortes declarados aquí):

| Nivel | Corte (cuota licitado 2025) | Entidades | Cuota conjunta |
|---|---|---|---|
| **Nivel 0 — Macro-Hub** | ≥10% | 3: **MSPBS 27.71%** (Gs 6.92 billones), **MOPC 16.52%** (4.13), **IPS 15.08%** (3.77) | **59.31%** |
| **Nivel 1 — Atractores** | 3–10% | 2: ANDE 5.36%, PETROPAR 3.54% | 8.90% |
| **Nivel 2 — Bypass** | 1–3% | 12: MEC 1.60%, MDN 1.59%, CSJ 1.53%, BNF 1.51%, BCP 1.47%, ESSAP 1.28%, INC 1.27%, MITIC 1.24%, Ministerio del Interior 1.09%, DNIT 1.08%, DINAC 1.04%, UNA 1.00% | 16.70% |
| **Nivel 3 — Nodos** | <1% | 225 entidades ajustadas | 15.09% |

**Los 3 primeros concentran el 59.31% del valor licitado 2025; los 5 primeros, el 68.21%; los 10 primeros, el 75.91%.** La concentración por año (top 3): 93.5% (2012, registro con 32 entidades) → 69–85% (2013–2024) → **59.3% (2025, 338 entidades)**. La caída de 2025 no es desconcentración: es el registro que se ensancha (de 111–186 entidades en 2023–2024 a 338 en 2025). En todos los años, tres entidades toman entre el 59% y el 94% del flujo licitado.

**El nivel no es la salud (otra vez):** MOPC es Nivel 0 y pierde cuota (b = −1.043); MSPBS es Nivel 0 y la gana (b = 1.166). El nivel dice dónde está el flujo hoy; la deriva (§6) dice hacia dónde va. Igual que en Finanzas-mundo (China N0 con 1 señal, sin deriva) y en el forecast de Ueno (BNF y Continental por encima de 0.10 sin estar en colapso): se vigila la deriva, no el nivel.

**Los ausentes (el hub que no licita).** 10 entidades PGN 2025 no tienen match en DNCP (11 en total 2023–2026), con vigente conjunto **Gs 25.49 billones** (17.9% del PGN 2025): el **MEF (12-6, Gs 22.93 billones, 16.1% del PGN)** — el Tesoro: mueve el dinero, no compra por DNCP (ejecución 91.6%); la **Caja de Jubilaciones y Pensiones de Empleados de Bancos y Afines (24-4, Gs 1.75 billones)**; el **Ministerio del Trabajo (12-16, Gs 0.52 billones)**; INDERT (Gs 0.13 billones), DIBEN (Gs 0.10 billones) y otras menores. **Itaipú y Yacyretá: cero hits como buyer en DNCP y ausentes del PGN** (binacionales, fuera de ambos datasets): invisibles en los dos (gap 1, §9). [Corrección C-07, 2026-11-10: la lista del JSON traía una fila fantasma ("23-15", sin nombre, Gs 0); es la Dirección Nacional de Aduanas, con PGN solo en 2023 (Gs 0.39 billones vigente) y sin fila PGN 2025 — por eso no está entre las 10 de 2025 pero sí en el total de 11 de 2023–2026. Fila eliminada del JSON; el total Gs 25.49 billones no cambia.]

## 5. SOMBRA: fichas por nodo

La sombra en Estado es la entidad que mueve flujo sin pagar la luz: no licita como tal, licita con un solo oferente, ejecuta poco de su presupuesto, o no aparece en el registro teniendo presupuesto grande. **2 entidades tienen 3 señales** (de 242 ajustadas); 58 tienen 2; 108 tienen 1; 74 tienen 0. **Nadie tiene 4–5 señales.** Las fichas se hacen por observables (qué dice la serie), no por lo que la entidad dice de sí misma.

**Las 5 señales de sombra** (enumeración explícita; corrección C-08, 2026-11-10 — antes el conjunto no estaba declarado en el texto, solo se reconstruía desde las fichas y el JSON): **(1)** no-competitiva > 50% del valor en ventana; **(2)** oferente único > 50% en ventana; **(3)** b ≥ 1; **(4)** ejecución PGN < 70%; **(5)** cruce de banda (bandas Roche de Estado, §7: alerta R > 0,10, crisis R > 0,25; en `estado-snt-valores.csv` figura como "cruce crisis", porque las 3 entidades que cruzan — MSPBS 2015, MOPC 2012, IPS 2017 — cruzaron ambas). Verificación: entre las 242 ajustadas (n ≥ 8), los conteos del md cuadran exactos con el CSV (2 con 3 señales, 58 con 2, 108 con 1, 74 con 0); las 5 etiquetas son las únicas que aparecen en `senales_sombra_detalle` y en `top_senales_sombra` (`estado-snt-verificacion.json`).

### MSPBS — 2 señales, el acumulador

- **Origen:** Ministerio de Salud; sus compras son medicamentos e insumos (las licitaciones de medicamentos son las más grandes del sistema).
- **Posición:** Nivel 0 (27.71% del licitado 2025). Centro del flujo de salud pública.
- **Naturaleza:** acumula cuota. **Patrón: acumula.**
- **Números:** R 0.0954 (2012) → **0.3833 (2025)**; licitado en ventana **Gs 32.41 billones** (el 2º total); cuota 2025 27.71%; **b = 1.166 (R²=0.402, n=14)** — banda descriptiva b ≥ 1; b sin 2023–2024: 1.057; b adjudicado: 1.016 (R²=0.347): **los tres ≥1, la deriva es robusta**. Cruce de alerta y de crisis **2015** (R 0.3877). Competitiva 98.5% en ventana / 99.5% en 2025; oferente único 22.5% / 28.1% (146 con dato en 2025). PGN 2025: vigente Gs 10.02 billones, ejecución 81.5%. R 2026 parcial 0.1987.
- **Lectura:** el MSPBS es el único macro-hub cuya cuota crece de forma sostenida y verificada por las tres series. Pasó de ~9% (2012) a ~28% (2025) del flujo licitado. La serie es grumosa (R 0.0031 en 2013, 0.0425 en 2019): las compras de medicamentos se concentran en pocos llamados grandes. La luz la paga por modalidad (99.5% competitiva), no del todo por competencia real (28.1% con un solo oferente en 2025).

### MOPC — 2 señales, el hub que pierde cuota

- **Origen:** Ministerio de Obras Públicas; sus tenders son mega-proyectos viales (Ruta Nº 9, Franja Costera).
- **Posición:** Nivel 0 (16.52% del licitado 2025). Centro del flujo de infraestructura.
- **Naturaleza:** pierde cuota, ejecuta poco. **Patrón: distribuye (a la baja).**
- **Números:** R **3.3177 (2012) → 0.1979 (2025)** — en 2012 era 3.3× el resto combinado; hoy es 1/5 del resto; licitado en ventana **Gs 43.38 billones** (el mayor total); cuota 2025 16.52%; **b = −1.043 (R²=0.632, n=14)**; b sin 2023–2024: −0.902; b adjudicado: −1.024 (R²=0.594): **los tres ≈ −1, la caída es robusta**. Cruce de alerta y de crisis 2012 (ya estaba). Competitiva 98.7% / 100% en 2025; oferente único 20.6% / **9.1% (44 con dato) — la más baja de las grandes**. PGN 2025: vigente Gs 7.34 billones, **ejecución 66.2% (alerta)**. R 2026 parcial 0.2426.
- **Lectura:** el MOPC pierde cuota porque el registro se ensancha y porque sus mega-proyectos son grumosos por construcción (2019: Gs 9.70 billones, con la Ruta Nº 9 a Gs 1.16 billones; 2013: R 1.669; 2015: R 0.5815). El b = −1 es una tendencia a través del grumo, no una deriva suave. La señal que importa es la otra: ejecuta solo el 66.2% de su presupuesto — el hub que licita mucho y ejecuta poco. Es la entidad con mejor competencia real (9.1% de oferente único).

### IPS — 1 señal, el hub de Ueno dentro de Estado

- **Origen:** Instituto de Previsión Social; sus compras son medicamentos y servicios para sus hospitales (los mayores tenders 2018: LPN SBE 107-18, servicios tercerizados de esterilización, Gs 600.0 mil M; LPN SBE 125-17, diagnóstico por imágenes, Gs 473.2 mil M; LPN SBE 73-18, medicamentos, Gs 372.9 mil M).
- **Posición:** Nivel 0 (15.08% del licitado 2025). Centro del flujo de seguridad social — y el hub del caso Ueno: sus fondos estaban en Ueno (Roche-C se mide sobre fondos IPS).
- **Naturaleza:** acumula con ruido. **Patrón: acumula (débil).**
- **Números:** R 0.0863 (2012) → 0.1776 (2025); licitado en ventana **Gs 22.30 billones**; cuota 2025 15.08%; **b = 0.763 (R²=0.143, n=12) — ajuste DÉBIL**; b sin 2023–2024: 0.679 (R²=0.104); b adjudicado: 0.647 (R²=0.058): los tres positivos, los tres con R² bajo. Cruce de alerta y de crisis **2017**. Competitiva 97.5% / 99.9% en 2025; oferente único 31.3% / **52.5% (99 con dato) en 2025 — la más alta de las grandes**. PGN 2025: vigente Gs 11.54 billones, **ejecución 95.3% (la mejor de las grandes)**.
- **Lectura:** el IPS crece en cuota pero sin deriva limpia: su serie es la más grumosa de las tres grandes (R 0 en 2013–2014 — hueco de registro, no cero gasto — y **R 0.874 en 2018, ~47% del total ese año**, por la concentración de compras de medicamentos). El b = 0.763 describe, no prueba: con R²=0.143, la deriva es sugestiva, no decisiva. La señal que importa es la otra: en 2025, más de la mitad de sus licitaciones competitivas con dato tuvieron un solo oferente (52.5%). Y el dato que este documento no ve: el IPS tiene Gs 2.03 billones por reasignar tras la resolución Ueno (forecast, 17 nov 2026) — ese flujo no está en DNCP todavía.
- **Advertencia de lectura:** no confundir esta R (fondos licitados del IPS / resto del Estado) con la R del forecast de Ueno (fondos del IPS en Ueno / resto del sistema bancario, R sep 2026 = 0.2395) ni con la R(t) de Ueno (fondos públicos en Ueno / resto). Tres R, tres sistemas, misma aritmética.

### ANDE — 1 señal, el atractor que sube

- **Origen:** Administración Nacional de Electricidad; compras de equipos y obras eléctricas.
- **Posición:** Nivel 1 (5.36% del licitado 2025).
- **Naturaleza:** acumula. **Patrón: acumula.**
- **Números:** R 0.0049 (2016) → **0.0566 (2025)**; licitado en ventana Gs 3.30 billones; cuota 2025 5.36%; **b = 1.621 (R²=0.554, n=10)**; b sin 2023–2024: 1.56; b adjudicado: 0.813 (R²=0.315). Sin cruces de banda. Competitiva 98.2% / 98.0%; oferente único 11.1% / 0.0% (3 con dato). PGN 2025: vigente **Gs 15.93 billones (el mayor del PGN sin contar el Tesoro — el MEF tiene Gs 22.93 billones)**, ejecución 78.0%. R 2026 parcial 0.1449 (alza fuerte en año parcial — ver con cautela).
- **Lectura:** la ANDE tiene el presupuesto vigente más grande del Estado (Gs 15.93 billones, por encima del MEF sin contar el Tesoro) y su cuota DNCP sube rápido (b ≥ 1 en licitado, 0.813 en adjudicado). Su DNCP es solo Gs 3.30 billones en ventana contra un PGN de Gs 15.93 billones en un solo año: la mayor parte de su flujo no pasa por licitación DNCP registrada aquí (compras de energía, contratos). Esa es la brecha a medir, no la deriva.

### PETROPAR — 2 señales, el que licita poco y ejecuta menos

- **Origen:** Petróleos Paraguayos; compra de combustibles y servicios.
- **Posición:** Nivel 1 (3.54% del licitado 2025).
- **Naturaleza:** extrae cuota con ejecución baja. **Patrón: acumula + no ejecuta.**
- **Números:** R 0.003 (2016) → 0.0367 (2025); licitado en ventana Gs 1.63 billones; cuota 2025 3.54%; **b = 2.762 (R²=0.337, n=9)**; b sin 2023–2024: 3.222; b adjudicado: **6.239 (R²=0.621)** — la dispersión entre las tres estimaciones (2.76 / 3.22 / 6.24) es el hallazgo: la serie adjudicada crece mucho más rápido que la licitada. Sin cruces de banda. Competitiva 88.2% en ventana (la más baja de las grandes) / 97.3% en 2025; oferente único 26.3% / 41.9% (62 con dato). PGN 2025: vigente Gs 7.29 billones, **ejecución 56.6% (alerta)**.
- **Lectura:** PETROPAR es la única entidad grande con dos problemas a la vez: su cuota DNCP crece rápido (b ≥ 1 en las tres series) y ejecuta poco más de la mitad de su presupuesto (56.6%). La dispersión b licitado vs adjudicado (2.76 vs 6.24) dice que lo adjudicado crece más rápido que lo licitado: hay que revisar si los awards 2023–2024 (no atribuibles) sesgan la serie adjudicada, o si PETROPAR adjudica más de lo que licita en el año (awards de tenders viejos).

### BNF — 1 señal, el nodo que entra al registro

- **Origen:** Banco Nacional de Fomento; banco público de desarrollo.
- **Posición:** Nivel 2 (1.51% del licitado 2025).
- **Naturaleza:** entra. **Patrón: acumula desde ~0.**
- **Números:** R 0.0 (2017) → 0.0153 (2025); licitado en ventana Gs 0.97 billones; cuota 2025 1.51%; **b = 6.94 (R²=0.876, n=9)**; b sin 2023–2024: 7.435; b adjudicado: 6.607 (R²=0.866): **los tres ≈ 7, muy consistentes**. Sin cruces de banda. Competitiva 91.5% / 96.2%; oferente único 26.8% / 24.0% (25). PGN 2025: vigente Gs 14.13 billones (el 3º más grande), ejecución 88.1%. R 2026 parcial 0.0398.
- **Lectura:** el b = 6.94 es la firma de una serie que parte de ~0 y crece: el BNF casi no licitaba por DNCP antes de 2018 y ahora sí. No es deriva de hub (cuota 1.51%) ni superlinealidad (b ≥ 1 es banda descriptiva): es **entrada al registro**. Lo que importa es el nivel: el BNF maneja Gs 14.13 billones de PGN y solo Gs 0.97 billones pasaron por DNCP en toda la ventana. Su flujo real no está en este registro. Y el dato del forecast: en el sistema bancario su R era 0.3712 (sep 2026) — otra R, otro sistema.
- **Hallazgo a revisar:** el b ≈ 7 con R² = 0.876 es el ajuste más limpio del dominio. Si la entrada al registro sigue, el BNF cruza a Nivel 1 en pocos años. No es predicción: es lo que la serie dice si la tendencia sigue.

### DNIT — 1 señal, el b alto con asterisco

- **Origen:** Dirección Nacional de Ingresos Tributarios (recaudación).
- **Posición:** Nivel 2 (1.08% del licitado 2025).
- **Naturaleza:** entra, con asterisco. **Patrón: acumula desde ~0.**
- **Números:** R 0.0 (2017) → 0.0110 (2025); licitado en ventana Gs 0.54 billones; cuota 2025 1.08%; **b = 7.107 (R²=0.748, n=9)**; b sin 2023–2024: 8.347; b adjudicado: 6.738. Sin cruces de banda. Competitiva 91.4% / 87.0%; oferente único 25.0% / 20.0% (20). PGN 2025: vigente Gs 0.97 billones, ejecución 74.4%. R 2026 parcial 0.0226.
- **Lectura y asterisco (verificado 2026-11-07, sigue PENDIENTE de interpretación):** mismo patrón que el BNF (b ≈ 7 desde ~0), pero con una complicación: la DNIT como entidad nace de una fusión (SET + Aduanas) en 2023, y sin embargo el código DNCP-SICP-CODE-392 ya lleva el nombre "Dirección Nacional de Ingresos Tributarios (DNIT)" en el registro desde 2017 (1 tender en 2017, 2 en 2018, 9 en 2019, 22 en 2020, 26 en 2021, 34 en 2022). O el registro rebautizó retroactivamente el código de un predecesor (SET), o el código es anterior a la fusión legal: con estas tablas no se puede distinguir. **El b = 7.107 queda marcado como HALLAZGO A REVISAR, no como deriva confirmada**, hasta verificar la historia del código 392. El patrón de entrada al registro se mantiene en cualquier caso.

### Municipalidad de Ñacunday — 3 señales, la sombra chica

- **Origen:** municipalidad (Alto Paraná); sus licitaciones son obras y servicios locales.
- **Posición:** Nivel 3 (0.02% del licitado 2025).
- **Naturaleza:** no paga la luz. **Patrón: extrae.**
- **Números:** **3 señales** (no-competitiva >50% del valor en ventana; oferente único >50% en ventana; b ≥ 1); **b = 2.503**; cuota 2025 0.02%.
- **Lectura:** una de solo dos entidades con 3 señales. El patrón es el de la sombra clásica: poco valor licitado, y ese poco sin competencia real. El nivel es chico (0.02%): la sombra vive abajo, como en Finanzas-mundo (los 19 con ≥3 señales eran todos Nivel 3).

### Municipalidad de Dr. Raúl Peña — 3 señales, la sombra chica (2)

- **Origen:** municipalidad (Alto Paraná).
- **Posición:** Nivel 3 (0.02% del licitado 2025).
- **Naturaleza:** no paga la luz. **Patrón: extrae.**
- **Números:** **3 señales** (mismo patrón que Ñacunday); **b = 1.946**; cuota 2025 0.02%.
- **Lectura:** la segunda de las dos con 3 señales. Dos municipalidades del mismo departamento con el mismo patrón (no-competitiva + oferente único + b ≥ 1) es un dato a mirar en conjunto, no dos casualidades: el patrón municipal de sombra se concentra donde el flujo es chico y la competencia no llega.

### MEF — el hub ausente (0 señales medibles, PENDIENTE)

- **Origen:** Ministerio de Economía y Finanzas; el Tesoro.
- **Posición:** fuera del registro DNCP. PGN 2025 vigente **Gs 22.93 billones** (16.1% del PGN total), ejecución 91.6%.
- **Naturaleza:** mueve el dinero, no lo licita. **Patrón: distribuye (el centro que alimenta).**
- **Lectura:** el MEF es el hub que no aparece en el flujo licitado porque su función es transferir, no comprar. Es el nodo central de la red micelial: alimenta a los demás nodos (transferencias a entidades, a municipios, servicio de la deuda). No tiene señales porque no hay serie que medir: **la ausencia del MEF en DNCP no es sombra, es función**. Pero es también el hueco más grande del análisis: el 16.1% del PGN no se ve en el flujo licitado, y los fideicomisos/fondos que el MEF administra no se ven en ningún lado (gap 2, §9).

### Itaipú / Yacyretá — los invisibles (PENDIENTE)

- **Origen:** entidades binacionales (tratados).
- **Posición:** fuera de DNCP y fuera del PGN.
- **Lectura:** cero hits como buyer en DNCP, ausentes del PGN. Son hubs por definición de Elán (el nodo grande que llega y reordena el flujo local) que este análisis no puede medir: su escala es conocida como grande, pero **no se afirma ninguna cifra aquí** (sin fuente en estos datos). Quedan como el hueco más grande del dominio (gap 1, §9).

## 5.1 PROVEEDORES: el otro lado del flujo

El flujo tiene dos lados: el que compra (la entidad, §4–§6) y el que vende (el proveedor). El proveedor se mide con la misma aritmética, sobre el valor **adjudicado** por año de `awards.date` (dedup por id entre archivos, solo PYG; si un award tiene varios suppliers, su valor se reparte a partes iguales — son 4 awards en 2025 y 59 en 2026). Ventana 2022–2026, t-origen 2021; 2026 parcial. **Caveat:** 2024 no tiene `awards_suppliers.csv` en el slim — sus totales vienen de las filas de proveedores de los archivos 2025/2026 fechadas en 2024. Detalle en `estado-snt-valores-proveedores.csv` y `estado-snt-verificacion-proveedores.json` (script `aplicar_snt_estado_proveedores.py`).

**Concentración (adjudicado por año de `awards.date`):** el lado proveedor está atomizado, al revés que el lado comprador (top 3 de compradores = 59.31%). Ningún proveedor pasa del 6% en ningún año:

| Año | Total adjudicado | n proveedores | Top 1 | Top 5 | Top 10 |
|---|---|---|---|---|---|
| 2022 | Gs 25.45 billones | 2,711 | 4.99% (Trafigura) | 15.73% | 24.35% |
| 2023 | Gs 19.37 billones | 2,432 | 3.91% (CASA BOLLER) | 11.89% | 20.55% |
| 2024 | Gs 27.83 billones | 1,261 | 5.16% (Trafigura) | 15.23% | 22.22% |
| 2025 | Gs 23.50 billones | 2,447 | 4.36% (CASA BOLLER) | 13.84% | 21.71% |
| 2026 (parcial) | Gs 3.17 billones | 1,108 | 5.81% (La Policlínica) | 21.13% | 32.16% |

**Top proveedores 2025 (por `awards.date`):** CASA BOLLER S.A. Gs 1.02 billones (4.36%); LABORATORIO DE PRODUCTOS ÉTICOS COMERCIAL E INDUSTRIAL S.A. 0.60 (2.54%); INDEX S.A.C.I. 0.57 (2.44%); CONSORCIO RCC 0.56 (2.38%); G T SCIENTIFIC S.A. 0.50 (2.12%). El top 1 se alterna entre Trafigura (2022, 2024) y CASA BOLLER (2023, 2025): combustible contra medicamentos.

**R-análogo por proveedor (15 mayores por total 2022–2026):** 11 con ajuste (n=5), 4 sin ajuste (n<3: Trafigura n=2, TOCSA n=1, MEPROTEC n=2, ECOMIPA n=2 — pocos awards, enormes). Clasificación: **b<0: 7** (CASA BOLLER −1.187, INDEX −0.113, V. SCAVONE −0.144, SCAVONE HNOS −0.054, G T SCIENTIFIC −0.044, EUROQUIMICA −0.222, ASISMED −0.378); **0≤b<1: 4** (QUIMFA 0.101, Lab. Éticos 0.922, PROSALUD 0.031, La Policlínica 0.410); **b≥1: 0**. **Ningún proveedor cruza la banda de alerta [del sistema de bandas de proveedores: alerta cuota > 10% (R > 0,111), crisis cuota > 25% (R > 0,333) — `estado-snt-verificacion-proveedores.json`, `meta.bandas`]** (cuota máxima: La Policlínica 5.81% en 2026 parcial; Trafigura 5.16% en 2024) y ninguno cruza crisis. [Corrección C-06, 2026-11-10: la afirmación no decía a qué sistema de bandas se refería. Existe un segundo sistema, el de entidades (§7: alerta R > 0,10, cuota > 9,09%; crisis R > 0,25, cuota > 20%); con esos umbrales tampoco cruzaría ningún proveedor (máximo 5,81% < 9,09%), pero los dos sistemas no están unificados.] **El ajuste más limpio del lado proveedor es Lab. Éticos: b = 0.922, R² = 0.849 (n=5).** Casi todos los demás tienen R² bajo (0.002–0.22): la serie del proveedor es grumosa por construcción — pocos awards, enormes (Trafigura: 5 awards en toda la ventana; MEPROTEC: 4; TOCSA: 16). El b del proveedor describe, no decide. [Corrección C-18, 2026-11-10: los b y R² por proveedor (15) ahora también están en `estado-snt-verificacion-proveedores.json` (`proveedores_R_analogo`); fuente: `estado-snt-valores-proveedores.csv`.]

**Circularidad (pares comprador→proveedor, 2022 vía records + 2025/2026 vía main; sin dedup entre archivos):** el patrón medible de "el mismo proveedor ganando siempre del mismo comprador" es la dependencia: el proveedor grande vive de un solo comprador, mientras el comprador grande se reparte entre cientos de proveedores — salvo PETROPAR.

| Par | Valor (Gs billones) |
|---|---|
| PETROPAR → Trafigura Pte Ltd | 2.91 (incluye Gs 0.20 billones fechados en 2021, del archivo 2022) |
| IPS → CASA BOLLER S.A. | 1.65 |
| MSPBS → QUIMFA S.A. | 1.59 |
| MOPC → TOCSA S.A. | 1.49 |
| MSPBS → Lab. Éticos | 1.48 |
| MSPBS → INDEX S.A.C.I. | 1.25 |
| MOPC → ECOMIPA S.A. | 1.24 |
| MSPBS → PROSALUD FARMA S.A. | 1.13 |

**Dependencia del proveedor (su valor desde su top comprador):** Trafigura **100% desde PETROPAR** (1 comprador); TOCSA **100% desde MOPC** (1); Lab. Éticos 70.8% desde MSPBS (5 compradores); PROSALUD 62.7% desde MSPBS (6); CASA BOLLER 59.7% desde IPS (4); QUIMFA 59.5% desde MSPBS (9); SCAVONE HNOS 56.4% desde MSPBS (8); INDEX 56.1% desde MSPBS (7); V. SCAVONE 55.2% desde MSPBS (20); La Policlínica 51.0% desde IPS (6). **Dependencia del comprador (su valor hacia su top proveedor):** MOPC 3.8% hacia TOCSA (637 proveedores); IPS 8.6% hacia CASA BOLLER (349); MSPBS 5.6% hacia QUIMFA (780); ANDE 12.3% hacia CONSORCIO RCC (487); **PETROPAR 48.7% hacia Trafigura** (220 proveedores). **Lectura:** el proveedor grande es un satélite de un solo hub — si el hub cambia de proveedor, el proveedor se queda sin flujo. El comprador grande, en cambio, no depende de ningún proveedor — salvo PETROPAR, que entrega casi la mitad de su valor adjudicado a una sola empresa. Esa es la circularidad que el dato muestra: no es que Trafigura gane siempre de PETROPAR por casualidad; es que Trafigura no tiene otro cliente en el registro y PETROPAR no tiene otro proveedor de ese tamaño.

### Fichas de proveedores

**Trafigura Pte Ltd — el monoproveedor de combustible.** Origen: trader internacional de commodities. Posición: top 1 en 2022 (4.99%) y 2024 (5.16%). Naturaleza: satélite exclusivo. Patrón: **extrae de un solo hub** — 100% de su valor en el registro viene de PETROPAR (Gs 2.91 billones, 5 awards en la ventana; cada award es una compra enorme de combustible). Sin ajuste b (n=2: solo años 2022 y 2024 con valor fechado). La dependencia es mutua pero asimétrica: PETROPAR le entrega el 48.7% de su valor adjudicado; Trafigura no tiene otro comprador. Si PETROPAR cambia de proveedor, Trafigura desaparece del registro.

**CASA BOLLER S.A. — el proveedor de los dos hubs de salud.** Origen: distribuidora (medicamentos/insumos). Posición: top 1 en 2023 (3.91%) y 2025 (4.36%, Gs 1.02 billones). Naturaleza: acumula con ruido. Patrón: **distribuye entre dos hubs** — 59.7% desde IPS y el resto casi todo desde MSPBS (4 compradores en total), 124 adjudicaciones. b = −1.187 (R²=0.107, n=5): su cuota cae en la ventana, con ajuste débil. Es el proveedor más grande del sistema de salud pública y el único de los grandes que tiene dos compradores grandes en vez de uno.

**LABORATORIO DE PRODUCTOS ÉTICOS COMERCIAL E INDUSTRIAL S.A. — la deriva más limpia.** Origen: laboratorio farmacéutico. Posición: 2º en 2025 (2.54%, Gs 0.60 billones). Naturaleza: acumula. Patrón: **acumula** — b = 0.922, R² = 0.849 (n=5), el ajuste más limpio del lado proveedor; cuota máxima 4.46% (2026 parcial). 70.8% de su valor desde MSPBS (5 compradores). 126 adjudicaciones.

**TOCSA S.A. — el satélite del MOPC.** Origen: constructora. Posición: 4º en el archivo 2025 por valor (Gs 1.21 billones por año de archivo). Naturaleza: satélite exclusivo. Patrón: **extrae de un solo hub** — 100% desde MOPC (Gs 1.49 billones en el par, 16 adjudicaciones). Sin ajuste b (n=1 año con valor fechado). Como Trafigura: un solo cliente, un solo flujo.

**CONSORCIO MEDICINA PROFESIONAL TECNOLOGICA – MEPROTEC — el grumo.** Origen: consorcio de servicios médicos. Posición: 2º en 2024 (3.09%, Gs 0.86 billones). Naturaleza: aparece y se va. Patrón: **hiberna** — 4 adjudicaciones en toda la ventana, todas enormes. Sin ajuste b (n=2). El consorcio como forma (varios proveedores bajo un nombre) es el patrón que más se repite entre los grandes de salud (CONSORCIO RCC, CONSORCIO GHA, CONSORCIO TCR, CONSORCIO CHACO SUR): el proveedor grande de salud no siempre es una empresa, es un consorcio.

## 6. R(t) ANÁLOGO POR ENTIDAD

**Definición (misma aritmética que Ueno, datos distintos):** R_entidad(t) = licitado_entidad(t) / (licitado_total(t) − entidad(t)) — la parte de la entidad sobre el resto del sistema licitado. Es la misma forma parte/resto que la R(t) de Ueno (fondos públicos en el hub / fondos públicos en el resto del sistema), con el valor licitado como flujo. **Ventana:** 2012–2025. **t-origen:** 2011 (t = año − 2011; t=1 en 2012). **Ajuste:** log-log R(t) = a·t^b, valores > 0, n ≥ 5 para el ajuste, n ≥ 8 para reportar (mismas convenciones del análisis de decaimiento / Finanzas-mundo). **Sensibilidad:** el ajuste se repite sin 2023–2024 (años delgados) y sobre la serie adjudicada (contraste).

**Resultado (242 entidades con serie suficiente):**

| Clasificación por b (R-análogo licitado) | Entidades | Lectura |
|---|---|---|
| b < 0 — convergencia / leapfrog | 205 | La cuota relativa cae: la entidad pierde participación en el flujo licitado |
| 0 ≤ b < 1 — deriva | 16 | La cuota relativa crece, sublineal |
| b ≥ 1 — banda descriptiva, sin clasificar | 21 | Deriva rápida sobre bases distintas — NUNCA prueba de superlinealidad |

**b mediana: −1.052; b media: −0.686; R² mediana: 0.416.** [Corrección C-18, 2026-11-10: estos tres valores solo estaban en el md; ahora también están en `estado-snt-verificacion.json` (`R_analogo_b_mediana`, `R_analogo_b_media`, `R_analogo_R2_mediana`), verificados por recomputación sobre `estado-snt-valores.csv` con las 242 ajustadas (n ≥ 8); el b y el R² por entidad están en ese CSV.] El 85% de las entidades tiene b < 0. **Ese número NO dice que 205 entidades perdieron dinero real.** Dice que sus cuotas del flujo *registrado* cayeron mientras el registro se ensanchaba (de 32 entidades en 2012 a 338 en 2025, con el total licitado creciendo 8×). Cuando el denominador crece por ensanchamiento del registro, casi todas las cuotas caen por construcción. La señal real está en los 21 con b ≥ 1 (crecieron su cuota más rápido que el ensanchamiento) y en el nivel (la cuota 2025). Por tipo: **gobernaciones 17/17 con b < 0; municipalidades 178/191 con b < 0; entes descentralizados 10/15 con b ≥ 1; ministerios 8/16 con b ≥ 1**. Los acumuladores son entes y ministerios; los que pierden cuota son municipios y gobernaciones.

**Acuerdo entre las dos series (verificación del método):** 235 entidades tienen b licitado y b adjudicado; **correlación de Pearson 0.921, diferencia media absoluta |Δb| = 0.318**. Las dos series —que miden el flujo en dos momentos distintos (publicación vs adjudicación)— dicen lo mismo sobre la deriva. Es el equivalente en Estado de la verificación 42/42 de Finanzas-mundo.

**Casos notables (R-análogo completo en `estado-snt-valores.csv`):**

| Entidad | R primero → último | b | R² | n | b sin 2023–2024 | b adjudicado | Cruce alerta | Cruce crisis | Señales |
|---|---|---|---|---|---|---|---|---|---|
| MSPBS | 0.0954 (2012) → 0.3833 (2025) | 1.166 | 0.402 | 14 | 1.057 | 1.016 | 2015 | 2015 | 2 |
| MOPC | 3.3177 (2012) → 0.1979 (2025) | −1.043 | 0.632 | 14 | −0.902 | −1.024 | 2012 | 2012 | 2 |
| IPS | 0.0863 (2012) → 0.1776 (2025) | 0.763 | 0.143 | 12 | 0.679 | 0.647 | 2017 | 2017 | 1 |
| ANDE | 0.0049 (2016) → 0.0566 (2025) | 1.621 | 0.554 | 10 | 1.560 | 0.813 | — | — | 1 |
| PETROPAR | 0.003 (2016) → 0.0367 (2025) | 2.762 | 0.337 | 9 | 3.222 | 6.239 | — | — | 2 |
| BNF | 0.0 (2017) → 0.0153 (2025) | 6.940 | 0.876 | 9 | 7.435 | 6.607 | — | — | 1 |
| DNIT | 0.0 (2017) → 0.0110 (2025) | 7.107 | 0.748 | 9 | 8.347 | 6.738 | — | — | 1 |
| ESSAP | 0.0 (2018) → 0.0128 (2025) | 5.286 | 0.457 | 9 | 5.528 | 2.56 | — | — | 1 |
| AFD | 0.0 (2018) → 0.0009 (2025) | 5.180 | 0.745 | 8 | 5.843 | 5.832 | — | — | 1 |
| UNA | 0.0 (2016) → 0.0101 (2025) | 4.647 | 0.692 | 10 | 5.156 | 4.094 | — | — | 1 |
| INC | 0.0009 (2018) → 0.0128 (2025) | 3.527 | 0.866 | 8 | 3.637 | 3.273 | — | — | 1 |
| BCP | 0.0025 (2016) → 0.0149 (2025) | 2.179 | 0.317 | 9 | 2.147 | 1.086 | — | — | 1 |
| MEC | 0.0038 (2014) → 0.0163 (2025) | 0.749 | 0.097 | 12 | 0.643 | 0.584 | — | — | 0 |
| MDN | 0.0037 (2014) → 0.0161 (2025) | 0.261 | 0.016 | 12 | 0.139 | 0.480 | — | — | 1 |
| CSJ | 0.0034 (2012) → 0.0155 (2025) | 0.651 | 0.200 | 12 | 0.504 | 0.415 | — | — | 0 |

**b depende del origen del reloj** — como en Ueno: cada b se reporta con su ventana (2012–2025), su t-origen (2011) y su n. Cambiar el origen cambia el b. Por eso el CSV lleva las tres cosas por entidad, más la sensibilidad sin 2023–2024 y el b adjudicado. [Corrección C-12, 2026-11-10: la fila ESSAP traía "—" en b sin 2023–2024 y en b adjudicado; ambos existen en `estado-snt-valores.csv`: 5.528 (R² = 0.417, n = 7) y 2.56 (R² = 0.189, n = 8).]

**Los b ≥ 1 con base chica (BNF, DNIT, ESSAP, AFD, UNA, INC, BCP) son entrada al registro, no deriva de hub:** todos parten de R ≈ 0 en 2016–2018 y crecen desde ahí. El b alto mide la entrada, no una acumulación sobre un flujo establecido. Se reportan como tales, no como hubs en deriva. Con base establecida, el único b ≥ 1 es **MSPBS (R 0.0954 → 0.3833)**. **ANDE (R 0.0049 → 0.0566)** parte también de base baja, como los de entrada al registro; lo que la distingue es su cuota 2025 de 5.36% (Nivel 1, frente a ≤ 1.51% de los demás de entrada al registro) y que su b adjudicado cae a 0.813 (< 1), el único del grupo b ≥ 1 con adjudicado por debajo de 1. [Corrección C-09, 2026-11-10: la frase anterior incluía a ANDE entre los de "base establecida" y a la vez decía que partía de base baja.]

## 7. BANDAS TIPO ROCHE POR ENTIDAD

**Definición:** bandas sobre la serie propia de cada entidad, en forma R, con los umbrales de concentración del propio dominio (NO se transfiere el 0.10 de Ueno mecánicamente): **alerta R > 0.10** (cuota > 9.09% del total licitado), **crisis R > 0.25** (cuota > 20%). El 0.10 de Ueno es el cruce de R(t) de fondos públicos; el 0.10 de aquí es el umbral de concentración del propio dominio, expresado en la misma aritmética parte/resto. Lo que se traslada es la forma (bandas sobre la serie propia), no el número.

**Resultado:** de las 242 entidades con R-análogo, **3 cruzaron la banda de alerta y las mismas 3 cruzaron la banda de crisis** dentro de su ventana 2012–2025. Son exactamente los tres Nivel 0 — y nadie más cruza, porque cruzar la alerta exige >9.09% del flujo total y solo tres entidades llegan ahí.

| Entidad | Cruce alerta | Cruce crisis | Qué pasó en el cruce |
|---|---|---|---|
| MOPC | 2012 (ya estaba) | 2012 (ya estaba) | R 3.3177 en 2012: era 3.3× el resto combinado (registro con 32 entidades; el total era Gs 3.02 billones) |
| MSPBS | 2015 | 2015 | R 0.0954 (2012) → 0.3877 (2015): el año en que el MSPBS pasa a ser más de 1/5 del resto |
| IPS | 2017 | 2017 | R 0.2669 en 2017 (venía de 0.0029 en 2016): el salto de la serie IPS, un año antes del pico 2018 (R 0.874) |

**La regla de Ueno, aplicada aquí: mirar la DERIVA, no el nivel.** MOPC cruzó crisis en 2012 y hoy pierde cuota (b = −1.043); MSPBS cruzó en 2015 y sigue acumulando (b = 1.166); IPS cruzó en 2017 con un ajuste débil (R²=0.143). El cruce de banda fecha la concentración de la serie propia, no un delito ni una quiebra. Y al revés: una entidad puede estar sana en nivel y pudriéndose en deriva (PETROPAR: b = 2.762 sin cruzar ninguna banda, con ejecución 56.6%).

**Comparación con Ueno:** la R(t) de Ueno cruzó 0.10 en dic 2024 (R = 0.1021), un mes después de la Res. 093-046/2024 y en el mes en que empezó la captura masiva de CDA. En Estado no hay un evento fechado equivalente por entidad: los cruces se fechan, el evento que los explica (mega-tender, concentración de compras de medicamentos) se registra aparte y no se infiere de la serie.

## 8. LECTURA ESTADO: quién acumula a costa de quién

**La red estatal es micelial en el nivel municipal y concentrada en el centro** (regla de Elán: en ciudades/municipios la taxonomía es fractal, como red micelial — un nodo central alimenta a los demás — y ahí NO PUEDE haber competencia entre ellos, porque son una sola entidad como tal). Los números lo muestran: **262 municipalidades tienen serie; 191 ajustadas; las 191 juntas son el 5.35% del valor licitado 2025** (las 262 con serie, 5.72%). El municipio no compite con el municipio por el flujo licitado: los dos juntos no llegan al 6%. El que acumula es el centro: **MSPBS + MOPC + IPS = 59.31%**; los 5 primeros, 68.21%; los 10 primeros, 75.91%.

**Eje 1 — quién acumula a costa de quién.** El acumulador es el **MSPBS**: de ~9% (2012) a 27.71% (2025) del flujo licitado, con b ≥ 1 en las tres series (1.166 / 1.057 / 1.016). El que pierde es el **MOPC**: de 3.3× el resto (2012) a 1/5 del resto (2025), b ≈ −1 en las tres series. El tercero, el **IPS**, acumula con ruido (b = 0.763, R²=0.143). Y los que entran son los entes financieros y de servicios (BNF b = 6.94, DNIT b = 7.107, ESSAP 5.286, AFD 5.180, UNA 4.647, INC 3.527, BCP 2.179) — todos desde R ≈ 0. **A costa de quién:** de las 191 municipalidades ajustadas (178 con b < 0) y las 17 gobernaciones (17/17 con b < 0). Pero con el caveat del §6: ese b < 0 es en su mayor parte ensanchamiento del registro, no pérdida de dinero real — los municipios no están en el PGN de gastos (gap 4, §9) y su flujo real (transferencias, Fonacide, royalties, recursos propios) no pasa por DNCP. Lo que el b < 0 municipal dice es que su huella DNCP se diluye mientras el centro crece; no dice que el municipio tenga menos dinero.

**Eje 2 — la sombra vive abajo, el hub acumula arriba.** Como en Finanzas-mundo (los 19 con ≥3 señales eran todos Nivel 3): las dos entidades con 3 señales son municipalidades Nivel 3 (Ñacunday, Dr. Raúl Peña, 0.02% cada una). Los hubs (N0–N1) tienen como máximo 2 señales, y por motivos distintos: MSPBS y MOPC por b y cruce; IPS por cruce; PETROPAR por b y ejecución. **La sombra municipal es no-competitiva + oferente único; la sombra del hub es ejecución baja + concentración.** Dos sombras distintas, mismo dominio.

**La tensión (PETROPAR):** acumula cuota rápido (b = 2.762 licitado, 6.239 adjudicado) y ejecuta poco más de la mitad de su presupuesto (56.6%). Acumular cuota DNCP no es lo mismo que ejecutar el presupuesto. El MOPC es el espejo: licita mucho (Gs 43.38 billones en ventana, el mayor total) y ejecuta 66.2%. **Licitar no es ejecutar.**

**Los eventos exógenos son los que revelan.** Como Ueno (evento exógeno — resolución 2 nov 2026 — sobre un hub endógenamente frágil), en Estado los eventos visibles son los mega-tenders (Ruta Nº 9 en 2019: Gs 1.16 billones en un solo llamado) y las concentraciones de compras (IPS 2018: R 0.874, ~47% del total, por medicamentos). El resto es deriva lenta y ensanchamiento del registro, no evento.

**La forma es la misma, el nivel es el proxy.** Cada entidad dibuja su propia deriva con los mismos datos; lo que cambia es el nivel y la velocidad. MSPBS a 27.71% y Ñacunday a 0.02% no se comparan en nivel: se comparan en deriva dentro de su propio dominio. Normalizado a su propio R-análogo, el patrón es el mismo: la parte de la entidad crece o cae contra el resto.

## 9. GAPS (registrados como gaps, nada inventado)

1. **Itaipú / Yacyretá.** Binacionales: fuera de DNCP y fuera del PGN. Son hubs por definición que este análisis no puede medir. Siguiente dataset: balances y presupuestos binacionales publicados.
2. **Fideicomisos y fondos que no licitan.** La sombra por definición de Elán (fideicomiso, fondo, empresa pública que no licita como tal) no aparece en DNCP por construcción. El fideicomiso de Ueno (99.44% del patrimonio neto) es el ejemplo: el caso Ueno vive fuera de este registro. Siguiente dataset: balances BCP por entidad + registro de fideicomisos.
3. **MEF como Tesoro.** El MEF mueve el dinero (Gs 22.93 billones vigente 2025) pero no licita; sus transferencias a entidades y municipios no están en el flujo licitado. Siguiente dataset: ejecución de transferencias MEF por destino.
4. **Municipios: nivel 30 sin PGN.** Los municipios no están en el PGN de gastos; su flujo real (transferencias, Fonacide, royalties, recursos propios) no se ve aquí. Su R(t) mide solo su huella DNCP. Siguiente dataset: transferencias MEF a municipios + presupuestos municipales.
5. **Contraloría sin descarga.** No hay serie de hallazgos/auditorías por entidad para cruzar con las señales de sombra. PENDIENTE.
6. **main.csv 2023/2024 ausente.** Los años 2023–2024 son delgados (1,195 y 1,719 procesos vs 8,292 en 2025) y los awards 2023/2024 no se pueden atribuir a buyer. El ajuste se reporta con y sin esos años; la atribución 2023–2024 queda como hueco de cobertura, no como dato.
7. **numberOfTenderers ralo.** Solo el 19% de los tenders 2025 tiene el dato (1,604 de 8,292). El oferente único 2025 (32.2%) se calcula sobre ese subconjunto: si el registro del campo no es aleatorio, el número está sesgado. PENDIENTE verificar el sesgo.
8. **ASI no computable.** Sin datos de eventos conductuales por entidad (el ASI del repo es δH·α/F, umbral 0.167; aquí no hay δH ni α medibles). **u NULL** (tela de incertidumbre, Axioma 0: u no está definida en ningún dominio).
9. **El puente no está medido.** El funcionario que mueve fondos y cobra por saber dónde están es el rol puente a escala Estado, pero estos datos no lo miden. Sin dataset candidato por ahora.
10. **Límite del método de señales:** detecta deriva y luz no pagada, no saltos de nivel ni corrupción. Una entidad puede cruzar crisis sin una sola señal de ejecución (MSPBS: 2 señales, ejecución 81.5%) y una entidad puede tener 3 señales con 0.02% del flujo (Ñacunday). La señal dice dónde mirar, no qué pasó.
11. **2024 sin `contracts.csv` ni `awards_suppliers.csv` en el slim.** La fecha de firma 2024 no se puede medir, y los totales de proveedores 2024 vienen de las filas de los archivos 2025/2026 fechadas en 2024 (atribución por `awards.date`, no por archivo). Si el bulk 2024 original tiene esas tablas, el slim las puede recuperar.
12. **Ventana corta del lado proveedor.** El R-análogo por proveedor cubre 2022–2026 (5 puntos, 2026 parcial con Gs 3.17 billones): los b de proveedor son orientativos, no deriva establecida. Trafigura, TOCSA, MEPROTEC y ECOMIPA no tienen ajuste (n<3) porque sus awards son pocos y enormes.
13. **Conteo de awards en agosto 2026.** Los 5 convenios marco (Tienda Virtual / COVID-19) generan 15,084 award-rows: el conteo de awards de agosto 2026 no es comparable con otros meses; el valor sí (Gs 0.61 billones). **Julio 2026 tiene cero procesos en `main.csv`:** hueco del bulk, no mes sin compras (los awards con `awards.date` en julio 2026 existen).

## 10. Verificación y reproducibilidad

- **Acuerdo licitado vs adjudicado:** 235 entidades con ambos b; **correlación de Pearson 0.921, diferencia media absoluta |Δb| = 0.318**. Las dos series dicen lo mismo sobre la deriva. Detalle en `estado-snt-verificacion.json`.
- **Titulares re-verificados contra los CSV:** licitado ventana Gs 132.77 billones; 2025 Gs 24.98 billones (8,292 procesos); top 3 = 59.31% (MSPBS 27.71%, MOPC 16.52%, IPS 15.08%); 242 entidades ajustadas (205 b<0, 16 deriva, 21 b≥1); 3 cruces de alerta y 3 de crisis; competitiva por valor 94.2% en 2025 (denominador: competitivo + no-competitivo, excluye "otra"; 92.7% sobre el total licitado — corrección C-04); oferente único 32.2% en 2025 (516/1,604 con dato); PGN 2025 vigente Gs 142.33 billones, ejecutado 83.5%; deuda USD 22,569.11 M al 2026-10-21; 10 entidades PGN 2025 sin DNCP (Gs 25.49 billones); municipalidades ajustadas 5.35% del licitado 2025 (262 con serie: 5.72%).
- **Proveedores re-verificados contra los CSV (extensión 2026-11-07):** concentración top 1 3.91–5.81% por año, top 10 20.55–24.35% (2026 parcial: 32.16%); top 1 alterno Trafigura (2022, 2024) / CASA BOLLER (2023, 2025); R-análogo 15 proveedores (11 con ajuste n=5, 4 sin ajuste n<3; 7 b<0, 4 en 0≤b<1, 0 b≥1; mejor ajuste Lab. Éticos b=0.922, R²=0.849); ningún proveedor cruza la banda de alerta; dependencia: Trafigura 100% desde PETROPAR, TOCSA 100% desde MOPC, Lab. Éticos 70.8% desde MSPBS; PETROPAR 48.7% hacia Trafigura (el único comprador grande concentrado en un proveedor); `contracts.dateSigned` vacío 0.01% (2022), 0.03% (2023), 73.26% (2025), 66.42% (2026); oct+nov 2025 = 35.5% del adjudicado 2025 por `awards.date`; 5 convenios marco ago 2026 = 15,084 awards (Gs 0.61 billones); julio 2026 con cero procesos en `main.csv`. [Corrección C-13, 2026-11-10: `awards_unicos` 109.386 (todos los ids, todas las monedas) vs `awards_dedup_pyg_n` 109.101 (solo PYG con año 2010–2026): la diferencia de 285 son 262 awards en USD + 23 PYG con año fuera de 2010–2026; ver las notas C-13 en ambos JSON.]
- **Reproducibilidad:** `aplicar_snt_estado.py` re-corrido 2026-11-07: `estado-snt-verificacion.json` idéntico y `estado-snt-valores.csv` con el mismo md5 (`93f3a5da48b6`). La extensión de proveedores es `aplicar_snt_estado_proveedores.py` + `estado-snt-valores-proveedores.csv` + `estado-snt-verificacion-proveedores.json`.
- **Corrección registrada durante el análisis:** la primera corrida usó `awards.buyer/id` como comprador y dio 0 entidades ajustadas — el campo está vacío en 24,113/24,215 del bulk y no coincide con el buyer del tender en 16,545/16,545 en 2025. La serie primaria se cambió a licitado (buyer en la fila, sin join) y la adjudicada se reconstruyó con join al tender. El cero no se maquilló: se depuró y se documenta aquí.
- **Scripts:** `aplicar_snt_estado.py` (esta aplicación: series, R-análogo, luz, niveles, verificación), scripts de exploración en `/tmp/explorar_estado.py` a `/tmp/explorar_estado5.py` (no persistentes; la lógica está en el script principal).
- **Licencia de los datos:** datos públicos (DNCP OCDS / MEF datos abiertos). Entidades y agregados únicamente, cero personas.

---

*Estado es el segundo dominio nuevo sometido a la SNT después de Ueno (tras Finanzas-mundo), y el primero a nivel de entidad dentro de un Estado. Salud espera el reintento SICIAP (portal en mantenimiento) y las definiciones de Elán (hub/sombra); Energía espera sus definiciones (flujo/hub/sombra/puente); Medios espera la cuenta Media Cloud.*
