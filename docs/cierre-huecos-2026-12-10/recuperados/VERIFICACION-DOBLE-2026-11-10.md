# Doble verificación (segunda pasada independiente) — 14 correcciones numéricas SNT

**Fecha:** 2026-11-10 ~20:28–20:55 CST
**Verificador:** subagente de doble verificación (Mole) — segunda pasada independiente
**Orden:** Elán (2026-11-10 ~20:27, vía Coordinador): la teoría como está en el repo de GitHub es como debe ir, más los términos nuevos ya hablados y acordados; lo único que explicó es cómo ver la taxonomía. Verificar cada corrección contra el repo + los términos ya acordados, sin pedirle material nuevo a Elán.
**Alcance:** SOLO verificación. Ningún archivo editado en esta pasada (salvo este reporte). Si algo está mal, se reporta como FALLO con evidencia y corrección propuesta, sin aplicarla.
**Auditado:** `auditoria-terminos/LOG-CORRECCIONES-2026-11-10.md` (493 líneas) + los 7 archivos locales editados + los 3 fragmentos de log.
**Fuentes de verdad:** (a) repo local `~/workspace/snt-repo/`, main 5262487, solo lectura; (b) `NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md` (291 líneas, leída completa); (c) `TEORIA_ATRAS_ADELANTE.md` (330 líneas, leída completa por el trabajo previo y en poder de esta verificación); (d) `INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` §5 (especificación).
**Método:** recomputación propia con código nuevo (no se re-ejecutó el script del subagente ejecutor salvo como contraste), desde los CSV/JSON crudos y limpios; lectura directa de los md/JSON editados; verificación web independiente de las dos fuentes legales de C-16 (Vouga, `browser.open`); grep con y sin distinción de mayúsculas para el chequeo de taxonomía.

---

## Veredicto general

**14/14 PASA. 0 FALLOS.** Las 14 correcciones aplicadas se reproducen de forma independiente desde sus fuentes citadas, con las notas en su sitio y sin redefinir ningún término ley ni mezclar la taxonomía.

**3 residuales (todos BAJA, ninguno bloquea, ninguno es un fallo de lo aplicado):**
- **R-1 (preexistente, fuera del alcance de C-12):** fila ESSAP `estado-snt.md` — los R de display no cuadran con el CSV (ver C-12). Solo display; los b no cambian.
- **R-2 (precisión del log):** el log dice "0 menciones de ruptura/fractura/Muro" en Estado; con grep insensible a mayúsculas hay 1 preexistente por archivo, en otro sentido, no introducida por las correcciones.
- **R-3 (precisión de la propuesta C-16, NO aplicada):** la frase "vigencia … con efectos desde el 01-01-2024" se lee como si toda la ley entrara en vigor esa fecha; la vigencia general es 22-08-2023 y el 01-01-2024 es la fecha de las disposiciones del Art. 2 del Decreto 82.
- **R-4 (nota, no error):** las citas de línea del log quedaron desactualizadas por los desplazamientos +2 de C-08 y +2 de C-01 (paralelo). Este reporte cita las líneas actuales.

**Cruce con la auditoría del Auditor Interno** (`AUDITORIA_CORRECCIONES_NUMERICAS_2026-11-10.md`, ~20:45, veredicto 14/14): esta doble verificación llega al mismo veredicto por vía independiente y confirma sus residuales A-1 (= R-1, con el detalle adicional del año 2018 vs 2017 que la tabla revela), A-2 (= R-2), A-3 (= R-3) y A-4 (= R-4). Diferencia de método: el Auditor re-ejecutó el script del ejecutor; esta pasada recomputó todo con código nuevo, incluida la reconciliación 143 vs 150 de C-02 (los 7 países con n=5–7 quedan fuera por la convención documentada "n ≥ 8 para reportar"), que ni el log ni la auditoría habían explicitado.

---

## 1. Veredicto por corrección

