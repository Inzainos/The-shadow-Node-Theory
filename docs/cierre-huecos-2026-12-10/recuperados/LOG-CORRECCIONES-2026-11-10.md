# Log de correcciones numéricas y de verificación — auditoría SNT dominios/Paraguay

**Fecha:** 2026-11-10
**Alcance:** correcciones C-02–C-13, C-18, C-08, C-17 local e investigación C-16, del inventario INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md §5.1. Solo archivos locales en ~/workspace/snt-taxonomia/. Nada en ~/workspace/snt-repo/, nada en el espacio SNT, nada commiteado ni subido a GitHub. Base previa: TEORIA_ATRAS_ADELANTE.md leída completa (330 líneas) por los tres agentes; ninguna corrección redefine términos de taxonomía; no se mezcló ruptura con modos/eventos/trayectorias.
**Excluidas:** C-01, C-14, C-15 (taxonomía y glosario — esperan los nombres acordados con Elán).

---

## 1. Finanzas-mundo (C-02, C-03, C-10, C-11)

# Log — Correcciones C-02, C-03, C-10, C-11 (Finanzas-mundo) — 2026-11-10

**Fecha:** 2026-11-10 ~20:20 CST · **Ejecutor:** subagente de correcciones (Mole)
**Especificación:** `auditoria-terminos/INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` §5.1
**Alcance:** solo archivos LOCALES en `~/workspace/snt-taxonomia/`. NO se tocó `~/workspace/snt-repo/`,
el espacio SNT, ningún archivo de Estado (`estado-snt*.md/json`) ni `datasets-nuevos-dominios.md`
(otros agentes trabajan esos archivos en paralelo; sus mtimes recientes no son de este trabajo).
No se commiteó, pusheó ni subió nada a GitHub. Todo en español.
**Base leída antes de escribir:** `TEORIA_ATRAS_ADELANTE.md` COMPLETA (330 líneas, 2026-11-10 ~20:18)
y la advertencia de Elán ~20:19 (no mezclar taxonomía: ruptura ≠ formas de decaimiento ACO-A;
fractura = forma visible del decaimiento; 5 modos ≠ 4 trayectorias del Muro).
**Chequeo TEORIA:** ninguna de las 4 correcciones redefine términos de taxonomía. La banda b ≥ 1 se
deja exactamente como estaba ("banda descriptiva, sin clasificar; NUNCA prueba de superlinealidad"),
consistente con TEORIA §(a). Donde el texto tocado contiene "ruptura", "fractura", "modos" o "Muro"
no se reescribió ni reetiquetó nada. **Ninguna corrección bloqueada por TEORIA.**
**Script de verificación (reutilizable):** `auditoria-terminos/verif-c02-c03-c10-c11-2026-11-10.py`
(misma lógica log-log que `aplicar_snt_finanzas_mundo.py`: R(t)=a·t^b, t = año−2009, valores > 0).

---

## C-02 — Los b_R publicados no tenían artefacto de verificación (la más grave) — APLICADA

### Verificación (antes de escribir)

**Comando:** `python3 /tmp/verif_c02_c03_c10_c11.py` (hoy `auditoria-terminos/verif-c02-c03-c10-c11-2026-11-10.py`),
recomputación independiente desde `datasets-nuevos-dominios/finanzas/banco-mundial-finanzas-limpio.csv`.

**Salida (extracto):**
```
=== C-02a: b_deriva del JSON vs recomputacion propia (log-log NPL crudo) ===
  COG morosidad_pct: b_rec=1.491 R2_rec=0.819 n=14
  COG morosidad_gfdd_pct: b_rec=1.516 R2_rec=0.779 n=11
  GNQ morosidad_pct: b_rec=1.076 R2_rec=0.871 n=14
  GNQ morosidad_gfdd_pct: b_rec=1.089 R2_rec=0.857 n=10
  TCD morosidad_pct: b_rec=0.623 R2_rec=0.765 n=14
  TCD morosidad_gfdd_pct: b_rec=0.563 R2_rec=0.688 n=11
  NPL morosidad_pct: b_rec=1.12 R2_rec=0.414 n=9
  MOZ morosidad_pct: b_rec=0.994 R2_rec=0.661 n=12
  BGD morosidad_pct: b_rec=0.639 R2_rec=0.615 n=14
  KEN morosidad_pct: b_rec=0.462 R2_rec=0.772 n=15
  KEN morosidad_gfdd_pct: b_rec=0.439 R2_rec=0.547 n=11
  UKR morosidad_pct: b_rec=0.454 R2_rec=0.617 n=15
  UKR morosidad_gfdd_pct: b_rec=0.611 R2_rec=0.673 n=11
  DZA morosidad_pct: b_rec=0.116 R2_rec=0.112 n=15
=== C-02b: b_R recomputado desde R_NPL (tabla limpia) vs b_R_analogo del CSV, 143 paises ===
  paises comparados: 143 ; discrepancias b_R: 0
  b_R>=1 segun CSV: [('COG', '1.597'), ('GNQ', '1.366'), ('MOZ', '1.055'), ('NPL', '1.152')]
  b_deriva (WDI) de esos 4: [('COG', '1.491'), ('GNQ', '1.076'), ('NPL', '1.12'), ('MOZ', '0.994')]
  ¿JSON contiene lista b_R por pais?  False
```
**Conclusión:** la recomputación COINCIDE con el inventario en los 14 valores de b_deriva y en los
9 b_R citados. El JSON no contenía lista de b_R (confirmado). Los b_R del CSV se reproducen
143/143 exactos a 3 decimales, así que se aplica la rama fuerte de la corrección: publicar la
lista de b_R con su artefacto de verificación (no solo corregir la frase).

### Cambios

**1. Archivo:** `finanzas-mundo-snt-verificacion.json` — claves nuevas al final (difusión puramente
aditiva: `diff` antes/después = 610 líneas añadidas, 0 eliminadas salvo la coma de cierre).
- `b_R_recomputado`: `n_verificados: 143`, `n_fallas: 0`, `fallas: []`, `ok_detalle`: 143 entradas
  `[ISO3, "b_R=… b_rec=… R2=… R2_rec=… n=…/…"]`, más `nota` que declara el alcance (la 42/42 cubre
  b_deriva, no b_R) y el contrafactual (con b_deriva el grupo b ≥ 1 sería de 3, MOZ 0,994 < 1).
- `niveles_hub_criterio`: ver C-03.

**2. Archivo:** `finanzas-mundo-snt.md`, **línea 169** (§6, párrafo de definición).
- Antes: `…**b_deriva del CSV de métricas** (sobre el indicador crudo) se reutiliza tras verificación por recomputación: **42/42 coinciden exactos** (23 de morosidad WDI + 19 de morosidad GFDD, a 3 decimales).`
- Después: mismo texto + ` [Corrección 2026-11-10 — C-02: esa verificación 42/42 cubre el b sobre NPL crudo (b_deriva), NO los b_R publicados en fichas y tablas. Los b_R tienen su propio artefacto de verificación desde esta fecha: recomputación independiente 143/143 exactos a 3 decimales en \`finanzas-mundo-snt-verificacion.json\` (\`b_R_recomputado\`).]`

**3. Archivo:** `finanzas-mundo-snt.md`, **línea 179** (§6, "Los 4 de la banda b ≥ 1").
- Antes: `…La banda b ≥ 1 no clasifica: no dice superlinealidad, dice "aquí la deriva es la más rápida del dominio, mírala aparte".`
- Después: mismo texto + ` [Corrección 2026-11-10 — C-02: con b_deriva (morosidad WDI) el grupo b ≥ 1 sería de 3, no de 4 — Mozambique 0,994 < 1 (Congo 1,491; Guinea Ecuatorial 1,076; Nepal 1,12). El grupo de 4 es el de b_R, ahora verificado 143/143.]`
- No se recontó el grupo publicado: sigue siendo de 4 porque es el grupo de b_R, ahora verificado.
  El "3" queda registrado como contrafactual con b_deriva, no como cambio del resultado.

**4. Archivo:** `finanzas-mundo-snt.md`, **línea 254** (§10, viñeta nueva tras la de b_deriva).
- Después: `- **b_R verificada por recomputación (corrección C-02, 2026-11-10):** 143/143 coinciden exactos a 3 decimales (b_R y R², mismo n), recomputadas desde la tabla limpia con la misma fórmula (R_NPL = NPL%/(100−NPL%), log-log, t = año − 2009). Detalle en \`finanzas-mundo-snt-verificacion.json\` (\`b_R_recomputado\`).`
- La viñeta de b_deriva 42/42 (línea 253) no se tocó: es correcta en su alcance.

**Verificación posterior:** `python3 -c "import json; …"` → `JSON válido OK; claves: 24`; `grep -c "b_R=" finanzas-mundo-snt-verificacion.json` → `143`.

---

## C-03 — Hong Kong fuera de los niveles de hub — APLICADA (rama "explicar por qué queda fuera")

### Verificación (antes de escribir)

**Comando:** mismo script de verificación (bloque C-03) + comprobaciones directas posteriores.

