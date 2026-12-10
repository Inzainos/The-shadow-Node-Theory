# Ítem 6 — Hub y sombra de Salud (definiciones)

**Orden de cierre de huecos del Capitán, 2026-12-10 · Tarea 6**
**Fecha del reporte:** 2026-12-10 · **Alcance:** trabajo definicional. No se corrió análisis estadístico nuevo ni se generaron cifras nuevas. Solo se recupera y se define con fundamento en documentos existentes.
**Estatus de lo que sigue:** las definiciones son la propuesta D-01 (2026-11-12), derivada con el método de Elán, **para verificación del Capitán**. Llenan los huecos que el informe de Drive deja vacíos; no se convierten en definiciones acordadas hasta que Elán las confirme (preguntas D-01 §6.1 Q1 y Q3).

---

## 0. Las definiciones (resumen)

**HUB de Salud (Paraguay, sistema público): el MSPBS (Ministerio de Salud Pública y Bienestar Social).**
Hub central, distribuidor activo: distribuye presupuesto (PGN), medicamentos (compras centralizadas vía DNCP), personal y protocolos a toda la red pública de establecimientos (1.577 establecimientos DIGIES 2025). Es el rector del Sistema Nacional de Salud y punto único de falla de la red pública.

**SOMBRA de Salud: dos candidatos (sentido v2.0, extracción + R3):**
- **(a) Clínica informal** — atiende pacientes sin registro sanitario y sin protocolo; mueve el flujo (pacientes) evitando el coste de estar visible.
- **(b) Farmacia sin registro / venta de medicamentos sin trazabilidad** — vende medicamentos sin registro sanitario y sin trazabilidad; mueve el flujo (medicamentos) evitando el coste de estar visible.

**No es sombra:** la farmacia registrada (nodo formal de borde, Nivel 2/3; operadora de puentes, no puente ni sombra).

**Medición:** los dos candidatos de sombra son GAP hoy (sin dataset). El hub es medible parcialmente (lo que compra/distribuye), pero no por establecimiento (eso es SICIAP, D-07, bloqueado).

---

## 1. El hueco: dónde estaban vacías

### 1.1 El informe de Salud en Drive

El informe de Salud es `informe-salud.md`, localizado en Drive:

| Dato | Valor |
|---|---|
| Archivo | `informe-salud.md` |
| Drive ID | `1bwo4yvnkWFuu8SvuLrfo1aimsYEShZwn` |
| Bytes | 2.139 |
| SHA-256 | `eeb09fe6cf2006d1a859523f36b538c9b79c3f08eb6024a62a20e2cc66397880` (descargado y verificado en esta sesión, 2026-12-10 ~03:57 CST) |
| Modificado | 2026-11-21 19:55:16 CST (2026-11-22T01:55:16.668Z) |
| Carpeta padre (Drive) | `1tx3d_iNF7S4WGbt_yjh-ngTOk9penKSm` |
| Copia local de evidencia | `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/informe-salud-drive-2026-12-10.md` (mismo SHA-256) |
| Generado por | Agente SNT v1.0.0 (`snt_agent.py`), no a mano. Fuentes: Banco Mundial API v2, CC BY 4.0 |

Su plantilla aplicada dice, literal:

| Elemento | Definición |
|---|---|
| Flujo | Pacientes, recetas, datos. |
| Luz | Protocolo, registro sanitario, trazabilidad del medicamento. |
| Hub | **VACÍO — no definido por Elán todavía. Pregunta abierta: ¿hospital de referencia, aseguradora, ministerio?** |
| Sombra | **VACÍO — no definida todavía.** |
| Puente | Farmacia. |

Y en "Lo que falta (exacto)": hub sin definir; sombra sin definir; sin serie por establecimiento/medicamento (SICIAP bloqueado); sin proxy de luz por nodo; puente sin medición; sin par parte/resto para construir un R-análogo. Lo que sí existe: 72.237 valores en series temporales por país (3.360 series país×indicador).

Nota: el informe se generó solo con datos del Banco Mundial (series por país). No contiene los datos SICIAP/DIGIES/DNCP, que llegaron después por trabajo local.

### 1.2 El inventario de dominios (Drive) que registra el vacío

`INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` — Drive ID `1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB`, 53.419 B, SHA-256 `57e756e2182182a83d5d2152f838110fc71456284a3e656f7bb8cbe9b99ac985` (recalculado en esta sesión; coincide con el tamaño de Drive), modificado 2026-11-21 19:39:38 CST. Copia local: `~/workspace/snt-taxonomia/drive-descargado-2026-12-04/INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md`.