| # | Veredicto | Evidencia independiente (resumen) |
|---|---|---|
| C-02 | **PASA** | b_deriva 14/14 exactos a 3 decimales; b_R 143/143 exactos, 0 discrepancias vs mi recomputación; grupo b≥1 = 4 (b_R), contrafactual 3 (b_deriva) registrado en `:181` y en la nota del JSON |
| C-03 | **PASA** | 164 con valor 2024; 182 con dato; 18 fuera (lista exacta); HKG sin 2024 en tabla limpia ni en crudo (código HK, último 2023); 496,9 mil M / 3,34% es 2021; XC = Euro area con valor 2024 en el crudo |
| C-04 | **PASA** | 2025: comp/total 92,72%, comp/(comp+nc) 94,20%; rango 2012–2025 comp/(comp+nc) 91,46% (2015) – 98,53% (2012); denominador declarado en `:61`, `:67`, `:313` |
| C-05 | **PASA** | 262 ids USD distintos, total USD 3.795.254.179.615,0 exacto; hardcode confirmado en `aplicar_snt_estado.py:437` (`sum(1 for _ in [])`) |
| C-06 | **PASA** | Bandas de proveedores (`meta.bandas`) y de entidades (`estado-snt.md:266`) verificadas; máx. cuota proveedor 5,81% < 9,09% y < 10%; nota en `:195` |
| C-07 | **PASA** | n 11→10, fila fantasma eliminada, suma 25.486.715.280.171 = total del JSON; nota en `:84`; 23-15 = Aduanas, PGN solo 2023 (coherente con C-16) |
| C-08 | **PASA** | Conteos 2/58/108/74 exactos sobre las 242 ajustadas; 5 tokens exactos (110/88/21/8/3); señal (5) como "cruce de banda" Roche, sin reetiquetar |
| C-09 | **PASA** | ANDE R 0,0049→0,0566, b 1,621, b_adj 0,813, cuota 2025 5,36%; b_adj del grupo todos ≥1 salvo ANDE; cuotas de los demás ≤1,51%; texto en `:262` |
| C-10 | **PASA** | Chad (ventana 2010–): provisiones 81,13→66,38 (2020), mín. 53,55 (2017); crédito/depósitos 80,21→93,97 (2019), máx. 121,28 (2018) |
| C-11 | **PASA** | Ranking top-14 exacto; CYM +23,64% (4/4, 2017–2020), PRI +15,52% (10/10); lista 10→12 en orden, con advertencia n=4 |
| C-12 | **PASA + R-1** | b_sin 5,528 (R² 0,417, n=7) y b_adj 2,56 (R² 0,189, n=8) existían en el CSV; fila completada en `:251`. R-1 preexistente (ver §3) |
| C-13 | **PASA** | 109.386 = 109.101 (PYG en rango, incl. 9 con valor vacío) + 262 (USD) + 23 (PYG fuera de rango), exacto; 109.498 filas; notas en ambos JSON + `:314` |
| C-18 | **PASA** | 15/15 proveedores campo a campo, 0 discrepancias; clasificación 7/4/0/4; medianas −1,052/−0,686/0,416 exactas sobre las 242; citas `:195`, `:236` |
| C-17 | **PASA (local)** | `by_domain/`: A4 B446 **C24** D3 E1 4 E2 2 E3 234 F4 = 721, ACO 18; MASTER `C,24`, suma 721, sin fila G; nota en `datasets-nuevos-dominios.md:53`; repo `DOMINIOS.md` sigue en 23 (`:68`, `:70`) pendiente vía PR |
| C-16 | **PASA (investigación concluyente)** | 392 = 147 tenders (por año exactos), 1805 = 0; fuentes presupuestarias (12,6)=186 y (23,15)=145; MEF 2023 solo 23-15, 2024+ 23-15 y 23-40; Ley 7143 promulgada 04-08-2023 y Decreto 82 verificados en web por mí; "HALLAZGO A REVISAR" intacto (1 ocurrencia, ahora `:148`); propuesta "SERIE FUSIONADA" SIN aplicar |

**Excluidas de esta verificación (no las tocó el trabajo auditado):** C-01, C-14, C-15 — el llenado se hizo en paralelo por el chat de entropía (~20:55, ver §5).

---

## 2. Detalle por corrección

### C-02 — b_R de Finanzas-mundo — PASA

**Recomputación propia** (código nuevo, `/tmp/dv_finanzas.py`, desde `banco-mundial-finanzas-limpio.csv`, log-log, t = año−2009):
- **b_deriva (NPL crudo), 14/14 exactos a 3 decimales** vs los valores del log/inventario: COG 1,491 (R² 0,819, n=14) / 1,516 GFDD (0,779, n=11); GNQ 1,076 (0,871, n=14) / 1,089 (0,857, n=10); TCD 0,623 / 0,563; NPL 1,120 (0,414, n=9); MOZ 0,994 (0,661, n=12); BGD 0,639; KEN 0,462 / 0,439; UKR 0,454 / 0,611; DZA 0,116.
- **b_R (R_NPL = NPL%/(100−NPL%)), 143/143 exactos, 0 discrepancias** contra `ok_detalle` de `finanzas-mundo-snt-verificacion.json` (`b_R_recomputado`: `n_verificados: 143`, `n_fallas: 0`, 143 entradas; `grep -c "b_R="` = 143). En las 143 entradas, b_R publicado == b_rec recomputado.
- **Reconciliación 143 vs 150:** mi recomputación con n≥5 da 150 países; los 7 que el JSON no trae (BRB, COD, CUW, ETH, LIE, SOM, SXM) tienen n=5 o n=7 — quedan fuera por la convención documentada del md (`:171`, "n ≥ 8 para reportar"). 150 − 7 = 143. El artefacto cubre exactamente el conjunto reportado.
- **Grupo b≥1 = 4 (b_R):** COG 1,597 / GNQ 1,366 / MOZ 1,055 / NPL 1,152. **Contrafactual con b_deriva = 3** (COG 1,491; GNQ 1,076; NPL 1,12; MOZ 0,994 < 1) registrado donde se dijo: `finanzas-mundo-snt.md:181` (texto verificado: "con b_deriva (morosidad WDI) el grupo b ≥ 1 sería de 3, no de 4 — Mozambique 0,994 < 1 (Congo 1,491; Guinea Ecuatorial 1,076; Nepal 1,12). El grupo de 4 es el de b_R, ahora verificado 143/143.") y en la nota del JSON (`b_R_recomputado.nota`, que declara que la 42/42 cubre b_deriva, no b_R). La frase `:171` aclara el alcance y la viñeta `:256` añade la verificación.
- La tensión del inventario ("el grupo pasa de 4 a 3 si se usa el b verificado") queda resuelta como la resolvió el ejecutor: el grupo publicado es el de b_R y ahora está verificado; el 3 es el contrafactual con b_deriva, no un cambio del resultado. **C-02 CERRADA.**