**Salida:**
```
=== C-03: Hong Kong y niveles ===
  paises con reservas 2024 en tabla limpia: 164 ; total 2024: 14.867 billones USD
  HKG 2024 en tabla limpia: None ; cuota: 0.00%
  JSON niveles: N0=1 N1=6 N2=14 N3=143 ; suma=164
  HKG en niveles JSON: False
  paises con algun dato de reservas (cualquier anio): 182
  fuera de niveles: 18 -> ['AFG', 'BDI', 'COD', 'CUB', 'ERI', 'FSM', 'HKG', 'IRN', 'MMR', 'MRT', 'MWI', 'SDN', 'SOM', 'SYR', 'TKM', 'TZA', 'VEN', 'YEM']
    HKG: ultimo anio con reservas=2023 ; reservas 2024=None ; cuota2024=None ; cuota JSON metricas=3.34
  HKG fila metricas: reservas_ultimo=496867134129.408 anio=2021.0 cuota2024=3.34 cagr=
  HKG 2023 cuota vs total 2024: 2.862%
  HKG 2021 cuota vs total 2024: 3.342%
  §5.1 tabla: ¿cuales de los 12 tienen valor 2024 en limpio?
    CHN/JPN/USA/CHE/IND/RUS/SAU/KOR/SGP/DEU/BRA: 2024=SI ; HKG: 2024=NO
  HKG filas con reservas en tabla limpia: … 2020 491775722027.416; 2021 496867134129.408; 2022 424029810371.015; 2023 425554111033.182; 2024 (fila vacía)
  HK filas en CSV crudo FI.RES.TOTL.CD: 2021 496867134129.408; 2022 424029810371.015; 2023 425554111033.182; (sin fila 2024)
```

**Discrepancia con el inventario (reportada, no escrita en los docs):** el inventario dice
"19 países fuera de niveles" y "183 con dato de reservas", y "Hong Kong es el único con dato 2024
y cuota >3% entre ellos". Mi recomputación NO coincide en esos tres puntos:
- HKG **no tiene dato 2024** en la tabla limpia ni en el CSV crudo (último valor 2023, USD 425,6 mil M).
  El valor USD 496,9 mil M / 3,34% es de **2021** (coincide con `reservas_ultimo` 2021 del CSV de
  métricas y con el valor 2021 de la tabla limpia). Por eso la rama "añadir Hong Kong a N1" queda
  descartada por la evidencia: sin valor 2024 no hay cuota 2024 que meter en N1, y ni siquiera con
  su último valor (2023, 2,86% frente al total 2024, comparación de años mixtos) alcanzaría el
  corte N1 del 3%.
- Fuera de niveles son **18**, no 19; con dato de reservas en la tabla limpia son **182**, no 183.
  El "183" de la tabla de cobertura (§2 del decaimiento) cuenta el CSV crudo `FI.RES.TOTL.CD.csv`,
  que incluye **XC = Euro area** (un agregado, no un país; verificado por nombre: el único nombre
  del crudo ausente en la tabla limpia es "Euro area"). La tabla limpia separa los agregados en su
  propio archivo, como dice el propio documento base (§0). 182 − 164 = 18.
- La tabla §5.1 del decaimiento ("Por nivel de reservas (2024)") presenta la fila HKG como si
  fuera 2024; ese es un error de año en esa fila (los otros 11 sí tienen valor 2024, verificado).

**Decisión aplicada:** rama "explicar por qué queda fuera" + declarar el criterio + corregir el año
de la fila HKG en el documento base. No se inventó ninguna cifra; todas salen de la tabla limpia
o del CSV crudo.

### Cambios

**1. Archivo:** `finanzas-mundo-snt.md`, **línea 75** (§4, nota nueva tras el párrafo "Los 6 primeros…").
- Después: `**[Corrección 2026-11-10 — C-03]** Los niveles cubren solo los 164 países con valor de reservas en 2024. Quedan fuera 18 países con dato de reservas en otros años pero sin valor 2024: AFG, BDI, COD, CUB, ERI, FSM, HKG, IRN, MMR, MRT, MWI, SDN, SOM, SYR, TKM, TZA, VEN, YEM. Hong Kong (HKG) no entra en N1 porque no tiene valor 2024 en la tabla limpia (último valor 2023: USD 425,6 mil M, cuota 2,86% frente al total mundial 2024 — comparación de años mixtos, bajo el corte N1 del 3%); el valor USD 496,9 mil M / 3,34% es de 2021, no de 2024 (ver la corrección en \`banco-mundial-decaimiento-paises.md:171\`). Detalle en \`finanzas-mundo-snt-verificacion.json\` (\`niveles_hub_criterio\`).`
- La tabla de niveles (N1 = 6) no cambia: Hong Kong no se añade.

**2. Archivo:** `finanzas-mundo-snt-verificacion.json` — clave nueva `niveles_hub_criterio` (ver C-02):
criterio, `fuera_de_niveles_sin_valor_2024` (18 ISO3), `fuera_de_niveles_n: 18`, `nota_hong_kong`,
`nota_conteo_183` (XC = Euro area).

**3. Archivo:** `banco-mundial-decaimiento-paises.md`, **línea 171** (§5.1, fila HKG).
- Antes: `| Hong Kong SAR, China (HKG) | USD 496.9 mil M | 3.34% | sin dato 2010 | 2.30% del PIB |`
- Después: `| Hong Kong SAR, China (HKG) | USD 496.9 mil M (2021, sin dato 2024) | 3.34% (2021) | sin dato 2010 | 2.30% del PIB |`

**4. Archivo:** `banco-mundial-decaimiento-paises.md`, **línea 180** (§5.1, nota nueva tras el párrafo
"China tiene el 23.25%…").
- Después: `**[Corrección 2026-11-10 — C-03]** La fila de Hong Kong en la tabla §5.1 muestra su valor de 2021, no de 2024: HKG no tiene valor de reservas en 2024 en la tabla limpia ni en el CSV crudo (último valor 2023: USD 425,6 mil M, cuota 2,86% frente al total mundial 2024 — comparación de años mixtos). Por eso no entra en los niveles de hub de Finanzas-mundo, que son por cuota 2024. Los otros 11 países de la tabla sí tienen valor 2024.`

---

## C-10 — Chad, dos valores distintos para el mismo indicador — APLICADA (reconciliada)

### Verificación (antes de escribir)

**Comando:** mismo script de verificación (bloque C-10), serie GFDD de TCD desde la tabla limpia.

**Salida:**
```
=== C-10: Chad provisiones y credito/depositos (tabla limpia, GFDD) ===
  TCD provisiones: serie 2010-ultimo: [(2010, 81.13), (2011, 88.96), (2012, 64.48), (2013, 65.33), (2014, 68.34), (2015, 58.86), (2016, 56.36), (2017, 53.55), (2018, 56.53), (2019, 64.55), (2020, 66.38)]
    primero(2010)=81.132 ; ultimo=(2020, 66.378) ; valor 2018=56.526 ; valor 2021=None
    metricas CSV: provisiones primero=81.132 ultimo=66.378 ultimo_anio=2020.0 pendiente=-2.0981 r2=0.419
  TCD credito/depositos: serie 2010-ultimo: [(2010, 80.21), (2011, 82.5), (2012, 95.18), (2013, 95.81), (2014, 99.17), (2015, 98.61), (2016, 105.78), (2017, 112.09), (2018, 121.28), (2019, 93.97)]
    ultimo=(2019, 93.968) ; max ventana=121.279 (2018) ; valor 2020=None ; valor 2021=None
    metricas CSV: credito/depositos primero=80.21 ultimo=93.968 ultimo_anio=2019.0 pendiente=3.0862 r2=0.567
```
**Conclusión:** ambos documentos tenían razón en los números, pero describían cosas distintas sin
decirlo. Finanzas :90 da primero→último: provisiones 81,13% (2010) → 66,38% (2020); crédito/depósitos
80,21% (2010) → 93,97% (2019) = 94%. El decaimiento :101 da, para provisiones, el rango
mínimo–último (53,55% en 2017 → 66,38% en 2020) y, para crédito/depósitos, el **máximo** de la
ventana (121,28% en 2018), no el valor final. Reconciliación: 94% = último dato (2019);
121% = máximo (2018). Ningún valor se cambia; se añaden años y etiquetas.

### Cambios

**1. Archivo:** `finanzas-mundo-snt.md`, **línea 92** (ficha Chad).
- Antes: `provisiones 81% → 66%; crédito/depósitos 80% → 94%.`
- Después: `provisiones 81% (2010) → 66% (2020, último dato; mínimo 53,5% en 2017); crédito/depósitos 80% (2010) → 94% (2019, último dato; máximo 121% en 2018). [Corrección 2026-11-10 — C-10: se añaden los años; el 94% es el último dato y el 121% es el máximo de 2018, no el valor final.]`