- §1, fila 5 (Salud): "**INCOMPLETA: hub y sombra VACÍOS** (ver §3.5). **NO.** Sin R(t) por nodo, sin ajustes de b, sin hubs. Serie por país y serie de medicamentos por antígeno existen; falta la serie por establecimiento/medicamento dentro de Paraguay (SICIAP bloqueado)".
- §3.6 "Salud — HUB Y SOMBRA VACÍOS (ELÁN NO LOS DEFINIÓ)": "Flujo definido (pacientes, medicamentos, recursos) y puente definido por nombre (farmacia), **sin medición**. Luz sin proxy por nodo. **Hub VACÍO, sombra VACÍA.** Elán no los definió. Serie por país YA cubierta (BM 14 ind. + OMS GHO 7 ind. + OWID 5 CSV) y serie de medicamentos por antígeno (UNICEF WUENIC, 17 antígenos). **Necesita decisión de Elán** (ver §5, D-01)."
- §5, D-01: "Hub y sombra de Salud. Elán no los definió. Opciones sobre la mesa (no elegidas): hospital de referencia / aseguradora / ministerio como hub; clínica informal / farmacia sin registro como sombra. Sin esto, Salud no tiene taxonomía y no hay análisis pesado posible."

### 1.3 Confirmación local: no existe análisis SNT de Salud

`~/workspace/snt-taxonomia/salud-analisis-previos-2026-12-07.md` (SHA-256 `144ddbc2c554874107e406eb6dc562f194795c4c5be8756168f2083e42d698fc`, recalculado en esta sesión): "NO existe ningún análisis SNT previo del dominio Salud. No hay documento `salud-snt.md`, no hay R(t) por nodo, no hay ajustes de b, no hay bandas Roche, no hay hubs medidos." Búsquedas en `~/workspace/snt-taxonomia/` y `~/workspace/snt-repo/`: sin `salud-snt.md`, sin script `aplicar_snt_salud*.py`, sin `salud-snt-valores.csv`, sin `salud-snt-verificacion.json`. Lo que existe es la propuesta D-01 (derivación de taxonomía, no análisis) y verificación de procedencia.

---

## 2. Qué dice el marco (las dos líneas de hub y los tres sentidos de sombra)

### 2.1 Hub: extractor (marco) vs distribuidor (Elán, 9 nov 2026)

**Línea del marco (repo, marco v34, HEAD `5262487`, v2.7.5.1):**
- "Shadow Node Theory estudia trayectorias relativas entre un hub y un nodo. Su objeto empírico es la razón `R(t) = métrica_del_hub / métrica_del_nodo`" (`~/workspace/snt-repo/README.md:7-8`).
- "Nodo Hub: absorbe energía productiva residual y aumenta masa gravitacional" (`README.md:313`).
- Es decir, en el marco el hub es un **extractor/concentrador**: absorbe y acumula. La sombra se define como lo que el hub extrae.

**Línea de Elán (9 nov 2026):**
- "Hub = distribuye/redistribuye energía activamente entre TODOS sus nodos (como un país a sus estados)" (`TEORIA_ATRAS_ADELANTE.md` §(c)2; `NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md` §4; Elán, 2026-11-09 ~12:19). Nombre sacado por Mole; definición dada por Elán (corrección del Capitán, 2026-12-03 ~23:36, registrada en `DEFINICIONES_SNT_DRIVE_VS_REPO_2026-12-03.md`).
- "Ningún nodo puede ser mayor que el hub central ni superarlo; si lo hace, entra en estado de disonancia" (misma fuente).

**Estatus de la tensión (veredicto Claude 2026-12-03, `GLOSARIO_SNT_ESTATUS_2026-12-03.md`, SHA-256 `f0c933cd9f7b27a15badb08d43852126bc9293d4b906ac1d26de93bbdb4e7bac`):** el hub distribuidor **NO entra como reemplazo** del hub del marco, porque "la sombra se define como lo que el hub extrae — si el hub pasa a ser distribuidor, la sombra pierde su base". Entra **solo como subtipo** ("hub distribuidor" frente a "hub extractor"), con la métrica por dominio que hoy falta. La D-01 usa la ley del 9 nov como gobernante para derivar (§1.2 de la propuesta) y lo dice explícitamente. **Esta tensión no está resuelta:** la auditoría del Capitán con Claude decide qué entra. Las definiciones de este ítem usan la ley del 9 nov (distribuidor activo) y se presentan como propuesta para verificación, no como resolución de la tensión.

### 2.2 Sombra: tres sentidos que conviven (hay que decir cuál se usa)

(`DEFINICIONES_SNT_DRIVE_VS_REPO_2026-12-03.md` §2.6; SHA-256 `e032fb7c5652c1c92bad3885a03e154a1d4c7ae4e508d76d893dd475d687dfc2`)