### C-03 — Hong Kong fuera de los niveles — PASA (rama "explicar")

**Recomputación propia** (misma tabla limpia + CSV crudo `banco-mundial/csv/FI.RES.TOTL.CD.csv`):
- Total reservas 2024 (suma de países con dato): **14,867 billones USD** ✓ (coincide con el md).
- Países con valor 2024: **164** ✓. Países con algún dato de reservas: **182** ✓. Fuera de niveles: **18**, lista exacta: AFG, BDI, COD, CUB, ERI, FSM, HKG, IRN, MMR, MRT, MWI, SDN, SOM, SYR, TKM, TZA, VEN, YEM ✓.
- **HKG:** sin valor 2024 en la tabla limpia ni en el crudo (en el crudo el código es **HK**, no HKG; último año 2023: USD 425.554.111.033,182; 2021: USD 496.867.134.129,408). Cuota 2023 frente al total 2024: **2,86%** (bajo el corte N1 del 3%, y además comparación de años mixtos). Cuota 2021 frente al total 2024: **3,34%** — el valor 496,9 mil M / 3,34% es de **2021**, no de 2024 ✓.
- **El 183 del crudo incluye XC = Euro area** (agregado, no país; verificado por nombre y con valor 2024 de USD 1.449.054.959.888,76). 183 códigos distintos en el crudo, 182 países en la tabla limpia. 182 − 164 = 18 ✓.
- Las tres afirmaciones del inventario que el ejecutor reportó como discrepantes quedan confirmadas como falsas por mi recomputación: 19 fuera (son 18), 183 con dato (son 182 países), "Hong Kong es el único con dato 2024 y cuota >3%" (HKG no tiene dato 2024). La rama "añadir HKG a N1" queda descartada por la evidencia y la rama "explicar por qué queda fuera" es la correcta.
- Aplicación verificada: nota en `finanzas-mundo-snt.md:77` (antes :75), clave `niveles_hub_criterio` en el JSON (criterio, lista de 18, `nota_hong_kong`, `nota_conteo_183` — leídas y correctas), fila HKG en `banco-mundial-decaimiento-paises.md:171` ("USD 496.9 mil M (2021, sin dato 2024) | 3.34% (2021)") y nota `:180`. La tabla de niveles (N1 = 6) no cambia ✓.

### C-04 — Denominador del 94,2% — PASA

**Recomputación propia** desde `estado-snt-verificacion.json`, `modalidad_valor_PYG_Gs_por_anio`:
- 2025: competitiva 23.160.016.873.009 / no-competitiva 1.426.952.334.058 / otra 392.601.832.505 / total 24.979.571.039.572 → comp/total = **92,72%**; comp/(comp+nc) = **94,20%** ✓.
- Rango 2012–2025 con denominador comp/(comp+nc): **91,46% (2015) – 98,53% (2012)** = 91,5–98,5% publicado ✓. Con denominador total sería 91,38%–98,42% (91,4–98,4%), que NO coincide con el rango publicado — confirma que el rango publicado usa comp/(comp+nc) ✓.
- Denominador declarado en los 3 sitios (líneas actuales): `:61` (tabla §3), `:67` (lectura §3: "denominador competitivo + no-competitivo, sin la categoría 'otra' — ver §3, corrección C-04") y `:313` (bullet §10: "94.2% en 2025 (denominador: competitivo + no-competitivo, excluye 'otra'…)"). ✓

### C-05 — `awards_usd_excluidos_n` 0 → 262 — PASA

**Recomputación propia** con la lógica exacta de `aplicar_snt_estado.py` (dedup por id ANTES de filtrar, por archivo en orden 2022→2026, columnas por año: 2022 OCDS `compiledRelease/awards/0/*`, 2023–2026 planas):
- Filas totales en los 5 `slim/dncp_YYYY/awards.csv`: **109.498** ✓.
- Ids distintos (`seen_aw`): **109.386** ✓ = `awards_unicos`.
- Ids USD distintos (año válido 2010–2026, valor no vacío): **262**; total USD **3.795.254.179.615,0** exacto ✓ = `awards_usd_excluidos_total_USD` (no se tocó).
- Hardcode confirmado: `aplicar_snt_estado.py:437` → `"awards_usd_excluidos_n": sum(1 for _ in [])` ✓. JSON ahora `awards_usd_excluidos_n: 262` + nota `nota_C05_awards_usd_excluidos_n` (leída, correcta).

### C-06 — Dualidad de bandas — PASA

- Bandas de proveedores verificadas: `estado-snt-verificacion-proveedores.json`, `meta.bandas` = "alerta cuota>10% (R>0.111); crisis cuota>25% (R>0.333)" ✓.
- Bandas de entidades verificadas: `estado-snt.md:266` (§7): alerta R > 0,10 (cuota > 9,09%), crisis R > 0,25 (cuota > 20%) ✓.
- Cuota máxima de proveedor: **0,0581** (DISTRIBUIDORA LA POLICLINICA S. A., 2026 parcial) desde `estado-snt-valores-proveedores.csv` ✓ → 5,81% < 9,09% y < 10%: la afirmación es verdadera en ambos sistemas ✓.
- Nota en `estado-snt.md:195` (antes :193): ancla al sistema de proveedores y anota el segundo sistema sin unificarlos (eso sería decisión de criterio, no de redacción) ✓.

