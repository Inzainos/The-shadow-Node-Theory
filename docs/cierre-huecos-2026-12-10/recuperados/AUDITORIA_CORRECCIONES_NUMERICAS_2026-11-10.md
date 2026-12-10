# Auditoría — 14 correcciones numéricas SNT (C-02–C-13, C-18, C-17 local, C-16)

**Fecha:** 2026-11-10 ~20:45 CST
**Auditor:** Auditor Interno (chat 7c9689e5)
**Auditado:** `~/workspace/snt-taxonomia/auditoria-terminos/LOG-CORRECCIONES-2026-11-10.md` (493 líneas) + archivos cambiados
**Método:** re-ejecución del script de verificación del subagente (`verif-c02-c03-c10-c11-2026-11-10.py`) + recomputaciones propias independientes desde los CSV crudos y limpios + lectura directa de los md/JSON editados. Nada editado por mí. Nada al repo ni al espacio.
**Veredicto: 14/14 APLICADAS Y VERIFICADAS. 3 residuales nuevos, todos BAJA, ninguno bloquea. C-02 queda CERRADA con la reconciliación de abajo.**

## 1. Reconciliación C-02 — la tensión queda resuelta (CERRADA)

Mi anclaje previo (~20:21) decía: "con el b verificado el grupo b≥1 sería de 3, no de 4 (Mozambique 0,994 < 1)". El reporte de correcciones dice: "el grupo b≥1 sigue en 4 verificado". **Ambos son ciertos: son cantidades distintas.**
- **b_deriva** (b sobre NPL crudo, WDI): COG 1,491 / GNQ 1,076 / NPL 1,12 / MOZ 0,994 → grupo de **3**. Reproducido por mí antes y por el script re-ejecutado ahora (14/14 valores exactos).
- **b_R** (b sobre R_NPL = NPL%/(100−NPL%)): COG 1,597 / GNQ 1,366 / NPL 1,152 / MOZ 1,055 → grupo de **4**. El subagente lo reprodujo **143/143 exactos a 3 decimales** desde la tabla limpia y publicó la lista con su artefacto (`finanzas-mundo-snt-verificacion.json`, `b_R_recomputado`, 143 entradas, 0 fallas). Verificado por mí: COG `b_R=1.597 b_rec=1.597 R2=0.808 n=14/14`, MOZ `b_R=1.055 b_rec=1.055 R2=0.653 n=12/12`, `grep -c "b_R="` = 143.
- La corrección aplicada es la rama fuerte y correcta: no solo corregir la frase, sino publicar el artefacto. `:169` aclara que la 42/42 cubre b_deriva, NO los b_R; `:179` y la nota del JSON registran el contrafactual (grupo de 3 con b_deriva); `:254` añade la viñeta de verificación. **C-02 CERRADA.**

## 2. Verificación por corrección