1. **Nodo Sombra v2.0 (extracción):** "any system component whose productive output is systematically extracted by a dominant hub" (manuscritos v22/v23; README:310-316: "producción extraída sistemáticamente, divergencia progresiva"). **Este es el sentido que usa la D-01 y este ítem para los nodos sombra de dominio.**
2. **Sombra Axioma 0.2 (v34, proyección):** "Una sombra es la imagen de 𝒞 bajo un operador de proyección Π_θ con marco de medición θ declarado" (`papers/marco_teorico.md:144-147`). Es el sentido de "sombra" como proyección/observable parcial, no como nodo que extrae. **No se usa para los nodos sombra de Salud.**
3. **Sombra Ueno (parteaguas v2):** entidad, contrato, norma o ausencia de protocolo que obtiene beneficio del hub mientras permanece invisible para la supervisión. Es una instanciación del sentido de extracción en el caso Ueno, no una definición general.

**Fórmula retirada (no usar):** "mueve el mismo flujo sin pagar la luz" (plantilla del 6 nov) fue **RETIRADA** (`TEORIA_ATRAS_ADELANTE.md` §(c)3; `NOMBRES-ACORDADOS` §4). Con luz = energía cinética liberada, "mover el flujo sin pagar la luz" es incoherente. La D-01 la reescribe: la sombra evita el **coste de estar visible** (R3), no "paga la luz" (la luz no se paga: se libera).

### 2.3 Luz y disonancia (límites de estas definiciones)

- **Luz:** dos definiciones conviven con el mismo nombre. La vigente de Elán (energía cinética que libera cada nodo; ASI la crea, nunca al revés; 2026-11-09) **no entra al marco** (veredicto Claude 2026-12-03; queda como nota). La de los docs de dominio es el **coste de estar visible** (C-01): en Salud, protocolo, registro sanitario, trazabilidad del medicamento (Elán, msg `7054b77f`). Operacionalizar "energía cinética liberada" por dominio es **D-03, pendiente de Elán**. Estas definiciones usan el coste (C-01) como criterio de sombra y no operacionalizan la luz.
- **Disonancia:** estado **por nodo** — cuando un nodo supera al hub central, entra en disonancia; empieza a descentralizar los flujos de poder y el sistema puede entrar en decaimiento o en fractura (Elán, 2026-11-09 ~12:19; actualización 2026-11-12 ~19:50: "Disonancia es estado POR NODO — cada nodo; el hub central también termina siendo un nodo"). Observable y umbral **abiertos** (§(d) 5). La disonancia se usa aquí solo como **prueba del hub** (ningún nodo debe superarlo), no se afirma que ningún nodo esté en disonancia.

### 2.4 Precedente: cómo se definió el hub en los dominios ya analizados

- **Finanzas-mundo:** el hub mide **concentración/acumulación** (reservas por país; Nivel 0 China 23,25%; top 6 = 52,18%), no distribución activa. Es una **desviación registrada, no corregida** (INVENTARIO §3.2; `finanzas-analisis-previos-2026-12-07.md` §1.2, nota de desviación). El hub es un país, no un banco (Gap 1). La sombra SÍ es compatible con la canónica del repo.
- **Estado:** el hub son las entidades que **concentran el valor licitado** (Nivel 0: MSPBS 27,71%, MOPC 16,52%, IPS 15,08% en 2025; top 3 = 59,31%) — también concentrador, desviación C-01. (`estado-snt.md:26,75`; SHA-256 `5174e7a2cd1bdf90d7bd7d3f99f53b278ec69449430b43b7ebdf39fe7487c087`, 58.538 B, recalculado en esta sesión.)
- **Consecuencia para Salud:** ningún dominio analizado usa el hub-distribuidor como medición. La D-01 es la primera derivación que aplica la ley del 9 nov como gobernante. Eso no la invalida, pero sí la marca como propuesta que necesita la confirmación del Capitán (y la auditoría con Claude).

---

## 3. HUB de Salud: el MSPBS

### 3.1 Definición

> **Hub central de Salud (Paraguay, sistema público) = el MSPBS (Ministerio de Salud Pública y Bienestar Social).** Distribuye activamente presupuesto, medicamentos, personal y protocolos entre TODOS los establecimientos de la red pública. Es el rector del Sistema Nacional de Salud y el punto único de falla de la red pública.

### 3.2 Justificación (por R4/R5 y por la ley del 9 nov)