**2. Archivo:** `banco-mundial-decaimiento-paises.md`, **línea 101** (§3.1, lectura Chad).
- Antes: `provisiones 81% → 53–66%, crédito/depósitos 80% → 121% (2018).`
- Después: `provisiones 81% → 53–66% (rango: mínimo 53,5% en 2017, último 66,4% en 2020), crédito/depósitos 80% → 121% (2018, máximo en ventana; último 94% en 2019). [Corrección 2026-11-10 — C-10: el 121% es el máximo, no el valor final; el 53–66% es rango mínimo–último, no primero→último.]`

---

## C-11 — La lista de superávit omite dos países del documento base — APLICADA

### Verificación (antes de escribir)

**Comando:** mismo script de verificación (bloque C-11): métricas CSV + series de balanza en la tabla limpia.

**Salida:**
```
=== C-11: superavit comercial 2015-2024 ===
  LUX: balanza_media=32.45 anios_superavit=10 n=10
  SGP: balanza_media=31.92 anios_superavit=10 n=10
  MAC: balanza_media=31.68 anios_superavit=8 n=10
  GAB: balanza_media=30.02 anios_superavit=10 n=10
  IRL: balanza_media=28.54 anios_superavit=10 n=10
  BMU: balanza_media=25.71 anios_superavit=10 n=10
  SMR: balanza_media=25.25 anios_superavit=9 n=9
  CYM: balanza_media=23.64 anios_superavit=4 n=4
  ARE: balanza_media=20.77 anios_superavit=9 n=9
  QAT: balanza_media=18.1 anios_superavit=8 n=8
  MLT: balanza_media=16.27 anios_superavit=10 n=10
  PRI: balanza_media=15.52 anios_superavit=10 n=10
  top 14 por balanza media: [('LUX', 32.45, '10'), …, ('CYM', 23.64, '4'), …, ('PRI', 15.52, '10'), ('VEN', 15.44, '9'), ('GNQ', 13.47, '10')]
  CYM balanza 2015-2024 en tabla limpia: 2017 30.607, 2018 26.059, 2019 24.104, 2020 13.794 (solo 4 años con dato; media 23.64)
  PRI balanza 2015-2024 en tabla limpia: 10 valores 2015–2024, todos positivos; media 15.52
```
**Conclusión:** la omisión se confirma (Finanzas §8 lista 10; decaimiento §5.3 lista 12). No hay
criterio declarado en ningún documento que excluya a Puerto Rico (10/10 años, n=10). Islas Caimán
tiene media 23,64% pero sobre solo 4 años con dato (2017–2020, todos superavitarios); un filtro
"n ≥ 8 años con dato" la excluiría, pero ese filtro no se enuncia en ningún archivo y tampoco
excluiría a PRI. Se aplica la rama "añadir los dos países", con la advertencia de n=4 anotada
junto a Caimán para no sobrestimar su "persistencia".

### Cambios

**1. Archivo:** `finanzas-mundo-snt.md`, **línea 226** (§8, Eje 1).
- Antes: `…San Marino +25.25% (9/10), Emiratos Árabes Unidos +20.77% (9/10), Qatar +18.10% (8/10), Malta +16.27% (10/10).`
- Después: `…San Marino +25.25% (9/10), Islas Caimán +23.64% (4/4 años con dato, 2017–2020), Emiratos Árabes Unidos +20.77% (9/10), Qatar +18.10% (8/10), Malta +16.27% (10/10), Puerto Rico +15.52% (10/10). [Corrección 2026-11-10 — C-11: se añaden Islas Caimán y Puerto Rico, presentes en \`banco-mundial-decaimiento-paises.md\` §5.3; la lista pasa de 10 a 12.]`
- Orden por valor respetado (Caimán entre San Marino 25,25 y EAU 20,77; Puerto Rico tras Malta 16,27).
  El resto de la frase ("La lista mezcla centros financieros…") no se tocó: sigue siendo válida.

---

## Resumen de estado

| Corrección | Estado | Resultado |
|---|---|---|
| C-02 | APLICADA | b_R publicados ahora con artefacto: `b_R_recomputado` 143/143, 0 fallas, en el JSON. Frase :169 aclarada (42/42 = b_deriva, no b_R). Grupo b ≥ 1 sigue en 4 (b_R verificado); contrafactual con b_deriva = 3 (MOZ 0,994) registrado en :179 y en la nota del JSON. |
| C-03 | APLICADA (rama "explicar") | HKG NO añadido a N1: sin valor 2024 (último 2023, 2,86% mixto). Criterio declarado (164 con valor 2024; 18 fuera, listados) en md :75 y JSON `niveles_hub_criterio`. Fila HKG §5.1 corregida a 2021 (:171, :180). |
| C-10 | APLICADA | Reconciliado: 94% = último dato (2019), 121% = máximo (2018); provisiones 53–66% = rango mínimo–último. Años y etiquetas en ambos docs (:92 finanzas, :101 decaimiento). |
| C-11 | APLICADA | Lista de superávit en Finanzas pasa de 10 a 12 (Caimán +23,64% con advertencia n=4; Puerto Rico +15,52% 10/10). |
| Bloqueadas por decisión de Elán | NINGUNA | Las 4 eran corregibles sin decisión (documentación + verificación). |
| Bloqueadas por TEORIA | NINGUNA | Verificado contra TEORIA_ATRAS_ADELANTE.md completa; ningún término de taxonomía reescrito ni reetiquetado. |

### Discrepancias con el inventario (para el coordinador, no escritas en los docs)

1. **C-03 — conteos 19/183:** el inventario dice 19 fuera de niveles y 183 con dato de reservas.
   Verificado: 18 fuera y 182 países con dato en la tabla limpia. El 183 del CSV crudo incluye
   XC = Euro area (agregado, no país). Los docs corregidos usan 18/182.
2. **C-03 — "Hong Kong es el único con dato 2024 y cuota >3%":** falso. HKG no tiene dato 2024;
   el 496,9 mil M / 3,34% es de 2021. Por eso no se añadió a N1 (la rama "añadir" del inventario
   queda descartada por la evidencia) y se aplicó la rama "explicar por qué queda fuera".
3. **C-02:** sin discrepancia — los 14 b_deriva y los 9 b_R del inventario se reprodujeron exactos.

### Archivos tocados (solo estos 3 + este log + script de verificación)

- `finanzas-mundo-snt.md` (líneas 75, 92, 169, 179, 226, 254)
- `finanzas-mundo-snt-verificacion.json` (claves nuevas `b_R_recomputado`, `niveles_hub_criterio`; resto intacto)
- `banco-mundial-decaimiento-paises.md` (líneas 101, 171, 180)
- `auditoria-terminos/LOG-FRAG-FINANZAS-2026-11-10.md` (este archivo)
- `auditoria-terminos/verif-c02-c03-c10-c11-2026-11-10.py` (script de verificación)

### Archivos NO tocados (verificado)

- `~/workspace/snt-repo/` (nada), espacio SNT (nada), `estado-snt*.md/json` (nada),
  `datasets-nuevos-dominios.md` (nada), `finanzas-mundo-snt-valores.csv` (solo lectura: la
  recomputación lo confirma 143/143, no se reescribió).

---

## 2. Estado (C-04–C-09, C-12, C-13, C-18)

# Log — correcciones C-04, C-05, C-06, C-07, C-08, C-09, C-12, C-13, C-18 (Estado)

**Fecha:** 2026-11-10 · **Ámbito:** solo archivos LOCALES en `~/workspace/snt-taxonomia/`. No se tocó `~/workspace/snt-repo/`, el espacio SNT, ni archivos de Finanzas-mundo (`finanzas-mundo-snt*.md/json`, `banco-mundial-decaimiento-paises.md`) ni `datasets-nuevos-dominios.md`. Nada commiteado, pusheado ni subido a GitHub. Todo en español.
**Archivos editados (3):** `estado-snt.md`, `estado-snt-verificacion.json`, `estado-snt-verificacion-proveedores.json`. Leídos para recomputar/citar: `estado-snt-valores.csv`, `estado-snt-valores-proveedores.csv`, `aplicar_snt_estado.py`, `aplicar_snt_estado_proveedores.py`, `datasets-nuevos-dominios/estado/slim/dncp_2022–2026/awards.csv`, `datasets-nuevos-dominios/estado/mef-api/salida/mef_pgn_presupuestapp.csv`.

## Base previa: TEORIA_ATRAS_ADELANTE.md leída COMPLETA (330 líneas)