| # | Estado | Verificado por mí (primera mano) |
|---|---|---|
| C-02 | ✓ APLICADA | Script re-ejecutado: 143 países, 0 discrepancias b_R. JSON `b_R_recomputado` 143/143, 0 fallas. Notas :169/:179/:254 presentes. Grupo 4 (b_R), contrafactual 3 (b_deriva) registrado. |
| C-03 | ✓ APLICADA (rama "explicar") | Script re-ejecutado: 164 con reservas 2024; HKG 2024 = None (último 2023, USD 425,6 mil M); 182 con dato; 18 fuera (lista exacta). Crudo FI.RES.TOTL.CD: 183 ISO3 con valor, **XC incluido con valor** — el 183 incluye el agregado Euro area. Fila HKG §5.1 corregida a 2021 (`banco-mundial-decaimiento-paises.md:171`, nota :180). Nota :75 y JSON `niveles_hub_criterio` presentes. Discrepancias contra el inventario (19→18, 183→182, "HKG único con dato 2024" falso) reportadas honestamente por el subagente y confirmadas por mí. |
| C-04 | ✓ APLICADA | Recomputado del JSON: 2025 comp 23.160.016.873.009 / nc 1.426.952.334.058 / otra 392.601.832.505 / total 24.979.571.039.572 → comp/total **92,72%**, comp/(comp+nc) **94,20%**; rango 2012–2025 comp/(comp+nc) **91,46% (2015) – 98,53% (2012)** exacto; comp/total 91,38%–98,42%. Denominador declarado en :59, :65 y :311. |
| C-05 | ✓ APLICADA | JSON `awards_usd_excluidos_n` = **262** (antes 0), total USD 3.795.254.179.615. Hardcode confirmado en `aplicar_snt_estado.py:437` (`sum(1 for _ in [])`). |
| C-06 | ✓ APLICADA | :193 anclada al sistema de bandas de proveedores (alerta cuota >10%, R>0,111; crisis >25%, R>0,333 — `meta.bandas` verificado); segundo sistema (entidades §7) anotado; la afirmación es verdadera en ambos (máx. 5,81% < 9,09% y < 10%). |
| C-07 | ✓ APLICADA | JSON n **11→10**, fila fantasma `["23-15", "", 0]` eliminada, suma de las 10 filas = **25.486.715.280.171** = total del JSON exacto. Nota :82 explica 23-15 = Aduanas, PGN solo 2023 (coherente con C-16). |
| C-08 | ✓ APLICADA | Lista explícita en :88–89. Recontado del CSV (242 ajustadas, n≥8): **2 con 3, 58 con 2, 108 con 1, 74 con 0** exactos; **5 tokens distintos** (no-competitiva>50% valor 110, oferente unico>50% 88, b>=1 21, ejecucion PGN<70% 8, cruce crisis 3). Señal (5) queda como "cruce de banda" Roche — sin reetiquetar como ruptura ni evento del Muro. |
| C-09 | ✓ APLICADA (matiz, no reclasificación) | CSV: ANDE R 0,0049 (2016) → 0,0566, b 1,621, b_adj **0,813**, cuota 2025 **5,36%**; MSPBS 0,0954 → 0,3833; BNF/DNIT/ESSAP parten de R≈0; b_adj del grupo: BNF 6,607, DNIT 6,738, ESSAP 2,56, AFD 5,832, UNA 4,094, BCP 1,086 — todos ≥1, ANDE el único <1; cuotas de los demás ≤1,51%. Texto :260 verificado. |
| C-10 | ✓ APLICADA | Script re-ejecutado: TCD provisiones 81,13 (2010) → 66,38 (2020), mín. 53,55 (2017); crédito/depósitos 80,21 (2010) → 93,97 (2019), máx. 121,28 (2018). Ambos docs anotados con años y etiquetas (:92 finanzas, :101 decaimiento). |
| C-11 | ✓ APLICADA | Script re-ejecutado: CYM +23,64% (4/4 años, 2017–2020), PRI +15,52% (10/10). Lista :226 pasa de 10 a 12, en orden por valor, con la advertencia n=4 de Caimán. |
| C-12 | ✓ APLICADA + residual A-1 | CSV ESSAP: b_sin 5,528 (R² 0,417, n=7), b_adj 2,56 (R² 0,189, n=8) — ambos existían, eran omisión de transcripción. Fila :249 completada. Residual A-1 abajo. |
| C-13 | ✓ APLICADA | **Recontado por mí desde los 5 awards.csv crudos** (109.498 filas): ids distintos **109.386**; USD **262**; PYG con año 2010–2026 **109.101**; PYG fuera de rango **23**; 262+109.101+23 = 109.386 exacto; sin solape USD/PYG; sin ids sin moneda. Notas en ambos JSON + :312. |
| C-18 | ✓ APLICADA | Medianas recomputadas sobre las 242 ajustadas: b **−1,052**, media **−0,686**, R² **0,416** exactos; lista de 15 proveedores en el JSON (CASA BOLLER b −1,187, R² 0,107, verificado campo a campo contra el CSV); citas :193/:234. |
| C-17 | ✓ APLICADA (local) | `by_domain/`: A4, B446, **C24**, D3, E1 4, E2 2, E3 234, F4 = **721**; sin archivo G; MASTER `C,24`, suma 721, sin fila G. Nota :53 en `datasets-nuevos-dominios.md`. Repo `DOMINIOS.md` sigue en 23 (`:66-70`) — pendiente vía PR, como está anotado. |
| C-16 | ✓ INVESTIGACIÓN CONCLUYENTE | Verificado en lo local + ley (ver §3). Propuesta "SERIE FUSIONADA" **SIN aplicar** — correcto, espera decisión de Elán. `estado-snt.md` conserva "HALLAZGO A REVISAR" (1 ocurrencia, ahora en **:146** por el desplazamiento +2 de C-08; la cita ":144" del log queda desactualizada en 2 líneas). |