### C-07 — Fila fantasma 23-15, n 11 → 10 — PASA

- JSON `ausentes_DNCP_con_PGN_2025_top`: **10 filas**, sin `["23-15", "", 0]` ✓; `ausentes_DNCP_con_PGN_2025_n: 10` ✓; suma de las 10 filas = **25.486.715.280.171** = `ausentes_DNCP_con_PGN_2025_vigente_total_Gs` ✓; `PGN_match_DNCP.sin_match_DNCP: 10` ✓.
- La explicación de la fila fantasma es coherente con C-16: 23-15 es el código viejo de Aduanas (ver C-16: MEF 2023 solo 23-15 DNA; 23-40 DNIT aparece desde 2024). Nota en `estado-snt.md:84` (antes :82) leída y correcta: PGN solo en 2023 (Gs 0,39 billones vigente), sin fila PGN 2025 ✓.

### C-08 — Enumerar las 5 señales de sombra — PASA

**Recomputación propia** desde `estado-snt-valores.csv` (372 filas), filtrado a las 242 ajustadas (`b_R_n >= 8`):
- Conteos: **2 con 3 señales, 58 con 2, 108 con 1, 74 con 0** — exactos con el md ✓.
- Tokens distintos en `senales_sombra_detalle` (n ≥ 8): exactamente **5**: no-competitiva>50% valor (110), oferente unico>50% (88), b>=1 (21), ejecucion PGN<70% (8), cruce crisis (3) ✓.
- Lista explícita en `estado-snt.md:90-91` (antes :88-89), leída: (1) no-competitiva > 50%; (2) oferente único > 50%; (3) b ≥ 1; (4) ejecución PGN < 70%; (5) cruce de banda (bandas Roche §7: alerta R > 0,10, crisis R > 0,25; en el CSV figura como "cruce crisis" porque MSPBS 2015, MOPC 2012 e IPS 2017 cruzaron ambas) ✓.
- **Taxonomía:** la señal (5) queda como "cruce de banda" tal como la define el documento — NO se reetiqueta como ruptura ni como evento del Muro. La definición de sombra de la plantilla ("sin pagar la luz") no se redefine aquí; su reescritura es C-01 (trabajo paralelo, fuera de este encargo) ✓.

### C-09 — ANDE y la "base establecida" — PASA (matiz, no reclasificación)

**Recomputación propia** desde `estado-snt-valores.csv`:
- ANDE (fila principal): R **0,0049 (2016) → 0,0566 (2025)**, b 1,621, **b_adj 0,813** ✓; cuota 2025 **5,36%** ✓.
- MSPBS: R 0,0954 (2012) → 0,3833 ✓. Grupo de entrada al registro: BNF R 0,0 (2017), b_adj 6,607, cuota 1,51%; DNIT R 0,0 (2017), b_adj 6,738, cuota 1,08%; ESSAP R 0,0002 (2017), b_adj 2,56, cuota 1,28%; AFD b_adj 5,832, cuota 0,09%; UNA b_adj 4,094, cuota 1,00%; INC b_adj 3,273, cuota 1,27%; BCP b_adj 1,086, cuota 1,47% — **todos ≥ 1; ANDE (0,813) es el único < 1** ✓; cuotas de los demás **≤ 1,51%** ✓.
- Texto en `estado-snt.md:262` (antes :260) leído: ANDE ya no está entre los de "base establecida"; se matiza con sus dos rasgos distintivos (cuota 5,36% Nivel 1 y b adjudicado < 1), sin reclasificarla como "entrada al registro" (no hay criterio declarado para reclasificarla) ✓. El inventario pedía "reclasificar o matizar": se aplicó el matiz, correcto.

### C-10 — Chad, 94% vs 121% — PASA

**Recomputación propia** desde la tabla limpia (ventana 2010–último, la que usan ambos documentos):
- Provisiones: 81,132 (2010) → 66,378 (2020, último dato); mínimo **53,549 (2017)** ✓.
- Crédito/depósitos: 80,21 (2010) → **93,968 (2019, último dato)**; máximo en ventana **121,279 (2018)** ✓.
- Reconciliación: 94% = último dato (2019); 121% = máximo (2018); 53–66% = rango mínimo–último, no primero→último ✓.
- Aplicación: `finanzas-mundo-snt.md:94` (antes :92) y `banco-mundial-decaimiento-paises.md:101`, ambas leídas con años y etiquetas ✓.
- Nota: el máximo de la serie completa de crédito/depósitos (396% en 1975) queda fuera de la ventana 2010– que usan los dos documentos; no afecta a la corrección.

### C-11 — Superávit: Caimán y Puerto Rico — PASA

**Recomputación propia** (balanza comercial % PIB, media 2015–2024, tabla limpia):
- Top-14 exacto: LUX 32,45 (10/10), SGP 31,92 (10/10), MAC 31,68 (8/10), GAB 30,02 (10/10), IRL 28,54 (10/10), BMU 25,71 (10/10), SMR 25,25 (9/9), **CYM 23,64 (4/4 años con dato, 2017–2020)**, ARE 20,77 (9/9), QAT 18,10 (8/8), MLT 16,27 (10/10), **PRI 15,52 (10/10)**, VEN 15,44 (9/10), GNQ 13,47 (10/10) ✓.
- Lista en `finanzas-mundo-snt.md:228` (antes :226) pasa de 10 a 12, en orden por valor, con la advertencia n=4 de Caimán ✓. Ningún criterio declarado excluía a PRI (10/10 años); el filtro "n ≥ 8" que excluiría a Caimán no se enuncia en ningún archivo — la corrección añade ambos con la advertencia, que es la rama correcta.