Leída íntegra antes de escribir cualquier corrección, por orden de Elán (~20:17). Definiciones ley aplicadas como base, sin preguntar nada de lo ya explicado: luz = energía cinética que libera un sistema/nodo en movimiento, no en decaimiento ni en absorción terminal; ASI crea luz (dirección ASI→luz, no al revés); hub central distribuye/redistribuye activamente entre TODOS sus nodos (resuelto por Elán 2026-11-09 ~12:19); puente = vínculo mientras los sistemas están juntos, mismo nivel + comunicación DE INICIO + enlace efímero (ER = EPR); fractura = forma VISIBLE del decaimiento dentro de la taxonomía ACO-A, no desenlace aparte; disonancia = nodo que supera al hub (término nuevo, observable pendiente).
**No mezcla de taxonomía (advertencia de Elán ~20:19, aplicada):** la ruptura de Elán es cruzar el Muro de los 5 Eventos (positivo o negativo), distinta de Ruptura Cinética (destruye enlaces) y de Ruptura asintótica (exclusiva del Nodo Atómico); los 5 modos de decaimiento del ACO-A (§4: Regulado, Craquelado, Caída-a-piso, Acantilado, Barrido) son CÓMO procede el decaimiento, no son la ruptura; los 5 modos no son las 4 trayectorias del Muro (modos no son eventos). **Ninguna de las 9 correcciones toca estos términos:** en `estado-snt.md` hay 0 menciones de "ruptura", "fractura" o "Muro" (verificado por `grep -c` = 0, antes y después de editar) y no se reescribió ni reetiquetó ninguno. La señal (5) de C-08 se deja como "cruce de banda" tal como la define el documento de Estado (bandas Roche: alerta R > 0,10 / crisis R > 0,25, §7), NO como ruptura ni evento del Muro. La definición de sombra de la plantilla ("sin pagar la luz") NO sobrevive a la nueva definición de luz (TEORIA §(c)), pero C-08 solo enumera las 5 señales tal como ya se usan en el documento y el JSON — no redefine la sombra; la reescritura de la sombra es C-01, fuera de este encargo.
**Resultado del cruce contra TEORIA:** 0 correcciones bloqueadas por choque con definiciones. 0 correcciones con discrepancia contra el inventario (todas las recomputaciones coincidieron; ver cada C abajo). 1 discrepancia menor OBSERVADA y no corregida (fuera del alcance de C-12): ver "Observación" en C-12.

## C-04 — Denominador del 94,2% de competitiva (APLICADA)

- **Archivo/líneas:** `estado-snt.md:59` (tabla §3), `:65` (lectura §3), `:311` (antes `:309`, §10; las líneas se desplazaron +2 por la inserción de C-08).
- **Antes:** "94,2% en 2025 (Gs 23,16 billones competitivos de Gs 24,98 billones)" / "91,5–98,5% todos los años" / "el sistema paga la luz de licitar (94.2% competitiva por valor)" / "competitiva por valor 94.2% en 2025".
- **Después:** en los 3 sitios se declara el denominador: competitivo + no-competitivo, excluye la categoría "otra" (Gs 0,39 billones en 2025); sobre el total licitado sería 92,7%; rango 91,5–98,5% acotado a 2012–2025 con el mismo denominador. Nota de corrección `[Corrección C-04, 2026-11-10: …]` en :59.
- **Verificación (comando):** `python3` sobre `estado-snt-verificacion.json`, `modalidad_valor_PYG_Gs_por_anio`.
- **Salida:** 2025: competitiva 23.160.016.873.009 / no-competitiva 1.426.952.334.058 / otra 392.601.832.505 / total 24.979.571.039.572 → 23,16/24,98 = **92,72%**; 23,16/(23,16+1,43) = **94,20%** ✓ (coincide con el inventario). Rango 2012–2025 con denominador comp/(comp+nc): 91,46% (2015) – 98,53% (2012) → 91,5–98,5% ✓; con denominador total sería 91,38%–98,42% (91,4–98,4%), que NO coincide con el rango publicado. Conclusión: el 94,2% y el rango usan el denominador comp/(comp+nc), nunca declarado — ahora declarado.

## C-05 — `awards_usd_excluidos_n` = 0 con total > 0 (APLICADA)

- **Archivo/líneas:** `estado-snt-verificacion.json:33` (antes) → `:33` valor 262 + nota `nota_C05_awards_usd_excluidos_n` en `:35`.
- **Antes:** `"awards_usd_excluidos_n": 0` junto a `"awards_usd_excluidos_total_USD": 3795254179615.0`.
- **Después:** `"awards_usd_excluidos_n": 262` (el total no se toca).
- **Verificación (comandos):** (1) `grep -n "awards_usd" aplicar_snt_estado.py` → línea 437: `"awards_usd_excluidos_n": sum(1 for _ in [])` — el campo se hardcodea a 0, nunca se pobló; el encabezado del script (:37) y `estado-snt.md:41` dicen "262 awards en USD". (2) Recomputación directa sobre los 5 `slim/dncp_2022–2026/awards.csv` (dedup por id, moneda USD, misma lógica de lectura que los scripts): **262 ids USD distintos**; total USD 3.795.254.179.615 = campo total del JSON ✓. Filas leídas: 24.215 (2022) + 17.397 (2023) + 22.674 (2024) + 16.545 (2025) + 28.667 (2026) = 109.498 = `awards_archivos_filas` ✓.

## C-06 — Dualidad de bandas, entidades vs proveedores (APLICADA)

- **Archivo/líneas:** `estado-snt.md:193` (antes `:191`, §5.1; desplazada +2 por C-08).
- **Antes:** "Ningún proveedor cruza la banda de alerta (cuota máxima: La Policlínica 5.81% en 2026 parcial; Trafigura 5.16% en 2024)".
- **Después:** la afirmación se ancla al sistema de bandas de proveedores (alerta cuota > 10%, R > 0,111; crisis cuota > 25%, R > 0,333 — `estado-snt-verificacion-proveedores.json`, `meta.bandas`) y se anota la existencia del otro sistema (entidades, §7: alerta R > 0,10, cuota > 9,09%; crisis R > 0,25, cuota > 20%), con la comprobación de que con ese segundo sistema tampoco cruzaría nadie. Nota `[Corrección C-06, 2026-11-10: …]`. Los dos sistemas NO se unifican (eso sería decisión de criterio, no de redacción).
- **Verificación (comando):** `python3` sobre ambos JSON + `estado-snt-valores-proveedores.csv`.
- **Salida:** `meta.bandas` (proveedores JSON:612) = "alerta cuota>10% (R>0.111); crisis cuota>25% (R>0.333)" ✓; bandas de entidades `estado-snt.md:262` (ahora §7) = alerta R > 0,10 / crisis R > 0,25 ✓; cuota máxima de proveedor = La Policlínica 0,0581 (2026 parcial) en el CSV y en `top_proveedores_por_anio` ✓; 5,81% < 9,09% (umbral de alerta de entidades) y < 10% (umbral de proveedores) → la afirmación es verdadera en ambos sistemas, solo faltaba declarar a cuál se refería.

## C-07 — Ausentes del DNCP, n=10 vs n=11, fila fantasma (APLICADA)

- **Archivos/líneas:** `estado-snt-verificacion.json` (lista `ausentes_DNCP_con_PGN_2025_top`, antes :587–643; fila fantasma eliminada; `ausentes_DNCP_con_PGN_2025_n`: 11 → **10**; nota `nota_C07_ausentes_DNCP` añadida) y `estado-snt.md:82` (nota explicativa añadida al párrafo de los ausentes).
- **Antes:** lista de 11 filas incluyendo `["23-15", "", 0]`; `ausentes_DNCP_con_PGN_2025_n: 11`; `PGN_match_DNCP.sin_match_DNCP: 10`.
- **Después:** lista de 10 filas (sin la fantasma); `n: 10`; total sin cambio.
- **Verificación (comandos):** (1) `python3`: suma de las 10 filas con valor = **25.486.715.280.171** = `ausentes_DNCP_con_PGN_2025_vigente_total_Gs` ✓ (la fila fantasma valía 0). (2) `grep` en `mef_pgn_presupuestapp.csv`: la 23-15 es la **Dirección Nacional de Aduanas** (nivel 23, entidad 15), con **una sola fila PGN: 2023, vigente Gs 386.822.220.044**; ninguna fila 2025 (ni 2024/2026 en ese CSV). (3) `aplicar_snt_estado.py:400-406`: la lista se construye tomando nombre y vigente de la fila 2025 (`d.get(2025, (0, 0, ""))`), que no existe para 23-15 → nombre `""`, vigente 0. Eso explica la fila fantasma y reconcilia el md: "10 en 2025 (11 en total 2023–2026)": la 11ª es Aduanas, con PGN solo en 2023 (antes de absorberse en la DNIT por la fusión 2023, cf. `estado-snt.md:144` código 392).

## C-08 — Enumerar las 5 señales de sombra (APLICADA)