## 3. C-16 — verificación de la conclusión

Todo lo local reproducido por mí:
- `records.csv` (29.607 filas): comprador **392 = 147 tenders**, comprador **1805 = 0**. Por año de publicación: 2017:1, 2018:2, 2019:9, 2020:22, 2021:26, 2022:34, 53 sin fecha — exactos al inventario.
- `parties.csv`: 392 = 147 filas, todas "Dirección Nacional de Ingresos Tributarios (DNIT)", tipo Entidad / Entidades Descentralizadas; 1805 = **1 fila**, "Subsecretaria de Estado de Tributación (SET) / Ministerio de Economía y Finanzas".
- `pla_bud_budgetBreakdown.csv`: los 147 tenders de 392 tienen fuentes **(12, 6) MEF = 186 filas y (23, 15) DNA = 145 filas** — dos fuentes presupuestarias, la prueba de la fusión.
- Títulos mezclados: 46 con "SET", 15 con "DNA/ADUANA" (de 94 con título).
- MEF API: 2023 → solo **23-15 DNA** (RUC 80029222-7); 2024/2025/2026 → 23-15 DNA + **23-40 DNIT** (sin RUC). La DNIT es entidad presupuestaria nueva desde 2024.
- Ley verificada por mí en fuentes externas (búsqueda web 2026-11-10): BACN — Ley N° 7143, **promulgación 04-08-2023**; Vouga — "El 04 de agosto de 2023 el Poder Ejecutivo promulgó y publicó la Ley N° 7.143/2023... se creó la DNIT... fusionarla con la Dirección Nacional de Aduanas"; Decreto N° 82/2023, Art. 2: **a partir del 1 de enero de 2024** entran en vigencia los artículos listados.
- **No re-verificado por mí:** los certificados SICP citados (la URL del log es un enlace de sesión con jsessionid; no la re-abrí). La conclusión NO depende de ellos: la evidencia local (códigos, fuentes presupuestarias, MEF API, ley) la sostiene por sí sola.
- Residual declarado y correcto: si el código SICP 392 es nuevo o era el de la DNA reutilizado (falta snapshot SICP pre-ago-2023 o confirmación DNCP).

## 4. Residuales nuevos del auditor (ninguno bloquea)

- **A-1 BAJA — C-12, fila ESSAP `estado-snt.md:249`:** los R de la fila no cuadran con el CSV. Md: `0.0 (2018) → 0.0128`. CSV: `0.0002 (2017) → 0.0129` (recomputado por mí: R_último = 318.840.660.042 / (24.979.571.039.572 − 318.840.660.042) = **0,012929**; R_primero 2017 = 920.505.037 / (5.456.687.890.069 − 920.505.037) = **0,000169**). Las otras 11 filas de la tabla cuadran exactas con el CSV; solo ESSAP falla. El 0,0128 es exactamente el R_último de INC (Industria Nacional del Cemento, :252) — parece error de copia de la fila vecina. Solo display, no cambia b (5,286) ni ninguna conclusión. **Recomendación:** corregir la fila a `0.0002 (2017) → 0.0129` en la próxima pasada.
- **A-2 BAJA — precisión del log (C-08/Estado):** el log dice "0 menciones de ruptura/fractura/Muro en `estado-snt.md`". Con grep insensible a mayúsculas hay **1 por archivo, preexistentes y en otro sentido**: `estado-snt.md:63` "Ruptura de régimen en 2025" (calidad del dato `dateSigned`) y `finanzas-mundo-snt.md:218` "la ruptura estructural de la serie propia". Ninguna la introdujeron las correcciones ni confunde ruptura con modos/eventos. La frase correcta es "0 menciones NUEVAS".
- **A-3 BAJA — precisión de la propuesta C-16:** el texto propuesto dice "vigencia por Decreto N° 82/2023, con efectos desde el 01-01-2024". La vigencia general de la ley es el día siguiente a su publicación en Gaceta (22-08-2023, según Vouga); el 01-01-2024 es la fecha de los artículos del Art. 2 del decreto (los presupuestarios). El 2024 es correcto para la entidad presupuestaria 23-40 — que es lo que importa para la serie — pero la frase debería precisarlo para no leerse como que toda la ley entró en vigor el 01-01-2024.
- **A-4 (nota, no error):** las citas de línea del log para Estado quedaron desplazadas +2 tras la inserción de C-08 (:144 → :146 para el asterisco DNIT; :191 → :193, etc.). Las citas de Finanzas no se desplazaron. En el próximo reporte, citar las líneas actuales.