- **Distribuye activamente entre TODOS sus nodos (ley del 9 nov).** Evidencia medida: en 2025 el MSPBS hizo **615 procesos** de compra y adjudicó **Gs 8.747.391.460.383** (1.416 adjudicaciones, 412 proveedores distintos), incluidos **310 ítems de medicamento/insumo por Gs 94.734.154.688** (cota inferior por palabra clave; la medida robusta es el valor adjudicado) — `datasets-nuevos-dominios/salud/siciap-alternativo/dncp-mspbs-resumen-2025.json` (SHA-256 `651c5a9dfc5f01d06b3d379fc95a99ced19ca18d910793bcf830aff8824d2db9`) y `PROCEDENCIA-dncp-mspbs-2025.md`. La red que distribuye: **1.577 establecimientos dependientes del MSPBS** (DIGIES PDF 2025, datos provisorios procesados 24/03/2025; `establecimientos-salud-mspybs-2025.pdf`, SHA-256 `cb7d944085fa6ce4235ed5a3c17b85936bee0bd6f360d4dd0375c0052523da3e`).
- **Licencia/legitimidad (prueba del 6 nov, vigente como prueba).** Ministerio de Estado, mandato legal de rectoría del sistema público de salud. No es un nodo que "llegó"; es el Estado.
- **Punto único de falla (prueba del 6 nov, vigente como prueba).** Si el MSPBS deja de distribuir (medicamentos, presupuesto), toda la red pública lo siente: el parque sanitario tiene stock para ~3 meses y los hospitales ~2 meses (Dirección de Insumos Estratégicos, 2025, citado en `siciap-fuentes-informe.md` §1).
- **R4 (tiendita vs Oxxo).** El MSPBS es el "Oxxo": el nodo grande que reordena el flujo local (pacientes, medicamentos, presupuesto); los establecimientos se adaptan a su distribución.
- **R5 (pares por clase).** La salud pública se compara con países. Pares: otros ministerios de salud. Medición por país: Paraguay — esperanza de vida **73,98 años (2024)** vs mundo 73,48; camas **1,04 por 10.000 (2022)** vs mundo 3,29 (2021); gasto en salud **8,36% del PIB (2023)** vs mundo 10,06%; médicos **3,893 por 1.000 (2022)** vs mundo 1,86 (`PROCEDENCIA-wb-salud.md`). La comparación dice dónde está el sistema paraguayo frente a sus pares; no identifica nodos.

### 3.3 Por qué NO son hub central los otros dos candidatos del 6 nov

- **Hospital de referencia (descartado como hub central; queda como hub regional Nivel 1).** Concentra pacientes y atención compleja (lectura "concentra" del 6 nov), pero **no distribuye a TODOS los nodos**: recibe derivaciones y redistribuye dentro de su zona de referencia. Bajo la ley del 9 nov es un hub secundario (Nivel 1, Atractor Secundario), no el hub central.
- **Aseguradora / IPS (descartado como hub central; hub de su propia red).** El IPS es un nodo grande (en Estado es N0 con 15,08% del licitado; en el DIGIES hay 21 establecimientos IPS), pero distribuye solo a **sus afiliados**, no a todos los nodos de Salud en Paraguay. Es el hub de **su propia red** (la red de seguridad social), una red paralela — no del sistema entero.

### 3.4 Hubs regionales (Nivel 1) y borde — medido por tipo en el DIGIES

Niveles por rol/tipo, no por cuota (no hay flujo por establecimiento medido — GAP, D-07). Fuente: `establecimientos-salud-georreferenciados-digies.csv`, 1.510 filas, 10 columnas (SHA-256 `f974a6f5ed89f62b5aa0b018904eea0587ea4c9c0638939db8514c54969b1c1d`):

| Nivel | Tipo | Cantidad |
|---|---|---|
| Nivel 1 (hub regional) | Hospital Regional | 15 (uno por departamento) |
| Nivel 1 (hub regional) | Hospital Especializado | 12 |
| Nivel 1 (hub regional) | Hospital General | 7 |
| Nivel 1 (hub regional) | Hospital Materno Infantil | 8 |
| Nivel 2 | Hospital Distrital | 41 |
| Borde | Unidad de Salud de la Familia – Estándar | 922 |
| Borde | Puesto de Salud | 315 |
| Borde | Centro de Salud | 85 |
| Borde | USF / USF-Ampliada / Dispensario Médico / Dispensario Indígena | 22 / 8 / 8 / 8 |

### 3.5 Fichas

**Ficha — Hub central: MSPBS**
- Origen: estatal. Nació formal (ministerio, por ley); no es híbrido ni nació en sombra.
- Posición: centro (de la red pública).
- Naturaleza: simbionte. Distribuye a la red y la red le da su legitimidad: el ministerio existe porque la red funciona; la red funciona porque el ministerio distribuye.
- Patrón: distribuye (activamente, a todos sus nodos). No acumula para sí: su función es repartir (presupuesto, medicamentos, personal, protocolos).

**Ficha — Hub regional (clase): Hospital Regional (ej.: H.R. Encarnación, H.R. Ciudad del Este)**
- Origen: estatal (MSPBS). Nació formal.
- Posición: centro de su zona (Nivel 1).
- Naturaleza: simbionte (recibe pacientes de la red de su zona y los devuelve atendidos; distribuye atención compleja).
- Patrón: distribuye (dentro de su zona de referencia) y acumula (concentra la atención compleja de la zona).