- **Archivo/líneas:** `estado-snt.md:88–89` (nuevo párrafo en §5, tras el párrafo de conteos de :86).
- **Antes:** el documento nunca enumeraba el conjunto; solo "2 entidades tienen 3 señales; 58 tienen 2; 108 tienen 1; 74 tienen 0. Nadie tiene 4–5 señales."
- **Después:** lista explícita: (1) no-competitiva > 50% del valor en ventana; (2) oferente único > 50% en ventana; (3) b ≥ 1; (4) ejecución PGN < 70%; (5) cruce de banda (bandas Roche de Estado, §7: alerta R > 0,10, crisis R > 0,25; en el CSV figura como "cruce crisis" porque las 3 entidades que cruzan — MSPBS 2015, MOPC 2012, IPS 2017 — cruzaron ambas). La señal (5) se deja como "cruce de banda" tal como la define el documento — NO es un cruce del Muro ni una ruptura (ver nota de taxonomía arriba).
- **Verificación (comando):** `python3` sobre `estado-snt-valores.csv`, filtrado a las 242 ajustadas (`b_R_n >= 8`).
- **Salida:** conteos exactos del md: **2 con 3 señales, 58 con 2, 108 con 1, 74 con 0** ✓; tokens distintos en `senales_sombra_detalle` (n ≥ 8): no-competitiva>50% valor (110), oferente unico>50% (88), b>=1 (21), ejecucion PGN<70% (8), cruce crisis (3) → exactamente 5 ✓; `top_senales_sombra` del JSON usa las mismas 4 primeras etiquetas (las 12 filas top no incluyen a MSPBS/MOPC/IPS, pero sus detalles en el CSV son "b>=1; cruce crisis", "cruce crisis; ejecucion PGN<70%" y "cruce crisis"). La reconstrucción del inventario cuadra.
- **Nota (log, no en el md):** las señales se listan tal cual se usan en documento/JSON; no se redefine la sombra. La definición de sombra de la plantilla ("sin pagar la luz") no sobrevive a la nueva definición de luz (TEORIA §(c)) — su reescritura es C-01, fuera de este encargo.

## C-09 — ANDE y la "base establecida" (APLICADA, como matiz, no reclasificación)

- **Archivo/líneas:** `estado-snt.md:260` (antes `:258`, §6).
- **Antes:** "Los b ≥ 1 con base establecida son solo dos: MSPBS (R 0.0954 → 0.3833) y ANDE (R 0.0049 → 0.0566) — y ANDE parte también de base baja."
- **Después:** "Con base establecida, el único b ≥ 1 es MSPBS (R 0.0954 → 0.3833). ANDE (R 0.0049 → 0.0566) parte también de base baja, como los de entrada al registro; lo que la distingue es su cuota 2025 de 5.36% (Nivel 1, frente a ≤ 1.51% de los demás de entrada al registro) y que su b adjudicado cae a 0.813 (< 1), el único del grupo b ≥ 1 con adjudicado por debajo de 1." Nota `[Corrección C-09, 2026-11-10: …]`. No se reclasifica a ANDE como "entrada al registro" (no hay criterio declarado para reclasificarla: su cuota y su adjudicado la separan del grupo); se matiza la frase con valores verificados.
- **Verificación (comando):** `python3` sobre `estado-snt-valores.csv` (filas ANDE, MSPBS, BNF, DNIT, ESSAP, AFD, UNA, INC, BCP).
- **Salida:** ANDE R_primero 0.0049 (2016) → R_ultimo 0.0566, b 1.621, b_adj 0.813 ✓; BNF R 0.0 (2017), DNIT 0.0 (2017), ESSAP 0.0002 (2017) ✓ (todos parten de R ≈ 0 en 2016–2018, como dice el md); b adjudicado del grupo de entrada: BNF 6.607, DNIT 6.738, ESSAP 2.56, AFD 5.832, UNA 4.094, INC 3.273, BCP 1.086 — todos ≥ 1, ANDE 0.813 es el único < 1 ✓; cuotas 2025: ANDE 5.36%, BNF 1.51%, DNIT 1.08%, ESSAP 1.28%, AFD 0.09%, UNA 1.00%, INC 1.27%, BCP 1.47% → ANDE es la única > 1.51% ✓.

## C-12 — Fila ESSAP con huecos (APLICADA: datos completados)

- **Archivo/líneas:** `estado-snt.md:249` (tabla de casos notables, antes `:247`) y `:258` (nota tras el párrafo "b depende del origen del reloj", antes `:256`).
- **Antes:** `| ESSAP | 0.0 (2018) → 0.0128 (2025) | 5.286 | 0.457 | 9 | — | — | — | — | 1 |`.
- **Después:** `| ESSAP | 0.0 (2018) → 0.0128 (2025) | 5.286 | 0.457 | 9 | 5.528 | 2.56 | — | — | 1 |` + nota `[Corrección C-12, 2026-11-10: … 5.528 (R² = 0.417, n = 7) y 2.56 (R² = 0.189, n = 8)]`.
- **Verificación (comando):** `python3` sobre `estado-snt-valores.csv`, fila ESSAP (DNCP-SICP-CODE-18).
- **Salida:** `b_R_sin_2023_2024 = 5.528` (R² 0.417, n 7), `b_R_adjudicado = 2.56` (R² 0.189, n 8) — ambos existían en el CSV; los "—" eran omisión de transcripción, no ausencia de dato ✓.
- **Observación (NO corregida, fuera del alcance de C-12; se deja para el auditor):** la misma fila del CSV trae `R_primero = 0.0002 (2017)` y `R_ultimo = 0.0129`, mientras el md dice `0.0 (2018) → 0.0128`. Recomputación: R_último = 318.840.660.042 / (24.979.571.039.572 − 318.840.660.042) = **0,012929** → 0,0129 (CSV); R_primero 2017 = 920.505.037 / (5.456.687.890.069 − 920.505.037) = **0,000169** → 0,0002 (CSV). El md redondea o toma otro primer año; no se cambió porque C-12 cubre solo los dos "—" y la discrepancia es de redondeo/año del primer R, no de los b completados.

## C-13 — Dos conteos de awards únicos/dedup (APLICADA: declarado en ambos JSON + md)

- **Archivos/líneas:** `estado-snt-verificacion.json` (nota `nota_C13_awards_unicos_vs_dedup_pyg`, tras `awards_usd_excluidos_total_USD`), `estado-snt-verificacion-proveedores.json` (nota `nota_C13_awards_dedup_pyg_n`, tras `awards_dedup_pyg_n`), `estado-snt.md:312` (nota en el bullet de proveedores de §10, antes `:310`).
- **Antes:** `awards_unicos: 109386` vs `awards_dedup_pyg_n: 109101`, diferencia de 285 sin explicación; ningún conteo estaba mal, pero no se declaraba por qué difieren.
- **Después:** en ambos JSON se declara el alcance de cada conteo y la descomposición exacta de la diferencia (ver salida). Ningún conteo se corrigió: ambos son correctos en su alcance.
- **Verificación (comandos):** (1) Lectura de los scripts: `aplicar_snt_estado.py:203-212` añade el id a `seen_aw` ANTES de filtrar moneda/año (USD → `awd_usd`, PYG → totales); `aplicar_snt_estado_proveedores.py:64-84` solo guarda ids con moneda PYG y año 2010–2026. Ambos scripts leen los mismos 5 `slim/dncp_2022–2026/awards.csv` (no es diferencia de cobertura de archivos). (2) Recomputación directa sobre los 5 awards.csv con la lógica de ambos scripts.
- **Salida:** ids distintos totales = **109.386** ✓ (`awards_unicos`); ids PYG con año válido = **109.101** ✓ (`awards_dedup_pyg_n`); ids USD distintos = **262**; ids PYG con `awards.date` fuera de 2010–2026 = **23**; 109.101 + 262 + 23 = 109.386 exacto → **285 = 262 + 23** ✓. (Los 23 son PYG con año fuera de rango; 9 ids tienen además valor vacío, subconjunto que se solapa — no se suman aparte.)

## C-18 — Valores de proveedor (b, R²) y medianas de Estado sin artefacto (APLICADA)

- **Archivos/líneas:** `estado-snt-verificacion-proveedores.json` (nueva clave `proveedores_R_analogo`, lista de 15, tras `proveedores_R_analogo_clasificacion`, + nota `nota_C18_proveedores_R_analogo`); `estado-snt-verificacion.json` (nuevas claves `R_analogo_b_mediana: -1.052`, `R_analogo_b_media: -0.686`, `R_analogo_R2_mediana: 0.416` + nota `nota_C18_R_analogo_medianas`, tras `R_analogo_clasificacion_b`); `estado-snt.md:193` (cita al JSON de proveedores) y `:234` (cita al JSON de Estado, antes `:232`).
- **Antes:** los b/R² por proveedor y las medianas solo estaban en el md (y los b/R² por proveedor, en el CSV).
- **Después:** la lista completa (proveedor, b, R², n, clasificación, cuota_max, año_cuota_max, total 2022–2026, n_adjudicaciones) está en el JSON de proveedores; las medianas, en el JSON de Estado.
- **Verificación (comandos):** (1) `python3`: comparación campo a campo `estado-snt-valores-proveedores.csv` (15 filas) vs `estado-snt.md:191`. (2) `python3`: medianas sobre `estado-snt-valores.csv` filtrado a las 242 ajustadas (`b_R_n >= 8`).
- **Salida:** (1) Todos los valores del md cuadran con el CSV: CASA BOLLER b −1,187 (R² 0,107); Lab. Éticos b 0,922, R² 0,849; resto con ajuste R² entre 0,002 (G T SCIENTIFIC) y 0,22 (EUROQUIMICA) ✓; clasificación 7 b<0 / 4 en 0≤b<1 / 0 b≥1 / 4 sin ajuste ✓. (2) Sobre las 242 ajustadas: b mediana **−1,052**, b media **−0,686**, R² mediana **0,416** — exactos con el md ✓. (Nota: sin el filtro n ≥ 8 salen −0,903 / −0,276 / 0,36 sobre 317 filas con b; el filtro correcto es n ≥ 8, que es el que define las 242 ajustadas, `R_analogo_n_entidades_ajustadas: 242` del JSON.)