## 5. Alcance y taxonomía

- **Repo intacto:** HEAD `5262487`, `git status` solo `?? logs/` (sin cambios a archivos versionados). Espacio no tocado (declarado; no re-verificado en vivo por mí).
- **Taxonomía:** ninguna corrección redefine términos. La señal (5) de C-08 quedó como "cruce de banda" Roche, sin reetiquetar. Las 2 menciones de "ruptura" en los md son preexistentes y en otro sentido (ver A-2). C-01/C-14/C-15 no las tocó este trabajo (esperan el llenado con la lista de nombres, ya entregada y corregida por entropía, 293 líneas).
- **Fragmentos:** el log unificado contiene los 3 fragmentos literales (LOG-FRAG-FINANZAS 259 líneas, LOG-FRAG-ESTADO 89, LOG-FRAG-C16-C17 125; verificados los primeros 500 caracteres de cada uno dentro del unificado).
- **Doble verificación (orden de Elán ~20:27):** hay un subagente nuevo de doble verificación en curso (reporte en `VERIFICACION-DOBLE-2026-11-10.md`, aún no existe al cierre de esta auditoría). Esta auditoría es independiente de él; cuando su reporte llegue, lo cruzo con este veredicto.

## 7. Adenda — cruce con la doble verificación (2026-11-10 ~21:05)

- **La doble verificación llegó al mismo veredicto por vía independiente:** `VERIFICACION-DOBLE-2026-11-10.md` (251 líneas, ~20:35), recomputación con código nuevo (no re-ejecutó el script del ejecutor): **14/14 PASA**. Sus residuales R-1–R-4 coinciden con mis A-1–A-4 (ESSAP; "0 menciones NUEVAS"; vigencia 22-08-2023; líneas desplazadas). **Cruce hecho: los dos veredictos convergen, sin discrepancias.**
- **Detalle nuevo que la doble verificación aporta a C-02:** su recomputación con n≥5 da 150 países; los 7 que el JSON no trae (BRB, COD, CUW, ETH, LIE, SOM, SXM) tienen n=5–7 y quedan fuera por la convención documentada "n ≥ 8 para reportar" — 150−7 = 143. Refuerza el cierre de C-02.
- **Corrección de línea:** el asterisco DNIT "HALLAZGO A REVISAR" estaba en `:146` cuando lo verifiqué (~20:45); la inserción paralela de la NOTA C-01 en `estado-snt.md:30` lo desplazó +2. **Posición actual verificada por grep: `:148`.** Las citas de este informe con líneas de Estado anteriores a la inserción de la nota C-01 llevan +2 desde entonces.

## 6. Pendientes que quedan fuera de esta auditoría

1. **Decisión de Elán sobre C-16:** aplicar "SERIE FUSIONADA" en vez de "HALLAZGO A REVISAR" (ahora en `estado-snt.md:146`), con la precisión de A-3.
2. **A-1:** corregir la fila ESSAP `:249` a los valores del CSV.
3. **C-17 en el repo:** PR de `DOMINIOS.md` 23 → 24.
4. **C-01/C-14/C-15:** llenado de la taxonomía con la lista de nombres (entropía) — lo reviso elemento por elemento cuando llegue.
5. **Cruce con la doble verificación** cuando llegue su reporte.