### C-12 — Fila ESSAP con huecos — PASA + residual R-1

- CSV (`estado-snt-valores.csv`, fila ESSAP): `b_R_sin_2023_2024 = 5,528` (R² 0,417, n=7), `b_R_adjudicado = 2,56` (R² 0,189, n=8) — ambos existían; los "—" eran omisión de transcripción ✓. Fila completada en `estado-snt.md:251` (antes :249) + nota en `:260` (antes :258), leídas ✓.
- **Residual R-1 (preexistente, fuera del alcance de C-12, ya observado en el log):** ver §3.

### C-13 — Dos conteos de awards (109.386 vs 109.101) — PASA

**Recomputación propia** con la lógica exacta de los dos scripts (ver C-05 para la lectura de los 5 awards.csv):
- Ids distintos totales: **109.386** ✓ = `awards_unicos`.
- Ids PYG con `awards.date` en 2010–2026 (lógica de `aplicar_snt_estado_proveedores.py`, que incluye los 9 con valor vacío porque `fnum('')` = 0): **109.101** ✓ = `awards_dedup_pyg_n`.
- Ids USD distintos (año válido, valor no vacío): **262** ✓.
- Ids PYG con año fuera de 2010–2026: **23** ✓.
- **109.101 + 262 + 23 = 109.386 exacto** → diferencia **285 = 262 + 23** ✓. Sin solape USD/PYG; sin ids sin moneda; los 9 con valor vacío son subconjunto de los 109.101 (no se suman aparte) ✓.
- Notas en ambos JSON (`nota_C13_awards_unicos_vs_dedup_pyg`, `nota_C13_awards_dedup_pyg_n`, leídas) y en `estado-snt.md:314` (antes :312) ✓. Ningún conteo se corrigió: ambos eran correctos en su alcance; ahora está declarado por qué difieren ✓.

### C-18 — Valores de proveedor y medianas sin artefacto — PASA

**Recomputación propia** campo a campo:
- Lista de 15 proveedores en `estado-snt-verificacion-proveedores.json` (`proveedores_R_analogo`): **0 discrepancias** contra `estado-snt-valores-proveedores.csv` en los 7 campos comparados (b, R², n, cuota_max, año_cuota_max, total 2022–2026, n_adjudicaciones). CASA BOLLER b −1,187 (R² 0,107) ✓; Lab. Éticos b 0,922 (R² 0,849) ✓; clasificación 7 b<0 / 4 en 0≤b<1 / 0 b≥1 / 4 sin ajuste ✓; R² con ajuste entre 0,002 y 0,849 ✓.
- Medianas sobre las 242 ajustadas (`b_R_n >= 8`): b mediana **−1,052**, b media **−0,686**, R² mediana **0,416** — exactos ✓ (sin el filtro n ≥ 8 salen −0,903 / −0,276 / 0,36 sobre 317 filas con b; el filtro correcto es n ≥ 8, que define las 242 ajustadas).
- Claves nuevas en `estado-snt-verificacion.json` (`R_analogo_b_mediana`, `R_analogo_b_media`, `R_analogo_R2_mediana` + nota, leídas) y citas en `estado-snt.md:195` y `:236` (antes :193 y :234) ✓.

### C-17 — Conteo del dominio C (23 vs 24) — PASA (local)

**Recomputación propia** (conteo de filas, sin `wc -l` del ejecutor sino lectura Python):
- `by_domain/`: A 4, B 446, **C 24**, D 3, E1 4, E2 2, E3 234, F 4 = **721**; ACO-A 18; total 739 = 721 + 18 (prueba externa) ✓. No existe ningún `dominio_G_*.csv` ✓.
- `MASTER_resumen_v5.csv`: 10 filas, suma n = **721**, fila `C,24,24,0.091,0.529,3`, **sin fila G** ✓.
- `dominio_C_real.csv`: filas C_001–C_024, todas con `dominio=C` ✓.
- Nota en `datasets-nuevos-dominios.md:53` leída: resuelve C = 24 con la evidencia y deja pendiente la corrección del repo vía PR ✓. La viñeta `:51` sigue diciendo "12/23 casos con n_eff < 3" porque es una cita de lo que dice `DOMINIOS.md` ("Reproducibilidad (según DOMINIOS.md)") — dejarla intacta es correcto; se alinea sola cuando el PR corrija la cuenta.
- **Repo:** `docs/DOMINIOS.md:68, :70` sigue contando C = 23 ("los 23 casos del corpus", "12/23 casos tienen `n_eff < 3`") — pendiente vía PR, como está anotado. El repo no se tocó ✓.

### C-16 — Historia del código DNIT 392 — PASA (investigación concluyente)