### 3.6 Nota entre dominios: el mismo nodo, dos mediciones

El MSPBS es **N0 en Estado** (27,71% del licitado 2025; `estado-snt.md:26,75,92-98`: R 0,0954 (2012) → 0,3833 (2025); b = 1,166, R² = 0,402, n = 14; cruce de alerta y de crisis 2015) **y** hub central propuesto en Salud. Los dos dominios coinciden en el nodo y difieren en la métrica: en Estado se mide por concentración del valor licitado; en Salud se define por distribución activa. Eso es coherencia entre dominios, no duplicación: Estado analiza todas las entidades compradoras del DNCP (el MSPBS aparece ahí como comprador); Salud analiza el sistema de salud (el MSPBS aparece ahí como distribuidor). La guarda de disonancia aplica en ambos: ningún nodo supera al hub central — en Estado el MSPBS es el mayor (27,71%) y nada lo supera.

---

## 4. SOMBRA de Salud

### 4.1 Definición operativa (la que se usa)

> **Nodo sombra de Salud = nodo que mueve/extrae el flujo del dominio (pacientes, recetas/medicamentos, datos) evitando sistemáticamente el coste de estar visible en Salud (protocolo, registro sanitario, trazabilidad del medicamento — lista C-01 del 6 nov), pegado al hub del que extrae.**
>
> Sentido usado: **Nodo Sombra v2.0 (extracción)** + **R3** (la sombra se define por lo que cuesta la luz en su dominio). La palabra "luz" no aparece en la definición operativa; aparece "coste de estar visible". La fórmula retirada ("sin pagar la luz") NO se usa. El sentido Axioma 0.2 (proyección Π_θ) NO se usa para nodos de dominio.

El flujo que la sombra mueve/extrae es el acordado (§3.1 de la D-01; Elán, msg `7054b77f`): **pacientes** (personas que se mueven por la red), **recetas/medicamentos** (el flujo de fármacos) y **datos** (los registros de atención: HIS/SICIAP).

### 4.2 Candidato (a) — Clínica informal

Mueve pacientes (flujo) sin protocolo y sin registro sanitario. Cobra por atender (extrae) sin pagar el coste. Es uno de los dos candidatos que el trabajo 2026-11-10 dejó "sin elegir" ("clínica informal / farmacia sin registro"); aquí se elige como propuesta.

- Origen: nació en sombra (nunca se registró) o nació formal y se fue a sombra (perdió el registro / dejó de cumplir el protocolo). No se distingue sin dato; se registra la alternativa.
- Posición: sombra / borde.
- Naturaleza: parásito (extrae todos los días: cobra por consulta sin pagar el coste) — con la lectura alternativa de simbionte si atiende a una población que la red formal no alcanza (el mismo puesto puede ser los tres en distintos momentos; la distinción depende de a quién atiende, no medible con los datos en mano).
- Patrón: extrae (cobra por atender) y hiberna (aparece y desaparece; no tiene registro que la ate a un lugar).
- **Medición: GAP.** No hay dataset de clínicas informales. El DIGIES registra solo establecimientos formales (1.510); la sombra es lo que NO está en el registro — pero la ausencia del registro no prueba sombra (puede ser privado formal: hay 6 "Hospital Privado" en el DIGIES). Proxy propuesto (no medible hoy): establecimientos que prestan atención fuera del registro DIGIES, por comparación de registro vs censo de prestadores (dataset no en mano). Se marca como proxy por construir, no como medición.

### 4.3 Candidato (b) — Farmacia sin registro / venta de medicamentos sin trazabilidad

Mueve medicamentos (flujo) sin registro sanitario y sin trazabilidad del medicamento. Vende (extrae) sin pagar el coste. Es el segundo candidato "sin elegir" del trabajo 2026-11-10; aquí se elige como propuesta.

- Origen: nació en sombra (nunca se registró) o nació formal y se fue a sombra.
- Posición: sombra / borde.
- Naturaleza: parásito (extrae: vende sin pagar el coste de registro/trazabilidad).
- Patrón: extrae (vende todos los días) y replica (replica el modelo de la farmacia formal sin el coste).
- **Medición: GAP.** Ningún dataset en mano cubre farmacias (lo dicen explícitamente las procedencias: BM/GHO/OWID/UNICEF "NO cubren farmacias"; SICIAP no trae farmacias). Proxy propuesto (no medible hoy): medicamentos vendidos fuera del circuito formal — requiere registro de farmacias + trazabilidad (Decreto 3668/2025, trazabilidad de medicamentos no vacunales: sigue sin dataset localizado, `siciap-fuentes-informe.md` §5). El WUENIC (cobertura por antígeno) es un proxy de **disponibilidad de medicamentos** a nivel nacional (qué vacunas llegan y cuáles no), no un identificador de nodos sombra: una caída de cobertura de un antígeno señala un problema de distribución de ese medicamento, no identifica al nodo sombra. Paraguay DTP3 (WUENIC, verificado): 2020: 79, 2021: 70, 2022: 69, 2023: 71, 2024: 80 (caída COVID y recuperación).