## Control final

- **JSON válidos:** `python3 -c "import json; json.load(...)"` sobre ambos JSON tras editar → OK.
- **Diffs:** `estado-snt.md`: 22 líneas cambiadas (11 pares antes/después), todas previstas; 1 edición intermedia truncó por error el párrafo :82 y se restauró íntegro antes de seguir (verificado por diff contra la copia de seguridad). `estado-snt-verificacion.json`: 18 líneas cambiadas, solo C-05/C-07/C-13/C-18. `estado-snt-verificacion-proveedores.json`: 169 líneas añadidas (lista de 15 proveedores + nota C-13), 0 líneas eliminadas.
- **Taxonomía:** 0 menciones nuevas de ruptura/fractura/Muro/modos en `estado-snt.md` (`grep -c` = 0); la señal (5) quedó como "cruce de banda" Roche, sin reetiquetar.
- **Bloqueadas:** ninguna. **Con discrepancia contra el inventario:** ninguna (todas las recomputaciones coincidieron). **Observación pendiente para el auditor:** la discrepancia menor de R primero/último de ESSAP (C-12, arriba).

---

## 3. C-17 local + investigación C-16

# Log fragmento — C-16 (investigación DNIT 392) y C-17 local (conteo dominio C)
**Fecha:** 2026-11-10
**Alcance:** solo local en `~/workspace/snt-taxonomia/`. No se tocó `~/workspace/snt-repo/`, ni el espacio SNT, ni archivos de Finanzas-mundo ni de Estado (solo lectura para verificar). Nada commiteado, pusheado ni subido a GitHub. Todo en español.
**Base leída completa:** `auditoria-terminos/TEORIA_ATRAS_ADELANTE.md` (330 líneas, leída entera 2026-11-10) + `auditoria-terminos/INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` §5.1 (C-16, C-17) y §2.1.
**Chequeo de taxonomía (advertencia de Elán ~20:19):** ninguno de los dos trabajos redefine términos. No se tocaron "ruptura", "fractura", "modos" ni "Muro": no se reescribió ni se reetiquetó ninguna ocurrencia de esos términos en ningún archivo. La distinción ley aplicada: ruptura = cruzar el Muro de los 5 Eventos (positivo o negativo, conserva la comunicación), distinta de Ruptura Cinética (destruye enlaces) y de Ruptura asintótica (exclusiva del Nodo Atómico); las 5 formas/modos del ACO-A (§4: Regulado, Craquelado, Caída-a-piso, Acantilado, Barrido) son CÓMO procede el decaimiento, no la ruptura; la fractura es la forma VISIBLE del decaimiento dentro de la taxonomía ACO-A, no un desenlace aparte; modos no son eventos. La corrección propuesta para C-16 usa solo "fusión de dos series" / "rebautizo retroactivo", sin términos taxonómicos.

---

## C-17 local — conteo del dominio C (23 vs 24): APLICADA (resuelta, C = 24)

### Conteo verificado (comando + salida)

Comando (desde `~/workspace/snt-taxonomia/prueba-tela-incertidumbre/reconstruction_real/data/by_domain/`):

```bash
for f in *.csv; do echo "$f: $(wc -l < "$f") lineas (incl. header) / $(( $(wc -l < "$f") - 1 )) filas de datos"; done
```

Salida:

```
dominio_ACO_v29.csv: 19 lineas (incl. header) / 18 filas de datos
dominio_A_real.csv: 5 lineas (incl. header) / 4 filas de datos
dominio_B_real.csv: 447 lineas (incl. header) / 446 filas de datos
dominio_C_real.csv: 25 lineas (incl. header) / 24 filas de datos
dominio_D_real.csv: 4 lineas (incl. header) / 3 filas de datos
dominio_E1_real.csv: 5 lineas (incl. header) / 4 filas de datos
dominio_E2_real.csv: 3 lineas (incl. header) / 2 filas de datos
dominio_E3_real.csv: 235 lineas (incl. header) / 234 filas de datos
dominio_F_real.csv: 5 lineas (incl. header) / 4 filas de datos
```

Verificación adicional (Python, `MASTER_resumen_v5.csv` en `reconstruction_real/data/`):

```
MASTER filas: 10
suma n: 721
dominios en MASTER: ['A', 'B', 'C', 'D', 'E1', 'E2', 'E3', 'F1', 'F2', 'F3']
G en MASTER? False
ACO en MASTER? False
```

Contenido relevante: `MASTER_resumen_v5.csv` registra `C,24,24,0.091,0.529,3` (sin fila G). `dominio_C_real.csv` contiene las filas C_001–C_024, todas con `dominio=C` (C_001 "Mexico 32 entidades N-body (INEGI 2022)"; C_002–C_024 pares de estados de EE. UU.). No existe ningún `dominio_G_*.csv` en `by_domain/`. Suma de filas de `by_domain/`: 4+446+24+3+4+2+234+4+18 = **739 = 721 del corpus + 18 de ACO-A** (prueba externa). `docs/DOMINIOS.md` del repo (solo lectura) sigue contando C = 23 (`:66-70`: "los 23 casos del corpus", "12/23 casos tienen `n_eff < 3`").

### Archivo y línea

- Archivo: `~/workspace/snt-taxonomia/datasets-nuevos-dominios.md`, nota de discrepancia del §1 (línea 53).
- Repo NO tocado: `~/workspace/snt-repo/docs/DOMINIOS.md` solo se leyó (grep) para citar la cuenta de 23.

### Antes / después

**Antes:**

> **Discrepancia registrada (sin resolver):** `DOMINIOS.md` cuenta C = 23 y G = 1 dentro de los 721; `MASTER_resumen_v5.csv` cuenta C = 24 y no tiene fila G. Ambas cuentas suman 721. Los conteos de filas de `by_domain/` confirman C = 24, F = 4, ACO-A = 18. Queda registrada como incertidumbre, no se fuerza.

**Después:**

> **Discrepancia resuelta (C-17, verificación 2026-11-10):** el conteo correcto es **C = 24**, verificado contra los archivos de datos del corpus: `by_domain/dominio_C_real.csv` tiene 24 filas de datos (C_001–C_024, 25 líneas con encabezado) y `MASTER_resumen_v5.csv` registra `C,24` sin fila G, con suma total n = 721. `DOMINIOS.md` del repo sigue contando C = 23 y G = 1 (`docs/DOMINIOS.md:66-70`: "los 23 casos del corpus", "12/23 casos tienen `n_eff < 3`"); esa cuenta queda **pendiente de corrección vía PR** — el repo no se toca en esta corrección local. Nota: ambas cuentas suman 721 porque `DOMINIOS.md` cuenta el caso Bennu como G = 1 dentro de los 721, mientras que `MASTER_resumen_v5.csv` y `by_domain/` no tienen fila/archivo G (en `by_domain/` no existe `dominio_G_*.csv`); el total de filas de `by_domain/` es 739 = 721 del corpus + 18 de ACO-A (prueba externa).

### Pendiente anotado (no local)

- La corrección de C = 23 → 24 en `docs/DOMINIOS.md` del repo queda pendiente de PR (fuera de este trabajo).
- La viñeta de reproducibilidad del mismo §1 (`datasets-nuevos-dominios.md:51`) sigue diciendo "12/23 casos con n_eff < 3": se dejó intacta a propósito porque es una cita de lo que dice `DOMINIOS.md` ("Reproducibilidad (según DOMINIOS.md)"), no una afirmación propia; se alineará sola cuando el PR del repo corrija la cuenta. El `n_eff` por caso no se recomputó aquí.

---

## C-16 — historia del código DNIT 392: INVESTIGACIÓN CONCLUYENTE (corrección propuesta, SIN aplicar)

**Resultado:** CONCLUYENTE en la pregunta que decide `estado-snt.md:144`. El código DNCP-SICP-CODE-392 **no es el código de un solo predecesor**: en el bulk compilado de la DNCP, el comprador 392 reúne retroactivamente los tenders de **los dos** predecesores fusionados (SET + Dirección Nacional de Aduanas), y el nombre "Dirección Nacional de Ingresos Tributarios (DNIT)" se aplica a registros anteriores a 2023 por resolución contra el maestro actual de entidades. Por tanto la serie DNIT 2017–2025 es la **unión de dos series predecesoras antes de la fusión**, no la trayectoria de una sola entidad, y **el b = 7.107 no es deriva de una sola entidad**. La marca "HALLAZGO A REVISAR" se puede levantar sustituyéndola por la corrección propuesta abajo (no aplicada: `estado-snt.md` no se tocó).

### (a) Cuándo se creó la DNIT — verificado