**Verificación local propia** (solo lectura):
- `records.csv` (29.607 filas): comprador **392 = 147 tenders**, comprador **1805 = 0** ✓.
- Por `tender/datePublished` (sin fallback): **2017: 1, 2018: 2, 2019: 9, 2020: 22, 2021: 26, 2022: 34**; **53 sin fecha de publicación ni título**; total 147 ✓ (los 53 sin fecha tienen `compiledRelease/date` = 2022 por compilación, no por publicación — por eso no se cuentan en 2022).
- Títulos mezclados, de 94 con título: **46 con "SET"**, **15 con "DNA/ADUANA"** ✓.
- `parties.csv`: 392 = **147 filas**, todas "Dirección Nacional de Ingresos Tributarios (DNIT)" (tipo "Entidad / Entidades Descentralizadas" en las 60 filas que traen el campo; 87 lo traen vacío — precisión menor, ver §3); 1805 = **1 fila**, "Subsecretaria de Estado de Tributación (SET) / Ministerio de Economía y Finanzas" ✓.
- `pla_bud_budgetBreakdown.csv` (join por `compiledRelease/id`): 331 filas para los 147 tenders de 392; fuentes **(Nivel 12, Entidad 6) MEF = 186** y **(Nivel 23, Entidad 15) DNA = 145** — dos fuentes presupuestarias, la prueba de la fusión ✓.
- MEF API (`mef_pgn_entidad_YYYY.csv`): **2023** → solo **23-15 DNA** (RUC 80029222-7), sin 23-40; **2024/2025/2026** → coexisten 23-15 DNA y **23-40 DNIT** (sin RUC) ✓. La DNIT es entidad presupuestaria nueva desde 2024, no heredera del código 23-15.
- `estado-snt.md` conserva **"HALLAZGO A REVISAR" (1 ocurrencia, ahora en `:148`)**, texto intacto ✓. La propuesta "SERIE FUSIONADA" **NO se aplicó** — correcto, espera decisión de Elán.
- **Verificación web independiente (por mí, `browser.open`, 2026-11-10):**
  - Vouga Abogados, "El Poder Ejecutivo aprueba la creación de la DNIT, por Ley N° 7.143/2023": "El Poder Ejecutivo promulgó y publicó el **04 de agosto de 2023** la Ley N° 7.143/2023…, fusionando a la SET y a la DNA" ✓. La DNIT es "ente nuevo de derecho público, autárquico y autónomo" ✓.
  - Vouga Abogados, "Novedades impositivas – Agosto 2023": Ley 7.143 (04-08-2023); **Decreto N° 82/2023 (18-08-2023)** establece la vigencia; **Decreto N° 83/2023 (18-08-2023)** nombra Director Nacional a Oscar Orué ✓. Sobre la vigencia: "se estableció la vigencia de la Ley de la DNIT **a partir del día siguiente a su publicación en la Gaceta Oficial, que sería el día 22 de agosto de 2023**. No obstante, varias disposiciones de la Ley de la DNIT entrarán en vigor con posterioridad, según el siguiente esquema" ✓ — esto es la base del residual R-3.
  - La fuente enplazo.app quedó descartada por el ejecutor (afirma vigencia 01-05-2023, contradictoria) — correcto descartarla.
- **No re-verificados por mí:** los certificados SICP citados en el log (la URL es un enlace de sesión con `jsessionid`; no la re-abrí). La conclusión NO depende de ellos: la evidencia local (códigos, fuentes presupuestarias, MEF API, ley) la sostiene por sí sola.
- **Residual declarado y correcto:** si el código SICP 392 es nuevo o era el de la DNA reutilizado (falta un snapshot del maestro de entidades del SICP anterior a agosto de 2023 o confirmación de la DNCP). No cambia la corrección.
- **Conclusión:** la serie DNIT 2017–2025 es la unión de dos series predecesoras (SET + DNA) rebautizadas retroactivamente; el b = 7,107 no es deriva de una sola entidad. La hipótesis del inventario ("rebautizo retroactivo del código de un predecesor (SET)") queda precisada y superada: no es el código de la SET (ese es el 1805) ni de una sola entidad — es la unión de ambos predecesores bajo el comprador único 392.

---

## 3. Residuales (BAJA — ninguno bloquea, ninguno es fallo de lo aplicado)

### R-1 — Fila ESSAP: R de display no cuadran con el CSV (preexistente, fuera del alcance de C-12)

Verificación propia de la tabla completa de casos notables (`estado-snt.md:243-257`, 15 filas) contra `estado-snt-valores.csv` (R primero/año, R último/año, b, R², n, b sin 2023–2024, b adjudicado): **14/15 filas exactas; solo ESSAP falla**, y solo en los R de display (los b de C-12 están bien):
- Md: `0.0 (2018) → 0.0128`. CSV: `0.0002 (2017) → 0.0129`.
- Recomputado por mí: R_último = 318.840.660.042 / (24.979.571.039.572 − 318.840.660.042) = **0,012929** → 0,0129 (CSV); R_primero 2017 = 920.505.037 / (5.456.687.890.069 − 920.505.037) = **0,000169** → 0,0002 (CSV).
- El 0,0128 es exactamente el R_último de INC (fila vecina, `:254`) — parece error de copia de la fila vecina. Solo display: no cambia b (5,286), ni b_sin (5,528), ni b_adj (2,56), ni ninguna conclusión.
- **Corrección propuesta (SIN aplicar):** cambiar la fila ESSAP a `0.0002 (2017) → 0.0129` en la próxima pasada. El log ya lo había observado y dejado fuera del alcance de C-12; esta verificación lo confirma y lo eleva a residual con la corrección propuesta.