### 4.4 Lo que NO es sombra — Farmacia registrada (reclasificación)

La farmacia registrada paga el coste (registro sanitario, trazabilidad) y distribuye medicamentos en el borde de la red. Es un nodo formal (Nivel 2/3), no un puente y no una sombra. Elán la nombró "puente" el 6 nov bajo la plantilla vieja (msg `7054b77f`); bajo la ley del 9 nov el puente es un enlace, no un nodo (D-01 §1.3, §3.5).

- Origen: privado (o público, si es farmacia de un establecimiento). Nació formal.
- Posición: borde (distribuye el medicamento al final de la cadena).
- Naturaleza: simbionte (distribuye el medicamento que el sistema produce/compra).
- Patrón: distribuye (el medicamento, al paciente).
- Operador de puente: sí — puede crear el puente cuando inicia una comunicación entre dos nodos del mismo nivel (§4.5). Se anota como operador, no como posición.

### 4.5 El puente (contexto necesario: qué conecta con la sombra)

El puente en Salud es la **comunicación de derivación / contrarreferencia entre dos establecimientos del MISMO nivel, al inicio de un episodio de atención conjunta** (D-01 §3.5). Es el enlace, no el establecimiento. Se crea cuando los dos nodos empiezan a atender juntos a un paciente (la derivación); se rompe cuando el episodio termina (la contrarreferencia cierra el vínculo); no se reconstruye (un nuevo episodio crea un nuevo enlace). La derivación habitual es de un nivel bajo a uno alto (no es puente: son distintos niveles); el puente es la derivación **entre pares del mismo nivel** (p. ej., dos Hospital Regional que se reparten un caso por capacidad, o dos Centro de Salud que coordinan un traslado). Medición: GAP (D-07) — el proxy es el número de derivaciones/contrarreferencias entre establecimientos del mismo nivel por periodo, y el dataset que lo traería es SICIAP ("Servicios" y "Disponibilidad de Servicios"), bloqueado.

---

## 5. Estatus y qué queda para el Capitán

**Estatus de estas definiciones: PROPUESTA DERIVADA (D-01, 2026-11-12) para verificación de Elán.** Llenan los huecos del informe de Drive; no cierran D-01 por sí solas. D-01 se cierra cuando Elán confirma o corrige. Las preguntas de verificación son las de la propuesta §6.1:

1. **¿El MSPBS es el hub central de Salud?** La propuesta dice que sí (distribuye activamente a toda la red pública). Alternativas descartadas con argumento: hospital de referencia (concentra, no distribuye a todos — queda como hub regional Nivel 1) e IPS (hub de su propia red, no del sistema entero). Si Elán ve otro hub, la propuesta se corrige.
2. **¿La sombra de Salud es la clínica informal y la farmacia sin registro / venta sin trazabilidad?** La propuesta las elige con R3 + extracción v2.0. Si Elán ve otra sombra (u otra lectura de la farmacia), se corrige.
3. **¿El puente en Salud es la derivación entre pares del mismo nivel (y entre farmacias del mismo nivel)?** La propuesta lo deriva de la ley del 9 nov; Elán lo confirma o lo corrige.

**Lo que estas definiciones NO resuelven (queda abierto):**
- La tensión hub-distribuidor vs hub-extractor (ver §2.1): la auditoría del Capitán con Claude decide qué entra. Si Claude mantiene el veredicto (distribuidor solo como subtipo), el MSPBS queda como **hub distribuidor (subtipo)** dentro del marco, y la sombra se define por extracción v2.0 como aquí — las dos cosas son compatibles en ese encuadre.
- **D-03:** operacionalizar la luz por dominio como energía cinética liberada. Estas definiciones no lo hacen; usan el coste (C-01).
- **Disonancia:** observable y umbral abiertos (§(d) 5). No se afirma que ningún nodo de Salud esté en disonancia.
- **D-04:** ¿puede el puente ser una persona? No se deriva; queda para Elán.

---

## 6. Dependencias con el inventario SICIAP (ítem 3, en curso en paralelo)

El inventario SICIAP (ítem 3 de la orden de cierre de huecos) está reintentando `datos.gov.py` por los 6 CSV originales. Este ítem no lo esperó, por encargo. Esto es lo que ese inventario puede y no puede cambiar de estas definiciones:

### 6.1 Estado actual de SICIAP (verificado 2026-11-07, `siciap-fuentes-informe.md`, SHA-256 `5caf0af9e94684471daa970a241b5fd8293dddc5a7ada405bd763529a41d32c7`)

Los 6 CSV SICIAP (Productos, Establecimientos, Disponibilidad por Establecimiento, Disponibilidad histórica, Servicios, Disponibilidad de Servicios) **no están en mano**: `datos.gov.py` / `datos.mspbs.gov.py` en mantenimiento (verificado 2026-11-07 ~13:20, "Sitio en Mantenimiento", 2.638 bytes) y no aparecieron en ninguna fuente alternativa (CKAN muerta, Wayback sin snapshots, GitHub sin espejos, prensa sin archivo descargable). SICIAP = Sistema de Información y Control de Inventarios Automatizado del Paraguay (Res. S.G. N° 559/2013, ampliada por Res. S.G. N° 018/2019); listado básico 494 drogas + 690 insumos = 1.184 ítems.

### 6.2 Los tres universos de establecimientos (no mezclar)

(`siciap-fuentes-informe.md` §3, ADVERTENCIA DE UNIVERSO)

| Universo | N | Fuente |
|---|---|---|
| DIGIES PDF 2025 (establecimientos MSPBS) | **1.577** | PDF DIGIES 2025, datos provisorios procesados 24/03/2025 (`establecimientos-salud-mspybs-2025.pdf`, SHA-256 `cb7d944085fa6ce4235ed5a3c17b85936bee0bd6f360d4dd0375c0052523da3e`) |
| DIGIES mapa georreferenciado (KML/CSV) | **1.510** | `establecimientos-salud-georreferenciados-digies.csv` (SHA-256 `f974a6f5ed89f62b5aa0b018904eea0587ea4c9c0638939db8514c54969b1c1d`); KML SHA-256 `b09536a747058f2d2e29ed796f5454a21298afd7100cecaeaec69a229c5d3a62` |
| HIS + SICIAP | **1.322** | Nota MSPBS, julio 2026 |

El universo DIGIES es público + privado + IPS + Hospital Militar + Hospital de Policía. La diferencia 1.577 − 1.510 = **67 no explicada, registrada, no resuelta**. Los tres universos no coinciden; no mezclar.

### 6.3 Qué puede cambiar el inventario SICIAP cuando llegue (y qué no)

**Lo que NO cambia: las definiciones.** El hub (MSPBS) y la sombra (clínica informal, farmacia sin registro) se definen **por rol/tipo, no por cuota**: no hay flujo por nodo medido, así que ningún número de establecimientos las mueve. La D-01 lo marca así explícitamente (niveles por rol/tipo, no por cuota). Que SICIAP traiga 1.322 o 1.577 establecimientos no cambia quién es el hub ni quién es la sombra.

**Lo que SÍ puede cambiar: la medición (proxies de la D-01 §3.6).**
1. **Medición del hub por establecimiento.** Hoy el hub se mide solo por lo que compra/distribuye en agregado (615 procesos, Gs 8.747 billones) y por el tamaño de su red (1.577). Con SICIAP ("Disponibilidad por Establecimiento", "Disponibilidad histórica") se mediría **a quién llega qué, por establecimiento** — la distribución activa por nodo, que es la métrica que la definición de hub-distribuidor exige y que hoy falta (GLOSARIO: "con la métrica por dominio que hoy falta").
2. **Medición del puente.** El proxy del puente (derivaciones/contrarreferencias entre establecimientos del mismo nivel por periodo) depende de los CSV SICIAP "Servicios" y "Disponibilidad de Servicios". Sin ellos el puente está definido pero no medible.
3. **Conciliación de universos.** Si SICIAP trae su propio listado de establecimientos (1.322 HIS+SICIAP), se podrá conciliar contra DIGIES (1.577 PDF / 1.510 mapa) y resolver o acotar la diferencia de 67. Eso afecta el **conteo de nodos de la red**, no las definiciones.
4. **Los conteos por tipo (Nivel 1).** Los conteos HR 15 / HE 12 / HG 7 / HMI 8 / HD 41 vienen del DIGIES, no de SICIAP; se mantienen salvo que SICIAP los contradiga.
5. **La sombra (a) y (b) siguen siendo GAP aunque SICIAP vuelva.** SICIAP no trae farmacias ni clínicas informales (lo dicen explícitamente las procedencias). El inventario SICIAP no cierra la medición de la sombra; para eso hacen falta registro de farmacias + trazabilidad (Decreto 3668/2025, sin dataset) y censo de prestadores informales (sin dataset). Si el ítem 3 encuentra los 6 CSV, el siguiente paso es medir los proxies de la D-01 §3.6 — no redefinir.