- **Ley N° 7143/2023** "Que crea la Dirección Nacional de Ingresos Tributarios", promulgada y publicada el **04 de agosto de 2023**, fusionando la Subsecretaría de Estado de Tributación (SET) del Ministerio de Hacienda y la Dirección Nacional de Aduanas (DNA). Fuentes: Vouga Abogados, "El Poder Ejecutivo aprueba la creación de la Dirección Nacional de Ingresos Tributarios, por Ley N° 7.143/2023" (https://www.vouga.com.py/novedad-impositiva-el-poder-ejecutivo-aprueba-la-creacion-de-la-direccion-nacional-de-ingresos-tributarios-por-ley-n-7-143-2023/); ABC Color, "Fusión SET-DNA: Ejecutivo promulgó la ley", 05-08-2023 (https://www.abc.com.py/economia/2023/08/05/fusion-set-dna-ejecutivo-promulgo-la-ley/).
- **Decreto N° 82/2023** (18 de agosto de 2023) establece la vigencia de la Ley N° 7143/2023; sus artículos entran en vigencia escalonadamente, una parte **a partir del 1 de enero de 2024**. Fuente: texto del decreto en https://relacionespublicas.com.py/legui/pub_ajax.php?idPub=2220 y copia en https://ekuatia.set.gov.py/documents/20123/1259326/DECRETO_82.pdf/d7e4ec1f-e552-7d6b-9ad6-a37ae0a2fd06?t=1731337213406.pdf. Decreto N° 83/2023 nombra Director Nacional a Oscar Orué (ex viceministro SET). Fuente: Vouga, "Novedades impositivas – Agosto 2023" (https://www.vouga.com.py/novedades-impositivas-agosto-2023/).
- Fuente descartada: enplazo.app ("DNIT (ex-SET): qué cambió con la Ley 7143/2023", https://enplazo.app/dnit-ex-set-paraguay.html) afirma que la ley "entró en vigor el 1 de mayo de 2023", lo que contradice la promulgación del 04-08-2023 y el Decreto 82/2023; es un blog secundario sin cita legal y NO se usa.

### (b) El portal DNCP / SICP sí muestra rebautizo retroactivo (verificado en vivo por lectura de página)

Certificado SICP leído por `browser.open` el 2026-11-10 (crawleado 2026-11-11 02:19 UTC):

- **C.C. LP-23015-17-140975, fecha de emisión 14-07-2017**, contrato N° 20 del 30-06-2017, "ADQUISICION DE INMUEBLES", Monto Gs 11.477.846.602. Campo **Entidad: "Dirección Nacional de Ingresos Tributarios"**, **Unidad Compradora: "Gerencia General de Aduanas"**, Nivel de Entidad: Entes Autónomos y Autárquicos. Certificación presupuestaria del propio certificado: año 2017, **Nivel 23, Entidad 40**. URL del reporte SICP: https://www.contrataciones.gov.py/sicp/generarReporte.sicpReporte;jsessionid=06C7EF8569D3F696CA0C2AA5243E5369.jboss8?reporte.seam&cid=329906&actionNameParam=proveedoresAdjudicacionAction&proveedorAdjudicadoId=jaNWsBJhEOo%3D&ReportName=12Bk8bMGudltqU%2FDkJw%2F0w0mFGdPA%2F26yk3j%2F6ecFFKS%2Bagwml7ywSRl8%2FZZO%2Bl1hYcERQ6S4Pad%0ATKfxRuSBEg%3D%3D&fileType=YWHelxhP%2FOc%3D
- El nombre "Dirección Nacional de Ingresos Tributarios" **no existía en 2017** (la entidad nace por Ley 7143/2023): que un certificado emitido el 14-07-2017 lo muestre como entidad, con unidad compradora "Gerencia General de Aduanas", prueba que el SICP resuelve los registros históricos contra el maestro actual de entidades (nombre y código presupuestario actuales). Mismo patrón en certificados de 2019 leídos por búsqueda web: C.C. CO-12006-17-145811 (23-10-2017, "CONTRATACIÓN DE SERVICIO DE COURRIER PARA LA SUBSECRETARÍA DE ESTADO DE TRIBUTACIÓN DEL MINISTERIO DE HACIENDA", Entidad: DNIT) y C.C. CD-23015-19-183562 (17-12-2019, "SERVICIO DE VIGILANCIA MEDIANTE DRONES", Entidad: DNIT, Unidad Compradora: Gerencia General de Aduanas, presupuesto 2019 Nivel 23 Entidad 40); C.C. CO-23015-19-174087 (10-07-2019, "CONSULTORIA PARA REVISION ESPECIAL SOBRE GARANTIAS CONSTITUIDAS A FAVOR DE LA DIRECCION NACIONAL DE ADUANAS EN EL PERIODO 2014–2018", Entidad: DNIT, presupuesto 2019/2020 Nivel 23 Entidad 40). Dominio de los certificados: `contrataciones.gov.py` (SICP/DNCP).
- La DNCP no publica un historial de códigos de entidad ni una política documentada de rebautizo (no se encontró tal documento en las búsquedas); la evidencia del rebautizo es conductual (certificados + bulk), no una norma citada.

### (c) El código 392 NO pertenecía a la SET antes de 2023 — pertenecía a la unión retroactiva de ambos predecesores (verificado en los datos locales)

Datos locales (solo lectura): `datasets-nuevos-dominios/estado/slim/dncp_2022/records.csv` (29.607 procesos, bulk masivo 2010–2022) + `parties.csv` + `pla_bud_budgetBreakdown.csv`, y MEF API `datasets-nuevos-dominios/estado/mef-api/salida/mef_pgn_entidad_2023–2026.csv`.

1. **La SET tiene su propio código distinto, 1805, y cero tenders como comprador en el bulk compilado.** `parties.csv` (2022) registra `DNCP-SICP-CODE-1805, "Subsecretaria de Estado de Tributación (SET) / Ministerio de Economía y Finanzas"`, y las actas SBE del SICP confirman "UOC: Subsecretaria de Estado de Tributación, Código SICP: 1805" (ej. SBE ID 393034, 30-06-2021; SBE ID 292660, 17-09-2015; SBE ID 323916, 31-03-2017). En `records.csv` (2022) hay **0 tenders con `buyer/id = DNCP-SICP-CODE-1805`** y **147 con `buyer/id = DNCP-SICP-CODE-392`**. Es decir: en los releases compilados, los tenders de la SET no van bajo su código 1805 sino bajo el 392 (DNIT).
2. **Los tenders del comprador 392 antes de 2023 son de los dos predecesores, no de uno solo.** Recuento por año de publicación en `records.csv` (2022): 2017: 1, 2018: 2, 2019: 9, 2020: 22, 2021: 26, 2022: 34 (53 registros más sin fecha ni título; total 147). Esos conteos reproducen exactamente los del inventario (1, 2, 9, 22, 26, 34). Títulos mezclados: de la SET ("SERVICIO DE IMPRESIÓN PARA LA SET DEL MH", 2019-10-09; "MANTENIMIENTO DE ACONDICIONADORES DE AIRE DE LA SET DEL MH", 2019-03-26; "SERVICIO DE DESINFECCION DE EDIFICIOS DE LA SET DEL MH", 2020-07-01) y de Aduanas ("CONSTRUCCION DEL EDIFICIO DNA 1 'COSTANERA DE LA DIRECCION NACIONAL DE ADUANA…", 2019-11-08; "LOCACION DE DEPOSITO PARA MERCADERIAS INCAUTADAS DE LA ADMINISTRACION DE PUERTO JOSE A. FA…", 2019-11-06; "SERVICIO DE FISCALIZACION DE OBRAS _ EDIFICIO DNA 1 COSTANERA…", 2019-11-14).
3. **La certificación presupuestaria preserva el origen histórico y lo confirma: dos fuentes.** `pla_bud_budgetBreakdown.csv` para los tenders con comprador 392: años 2017–2022 con **(Nivel 12, Entidad 6, "Ministerio de Economía y Finanzas")** — el presupuesto de la SET dentro de Hacienda — **y (Nivel 23, Entidad 15, "Dirección Nacional de Aduanas")** — el presupuesto de Aduanas. Ejemplo: tender 380226 ("SERVICIO DE DESINFECCION DE EDIFICIOS DE LA SET DEL MH", publicado 2020-07-01): comprador 392 "Dirección Nacional de Ingresos Tributarios (DNIT)", entidad contratante 2012 "Dirección Nacional de Ingresos Tributarios / Dirección Nacional de Ingresos Tributarios", pero presupuesto 2020/2021 Nivel 12 Entidad 6 (MEF). El nombre del comprador es actual; la fuente presupuestaria es histórica.
4. **El clasificador presupuestario (MEF API, local) confirma el linaje de códigos.** `mef_pgn_entidad_2023.csv`: Nivel 23 Entidad **15** = "015-DIRECCIÓN NACIONAL DE ADUANAS" (DNA, RUC 80029222-7); no existe 23-40 en 2023. `mef_pgn_entidad_2024/2025/2026.csv`: coexisten 23-15 DNA (RUC 80029222-7) y 23-**40** = "040-DIRECCIÓN NACIONAL DE INGRESOS TRIBUTARIOS" (DNIT, sin RUC en el API). La DNIT es una entidad presupuestaria **nueva (23-40, desde 2024)**, no la heredera del código 23-15 de Aduanas. Por eso el "23-40" que muestran los certificados SICP de 2017/2019 es el código **actual** aplicado retroactivamente, igual que el nombre. (Nota al margen: la fila fantasma de C-07, `["23-15", "", 0]` en `estado-snt-verificacion.json:587-643`, es coherente con esto: 23-15 es el código viejo de Aduanas que persiste como vestigio en el catálogo PGN.)
5. **Clasificación del comprador 392.** En `parties.csv`, 392 figura como "Entidad, Entidades Descentralizadas" — coherente con DNA/DNIT (ente autárquico, Nivel 23) y no con la SET, que era parte del Ministerio de Hacienda (Administración Central, Nivel 12).

### Conclusión C-16 (concluyente)

- La hipótesis del inventario "el registro rebautizó retroactivamente el código de un predecesor (SET)" queda **precisada y superada**: no es el código de la SET (ese es el 1805, distinto) ni un código anterior a la fusión legal de una sola entidad: el bulk compilado de la DNCP asigna **los tenders de ambos predecesores** al comprador único 392/DNIT, con el nombre y el código presupuestario actuales (23-40) aplicados retroactivamente, mientras la certificación presupuestaria conserva la fuente histórica (MEF 12-06 para la SET, DNA 23-15 para Aduanas).
- Consecuencia para `estado-snt.md:144`: el b = 7.107 (R²=0.748, n=9) describe el crecimiento conjunto del licitado de SET+DNA bajo un solo comprador retroactivo, no la deriva de la DNIT como entidad única. La lectura "entrada al registro" se mantiene solo en sentido débil (el licitado conjunto crece desde ~0 por ensanchamiento del registro DNCP 2017–2022), pero **no puede leerse como trayectoria de una sola entidad ni como deriva de hub**. El patrón de entrada al registro que se mantiene es el del conjunto, no el de la DNIT.
- **Lo que queda sin verificar (residual, no cambia la corrección):** si el código SICP 392 en sí es un código nuevo creado con la fusión o era el código SICP de uno de los predecesores (la DNA) reutilizado. Las tablas no lo distinguen (el bulk compilado y el SICP vivo solo muestran el estado actual). Qué lo resolvería: un snapshot del maestro de entidades del SICP anterior a agosto de 2023 (por ejemplo, Wayback Machine de `contrataciones.gov.py` / del listado de entidades, o un bulk OCDS publicado antes de la fusión), o una confirmación de la DNCP. No se encontró documento público de la DNCP con el historial de códigos.

### Corrección propuesta para `estado-snt.md:144` (SIN aplicar — el archivo no se tocó)

Reemplazar el párrafo del asterisco DNIT por (texto propuesto, cifras tomadas de `estado-snt.md:138-144` y de esta investigación; nada nuevo inventado):

> **Lectura y asterisco (verificado 2026-11-10, C-16):** mismo patrón que el BNF (b ≈ 7 desde ~0), pero la serie no es la de una sola entidad: el comprador DNCP-SICP-CODE-392 reúne en el bulk compilado los tenders de los dos predecesores — SET (presupuesto MEF, Nivel 12 Entidad 6) y Dirección Nacional de Aduanas (Nivel 23 Entidad 15) — rebautizados retroactivamente como "Dirección Nacional de Ingresos Tributarios (DNIT)". La DNIT como entidad nace de la fusión por Ley N° 7143/2023 (promulgada 04-08-2023; vigencia por Decreto N° 82/2023, con efectos desde el 01-01-2024) y es una entidad presupuestaria nueva, Nivel 23 Entidad 40 (MEF API PGN 2024–2026), distinta del código 23-15 de Aduanas. **El b = 7.107 queda marcado como SERIE FUSIONADA, no como deriva confirmada ni como trayectoria de una sola entidad**: describe el crecimiento conjunto del licitado de SET+DNA bajo un solo comprador retroactivo. El patrón de entrada al registro se mantiene para el conjunto, no para la DNIT. Acción pendiente (no aplicada aquí): dividir la serie pre-2023 por fuente presupuestaria (12-06 vs 23-15) o tratar la DNIT solo desde 2024.

### Fuentes consultadas (C-16)

**Web (browser.search + browser.open, 2026-11-10):**
1. Vouga Abogados — creación DNIT por Ley 7.143/2023: https://www.vouga.com.py/novedad-impositiva-el-poder-ejecutivo-aprueba-la-creacion-de-la-direccion-nacional-de-ingresos-tributarios-por-ley-n-7-143-2023/
2. Vouga Abogados — novedades impositivas agosto 2023 (Ley 7.143, Decretos 82 y 83): https://www.vouga.com.py/novedades-impositivas-agosto-2023/
3. ABC Color — "Fusión SET-DNA: Ejecutivo promulgó la ley", 05-08-2023: https://www.abc.com.py/economia/2023/08/05/fusion-set-dna-ejecutivo-promulgo-la-ley/
4. Decreto N° 82/2023 (vigencia Ley 7143/2023): https://relacionespublicas.com.py/legui/pub_ajax.php?idPub=2220 y https://ekuatia.set.gov.py/documents/20123/1259326/DECRETO_82.pdf/d7e4ec1f-e552-7d6b-9ad6-a37ae0a2fd06?t=1731337213406.pdf
5. SICP/DNCP — certificado C.C. LP-23015-17-140975 (emisión 14-07-2017), leído por browser.open: https://www.contrataciones.gov.py/sicp/generarReporte.sicpReporte;jsessionid=06C7EF8569D3F696CA0C2AA5243E5369.jboss8?reporte.seam&cid=329906&actionNameParam=proveedoresAdjudicacionAction&proveedorAdjudicadoId=jaNWsBJhEOo%3D&ReportName=12Bk8bMGudltqU%2FDkJw%2F0w0mFGdPA%2F26yk3j%2F6ecFFKS%2Bagwml7ywSRl8%2FZZO%2Bl1hYcERQ6S4Pad%0ATKfxRuSBEg%3D%3D&fileType=YWHelxhP%2FOc%3D
6. SICP/DNCP — certificados 2017/2019 (búsqueda web, dominio contrataciones.gov.py): C.C. CO-12006-17-145811 (23-10-2017); C.C. CD-23015-19-183562 (17-12-2019); C.C. CO-23015-19-174087 (10-07-2019); actas SBE SET Código SICP 1805: SBE 393034 (30-06-2021), SBE 292660 (17-09-2015), SBE 323916 (31-03-2017).
7. MEF — Proyecto de Ley de Presupuesto 2026/2027, Entidad 23-40 DNIT: http://www.hacienda.gov.py/sites/default/files/2025-08/23.40%20Direcci%C3%B3n%20Nacional%20de%20Ingresos%20Tributarios_1.pdf y http://www.hacienda.gov.py/sites/default/files/2026-08/23.40%20Direcci%C3%B3n%20Nacional%20de%20Ingresos%20Tributarios_0.pdf
8. enplazo.app — DESCARTADA (afirma vigencia 01-05-2023, contradictoria con la promulgación 04-08-2023 y el Decreto 82/2023): https://enplazo.app/dnit-ex-set-paraguay.html

**Locales (solo lectura):**
9. `~/workspace/snt-taxonomia/datasets-nuevos-dominios/estado/slim/dncp_2022/records.csv` (29.607 procesos), `parties.csv`, `pla_bud_budgetBreakdown.csv` — comprador 392 (147 tenders; por año 2017: 1, 2018: 2, 2019: 9, 2020: 22, 2021: 26, 2022: 34; 53 sin fecha), comprador 1805 (0 tenders), fuentes presupuestarias 12-06 (MEF) y 23-15 (DNA).
10. `~/workspace/snt-taxonomia/datasets-nuevos-dominios/estado/mef-api/salida/mef_pgn_entidad_2023.csv` (23-15 DNA, sin 23-40) y `mef_pgn_entidad_2024/2025/2026.csv` (23-15 DNA RUC 80029222-7 + 23-40 DNIT).
11. `~/workspace/snt-taxonomia/estado-snt.md:138-144` (ficha DNIT, leída, NO modificada) y `estado-snt-verificacion.json` (`top10_b_R`: `["DNCP-SICP-CODE-392", "Dirección Nacional de Ingresos Tributarios (DNIT)", 7.107, 0.748, 9, 1.08]`).
12. `~/workspace/snt-taxonomia/auditoria-terminos/INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` §1.3 y §5.1 (C-16).

**Búsqueda sin resultado:** no se encontró documento público de la DNCP con historial de códigos de entidad ni política de rebautizo (búsquedas: "DNCP SICP código 392", "código entidad DNCP 392", "23-40 Dirección Nacional de Aduanas presupuesto"). La evidencia del rebautizo es conductual (certificados SICP + bulk compilado), suficiente para la conclusión sobre la serie, no para fechar el código 392 en sí.