### R-2 — Precisión del log: "0 menciones" era grep con distinción de mayúsculas

El log (sección Estado) dice: en `estado-snt.md` hay "0 menciones de 'ruptura', 'fractura' o 'Muro' (verificado por `grep -c` = 0, antes y después de editar)". Con **grep insensible a mayúsculas** hay **1 por archivo, preexistentes y en otro sentido**:
- `estado-snt.md:65` (ahora; :63 antes de C-08): "**Ruptura de régimen en 2025:** … 73.26% vacío en 2025…" — tabla de calidad del dato `dateSigned`, sentido de quiebre de régimen estadístico.
- `finanzas-mundo-snt.md:220` (ahora; :218 antes de C-01): "El cruce de banda fecha la **ruptura estructural** de la serie propia" — quiebre estructural de una serie.
- **Ninguna la introdujeron las correcciones** (ambas son texto previo, fuera de las líneas tocadas) y ninguna confunde ruptura con modos/eventos/trayectorias. La frase correcta es **"0 menciones NUEVAS"**.
- **Corrección propuesta (SIN aplicar):** corregir la frase del log a "0 menciones nuevas de ruptura/fractura/Muro/modos (las 2 existentes son preexistentes y en otro sentido)".

### R-3 — Precisión de la propuesta C-16 (NO aplicada): la vigencia del 01-01-2024

El texto propuesto para `estado-snt.md:148` dice: "vigencia por Decreto N° 82/2023, con efectos desde el 01-01-2024". Verificado por mí en Vouga (ver C-16): la **vigencia general** de la Ley 7143 es el día siguiente a su publicación en Gaceta (**22-08-2023**); el 01-01-2024 es la fecha de las disposiciones del **Art. 2 del Decreto 82** (las presupuestarias, que son las que importan para que la entidad 23-40 exista desde 2024). La frase, tal como está, se lee como si toda la ley entrara en vigor el 01-01-2024.
- **Corrección propuesta (SIN aplicar, para cuando Elán decida aplicar la propuesta):** "vigencia general desde el 22-08-2023 (Decreto N° 82/2023); las disposiciones presupuestarias (Art. 2) con efectos desde el 01-01-2024 — por eso la entidad presupuestaria 23-40 existe desde 2024". El 2024 es correcto para la serie; solo la frase debe precisarlo.

### R-4 — Citas de línea del log desactualizadas por los desplazamientos (nota, no error)

- La inserción de C-08 (párrafo en `estado-snt.md:90-91`) desplazó +2 todas las líneas de Estado por debajo de :88: el asterisco DNIT :144 → :146; la cita de bandas :193 → :195; la de medianas :232 → :234.
- La inserción paralela de la NOTA C-01 (`:30` en ambos md, trabajo del llenado, ~20:29 CST) desplazó +2 más: asterisco DNIT :146 → **:148**; Finanzas :169 → :171, :179 → :181, :254 → :256; Estado :59 → :61, :82 → :84, :193 → :195, :232 → :236.
- Las citas del log eran correctas al momento de escribirse. **Este reporte cita las líneas actuales** (verificadas por grep en el momento de escribir). La nota `nota_C18_R_analogo_medianas` del JSON cita ":232" (línea pre-desplazamiento; actual :236) — mismo fenómeno, sin impacto en el contenido.
- Precisión menor en el log de C-16: en `parties.csv`, 392 "figura como 'Entidad, Entidades Descentralizadas'" solo en las 60 filas que traen el campo (87 lo traen vacío). No cambia la conclusión.

---

## 4. Taxonomía — chequeo completo (advertencia de Elán ~20:19)

**Regla ley aplicada:** luz = energía cinética liberada (ASI la crea, nunca al revés); hub = distribuye activamente entre TODOS sus nodos; puente = mismo nivel + comunicación DE INICIO + enlace efímero; fractura = forma VISIBLE del decaimiento dentro de la taxonomía ACO-A, no desenlace aparte; ruptura = cruzar el Muro de los 5 Eventos (positivo o negativo, conserva la comunicación), distinta de Ruptura Cinética (destruye enlaces) y de Ruptura asintótica (exclusiva del Nodo Atómico); los 5 modos de decaimiento del ACO-A (Regulado, Craquelado, Caída-a-piso, Acantilado, Barrido) son CÓMO procede el decaimiento, no son la ruptura; modos no son eventos ni trayectorias del Muro.

**Resultado:**
- **Ninguna de las 14 correcciones redefine un término ley ni introduce un término que Elán nunca acordó.** Las correcciones son numéricas y de redacción de conteos/denominadores; donde tocan texto taxonómico, lo dejan como estaba.
- **Ninguna mezcla ruptura con formas de decaimiento del ACO-A, ni modos con eventos/trayectorias del Muro.** Las 2 menciones de "ruptura" en los archivos editados son preexistentes y en otro sentido (R-2); no se tocó ninguna. No hay ninguna mención nueva de "fractura", "Muro" o "modos" en los archivos editados, salvo la advertencia 20:19 citada textualmente en las NOTAS C-01 paralelas (`:30` en ambos md), que la enuncia correctamente.
- La señal (5) de C-08 queda como "cruce de banda" (bandas Roche de Estado), sin reetiquetar como ruptura ni evento del Muro ✓.
- La banda b ≥ 1 se deja exactamente como estaba ("banda descriptiva, sin clasificar; NUNCA prueba de superlinealidad"), consistente con TEORIA §(a) ✓.
- **Observación (fuera del alcance de las 14, trabajo paralelo C-01):** `estado-snt.md:28` sigue llevando la etiqueta "(definición de Elán)" en la fila Puente (el funcionario). La NOTA C-01 (`:30`, trabajo paralelo) ya registra que esa etiqueta es engañosa y remite la tensión a D-04 (decisión de Elán). La etiqueta en sí no se retiró. No es fallo de las correcciones numéricas; queda anotado para el llenado.