---

## 7. Fuentes citadas

| Documento | Sección | Fecha | Identificación |
|---|---|---|---|
| `informe-salud.md` (Drive) | Plantilla §1 (hub/sombra VACÍOS) | 2026-11-21 19:55:16 CST | Drive ID `1bwo4yvnkWFuu8SvuLrfo1aimsYEShZwn`; 2.139 B; SHA-256 `eeb09fe6…`; copia local `cierre-huecos-2026-12-10/informe-salud-drive-2026-12-10.md` |
| `INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` (Drive) | §1 fila 5; §3.6; §5 D-01, D-07 | 2026-11-10 (mod. 2026-11-21) | Drive ID `1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB`; 53.419 B; SHA-256 `57e756e2…` (recalculado aquí) |
| `propuesta-D01-D02-2026-11-12.md` | §1.1–1.5; §2; §3 (D-01 Salud); §6.1–6.4 | 2026-11-12 | `drive-descargado-2026-12-04/`; 74.380 B; SHA-256 `dd31f2b4…` (recalculado aquí) |
| `salud-analisis-previos-2026-12-07.md` | §0–§1 (no existe análisis SNT de Salud) | 2026-12-07 | `~/workspace/snt-taxonomia/`; SHA-256 `144ddbc2…` (recalculado aquí) |
| `GLOSARIO_SNT_ESTATUS_2026-12-03.md` | Hub distribuidor (subtipo); Disonancia; Puente | 2026-12-03 | SHA-256 `f0c933cd…` (recalculado aquí) |
| `DEFINICIONES_SNT_DRIVE_VS_REPO_2026-12-03.md` | §2.5 Hub; §2.6 Sombra; corrección de proveniencia (nombres Mole, definiciones Elán) | 2026-12-03 | SHA-256 `e032fb7c…` (recalculado aquí) |
| `TEORIA_ATRAS_ADELANTE.md` (Drive) | §(c) definiciones 9 nov; §(d) preguntas abiertas | 2026-11-09 | Drive ID `1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg` (citado vía DEFINICIONES y D-01; no re-descargado aquí) |
| `~/workspace/snt-repo/README.md` | :7-8 (R(t)); :313 (Nodo Hub) | marco v34, HEAD `5262487` | Repo https://github.com/Inzainos/The-shadow-Node-Theory |
| `~/workspace/snt-repo/papers/marco_teorico.md` | Axioma 0.2 (sombra/proyección) :144-147 | marco v34 | Repo, HEAD `5262487` |
| `estado-snt.md` | :26, :75, :92-98 (MSPBS N0 27,71%; b = 1,166) | 2026-11-09 | 58.538 B; SHA-256 `5174e7a2…` (recalculado aquí) |
| `finanzas-analisis-previos-2026-12-07.md` | §1.2 nota de desviación (hub concentrador) | 2026-12-07 | `~/workspace/snt-taxonomia/` |
| `siciap-fuentes-informe.md` | §§1–5 (6 CSV no encontrados; sustitutos; universos) | 2026-11-07 ~13:35 | SHA-256 `5caf0af9…` (recalculado aquí) |
| `establecimientos-salud-georreferenciados-digies.csv` | Conteos por tipo (1.510 filas) | 2026 | SHA-256 `f974a6f5…` |
| `establecimientos-salud-mspybs-2025.pdf` | 1.577 establecimientos DIGIES 2025 | 2025 (proc. 24/03/2025) | SHA-256 `cb7d9440…` |
| `dncp-mspbs-resumen-2025.json` | 615 procesos; Gs 8.747.391.460.383 | 2025 | SHA-256 `651c5a9d…` |
| `taxonomia-por-dominio-llenada-2026-11-10.md` | §3.1; deja D-01 a Elán | 2026-11-10 | SHA-256 `971209d8…` (recalculado aquí) |

**Búsquedas sin resultado (reportadas tal cual):** no existe `salud-snt.md` ni script `aplicar_snt_salud*.py` ni `salud-snt-valores.csv` ni `salud-snt-verificacion.json` en `~/workspace/snt-taxonomia/` ni en `~/workspace/snt-repo/` (verificado por búsqueda 2026-12-07 y confirmado en esta sesión por la ausencia en los listados). No existe un informe de Salud distinto de `informe-salud.md` en Drive (búsqueda `name contains 'salud'`, 2026-12-10 ~03:57 CST: solo `informe-salud.md` y `snt-datasets-salud-2026-12-04.zip`).

---

*Trabajo definicional, sin análisis estadístico nuevo y sin cifras nuevas. Las cifras citadas son todas de documentos existentes, con su fuente. Nada se modificó. Nada se subió al repo ni a Drive.*