---

## 5. Alcance — repo, espacio, archivos tocados

- **Repo intacto:** `~/workspace/snt-repo/` HEAD **5262487** (`526248704d238886837a0d7a1b806c927f33a308`, "docs: comentarios de Mole, auditoria de la rama v3 (#107)", 2026-11-09 17:50:29 -0600); `git log` sin commits nuevos; `git status --porcelain` solo `?? logs/` (directorio sin versionar, preexistente por la regla §H de logs — no es de este trabajo). `docs/DOMINIOS.md` sigue en C = 23, sin tocar (pendiente vía PR, C-17).
- **Espacio SNT no tocado:** el trabajo auditado no hizo ninguna operación de artefacto/espacio; todos sus cambios son archivos locales en `~/workspace/snt-taxonomia/`.
- **Archivos tocados por el trabajo auditado (7, solo locales):** `finanzas-mundo-snt.md`, `finanzas-mundo-snt-verificacion.json`, `banco-mundial-decaimiento-paises.md`, `estado-snt.md`, `estado-snt-verificacion.json`, `estado-snt-verificacion-proveedores.json`, `datasets-nuevos-dominios.md`. Ningún otro archivo de datos fue modificado por este trabajo (los CSV/JSON fuente solo se leyeron; `finanzas-mundo-snt-valores.csv` no se reescribió).
- **Barrido de mtimes** (`~/workspace/snt-taxonomia/`, ventana 2026-11-10 20:11–20:31 CST): exactamente 20 archivos modificados — los 7 anteriores + los artefactos de auditoría y logs (inventario, 3 fragmentos, log unificado, script de verificación, lista de nombres) + el trabajo paralelo del llenado C-01/C-14/C-15 (llenada 175 líneas, glosario, `taxonomia-721-casos.md`, `taxonomia-por-dominio.md`, notas C-01 en ambos md) + las 2 auditorías (Auditor Interno, checklist). Nada más.
- **Interacción con el trabajo paralelo:** el llenado C-01/C-14/C-15 (chat de entropía, ~20:55) insertó la NOTA C-01 en `finanzas-mundo-snt.md:30` y `estado-snt.md:30` DURANTE esta verificación (mtimes 02:29:31 UTC = 20:29 CST), desplazando +2 las líneas de ambos md. Esta verificación re-verificó las notas numéricas en sus líneas actuales después del desplazamiento. El contenido de la NOTA C-01 es correcto contra las definiciones ley (ver §4). El llenado en sí (C-01/C-14/C-15) NO es objeto de esta verificación; el Auditor Interno lo está revisando por separado.
- **Sin commits, sin pushes, sin subidas a GitHub, sin material nuevo pedido a Elán.** ✓

---

## 6. Pendientes que quedan (fuera de esta verificación)

1. **Decisión de Elán sobre C-16:** aplicar "SERIE FUSIONADA" en vez de "HALLAZGO A REVISAR" (ahora en `estado-snt.md:148`), con la precisión de R-3 en la frase de vigencia.
2. **R-1:** corregir la fila ESSAP a `0.0002 (2017) → 0.0129` en la próxima pasada.
3. **R-2:** corregir la frase del log a "0 menciones NUEVAS".
4. **C-17 en el repo:** PR de `docs/DOMINIOS.md` 23 → 24.
5. **C-01/C-14/C-15:** llenado terminado en paralelo (~20:55); lo revisa el Auditor Interno por separado.
6. Las 9 N-V3, D-1/D-2/D-4/D-5, CITATION.cff y CHANGELOG 2.7.5.1 siguen fuera de alcance (repo, rama → PR).

---

## 7. Método y reproducibilidad de esta verificación

- Scripts propios (código nuevo, no el del ejecutor): `/tmp/dv_finanzas.py` (b_deriva 14, b_R 143/150, C-03, C-10, C-11), `/tmp/dv_estado.py` (C-04, C-07, C-08, C-09, C-12), `/tmp/dv_awards.py` (C-05/C-13, lógica exacta de `aplicar_snt_estado.py`), `/tmp/dv_c18.py` (C-18 campo a campo + medianas), `/tmp/dv_tabla2.py` (tabla de casos notables 15/15). Verificación web: `browser.open` a las dos páginas de Vouga (crawleadas 2026-11-10 17:59 UTC y 2026-11-11 02:33 UTC).
- Comandos de control: `git rev-parse HEAD`, `git log --oneline -3`, `git status --porcelain` (repo); `find -newermt` (barrido de archivos tocados); `grep -in` (taxonomía, insensible a mayúsculas); `grep -c` (conteos de notas y ocurrencias).
- Limitación declarada: los certificados SICP citados en el log de C-16 no se re-abrieron (URL de sesión con `jsessionid`); la conclusión no depende de ellos.
