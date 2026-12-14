# Protocolo de la prueba de conmensurabilidad del polo (exploratoria) — 2026-12-14

**Estado: EXPLORATORIO.** Se escribe y se commitea **antes** de calcular
cualquier b de las construcciones de abajo. Las series ya se vieron (E3, E4,
Energía, EFIPEM, Finanzas-mundo, B y A2 están en el corpus v7); los b de C1,
C2 y C3 no se han calculado. Esta prueba va antes de cualquier preregistro de
«dos regímenes» y no lo sustituye. El orden se acredita solo con la historia
de git.

## 1. Motivo

En E3 y E4, R es el **acumulado** de casos del país durante 60 días desde el
primer día con ≥ 100 casos (`rc1_superlineal.py`,
`prueba_friccion_dominios_nuevos.py`). Un acumulado no baja y la ventana
empieza en pleno crecimiento, así que **b ≥ 0 por construcción**. Los demás
dominios usan R = cociente (hub/nodo o cuota) y se miden en todo su período.
El «polo sin fricción» del corpus v7 (E3, E4) podría ser un artefacto de esa
medición.

## 2. Construcciones

### 2.1 C3 — nivel de incidencia del nodo (E3, E4) · entra en la regla

- Casos nuevos = diferencia diaria del acumulado de OWID (con el acumulado
  rellenado hacia delante, como en la receta de E3), media móvil de 7 días;
  solo días con valor > 0 (las correcciones negativas quedan fuera).
- Ventanas móviles de **60 días con paso de 30** sobre la serie completa de
  cada nodo: la ventana k empieza en s + 30k, con s = primer día del nodo con
  ≥ 100 casos acumulados, mientras la ventana quepa entera en la serie.
- Dentro de cada ventana, t = posición del día en la ventana (1..60); se
  ajusta R(t) = a·t^b por MCO log-log sobre los días positivos. Ventana válida
  con ≥ 30 días positivos.

### 2.2 C2 — nivel del nodo en los dominios institucionales · entra en la regla

Misma MCO log-log; t = posición del año en la ventana (1..W); ventana válida
con ≥ 70 % de años con dato positivo.

| Dominio | Nodos | Nivel | Período | Ventana / paso |
|---|---|---|---|---|
| Energía | los 192 de v7 | generación eléctrica del país (TWh, OWID) | 2000–2024 | 10 años / 5 (2000–09, 2005–14, 2010–19, 2015–24) |
| EFIPEM | los 31 estados | ingresos totales de nivel Tema, **deflactados con el INPC** (media anual de los índices mensuales) | 2003–2023 | 10 años / 5 (2003–12, 2008–17, 2013–22) |
| Finanzas-mundo | los 143 de v7 | NPL % del Banco Mundial | 2010–2024 | 8 años / 3 (2010–17, 2013–20, 2016–23) |
| B | los 446 pares de v6 | PIB per cápita del nodo (Maddison 2020) | años del par | 20 años / 10, desde el primer año del par |
| A2 | los 1 704 pares de v7 | población de la ciudad nodo (WUP 2018) | 1950–2018 | 20 años / 10 (1950–69 … 1990–2009) |

Declaraciones:
- **INPC:** archivo de datos abiertos del INEGI
  `inpc_indicador_mensual_csv.zip` (descargado el 2026-12-14, versionado en
  `reconstruction_real/data/conmensurabilidad_polo/`, SHA-256 abajo). Cubre de
  2003-01 a 2024-07; solo hay año completo de 2003 a 2023. **Limitación:**
  EFIPEM 1989–2002 y 2024–2025 no se pueden deflactar con esta fuente y quedan
  fuera de C2. Como descriptivo se reporta EFIPEM nominal 1989–2025 (no entra
  en la regla).
- **Finanzas-mundo:** NPL % es una **tasa** (préstamos morosos sobre cartera),
  no un nivel; es lo más cercano a un nivel del nodo que tiene el dominio.
- **B:** el PIB per cápita es un nivel por habitante, no un total.

### 2.3 Descriptivos, con su sesgo declarado (no entran en la regla)

- **C1 — cociente con hub fijo (E3, E4):** R = acumulado_hub / acumulado_nodo
  en las fechas de la ventana de cada nodo. **Sesgo al revés:** el hub COVID
  (China) se aplana desde febrero de 2020 y los nodos crecen después, y en
  mpox el hub pasa su pico antes que los nodos: hub/nodo baja por construcción
  (b < 0 forzado).
- **R original (acumulado del país, E3 y E4):** b ≥ 0 por construcción (§1).
- **Ventana de arranque** (60 días desde el primer día con ≥ umbral; t =
  1..60; mismos ajustes): C1, R original y C3, con **umbral 100** (análisis
  como E3/E4) y **umbral 1000** como sensibilidad. Se reporta cuántos nodos
  quedan con cada umbral.
- **Ventanas móviles de C1 y de la R original** con el mismo esquema que C3.
- **Ventanas móviles de la R original** (el cociente del corpus) en Energía,
  Finanzas-mundo y B, con las ventanas de §2.2 (B: PIB per cápita hub/nodo de
  Maddison).
- **C2 en el período completo** de cada dominio (sin ventanas), y EFIPEM
  nominal 1989–2025.

### 2.4 Hubs y nodos (fijados antes de calcular)

| Epidemia | Hub con umbral 100 | Hub con umbral 1000 |
|---|---|---|
| COVID (E3) | China (≥ 100 el 2020-01-19) | China (≥ 1000 el 2020-01-26) |
| mpox (E4) | Canadá (≥ 100 el 2022-05-23) | Estados Unidos (≥ 1000 el 2022-06-27) |

En mpox la primera fila en llegar a los dos umbrales es «World», que no es un
país y se descarta.

**Nodos:** los casos del corpus (E3: 234 de `dominio_E3_series_crudas.csv`;
E4: 59 de `friccion_dominios_nuevos_casos.csv`) **menos el hub y menos los
agregados**, que contienen al hub: en E3, «European Union (27)» y los cuatro
grupos de ingreso de OWID; en E4, «World». Kosovo se queda. El mismo conjunto
de nodos se usa en C1, C3 y la R original. Con umbral 1000 entran solo los
nodos que llegan a 1000 y tienen sus 60 días completos.

## 3. Métricas

Por dominio y construcción, sobre todos los ajustes válidos (en ventanas
móviles, la unidad es el par nodo-ventana):

- n de ajustes y de nodos, **mediana de b, % b < 0, % b ≥ 1**;
- DW y ρ = 1 − DW/2 medianos, significativos nominales, cotas AR(1) de
  `corregir_corpus` entre estimables y Newey-West (`fit_powerlaw` de
  `code/snt_utils_v32.py`);
- por ventana (índice k en las epidemias; años en los institucionales): n,
  mediana de b y % b < 0. Pregunta descriptiva: **¿el polo es solo la fase de
  arranque?** (ventana k = 0 frente a k ≥ 1).

## 4. Regla de lectura (fijada antes de calcular)

- **Firma del polo:** mediana de b ≥ 0.25 **y** % b < 0 ≤ 10 %, calculadas
  sobre todos los ajustes válidos de las ventanas móviles del dominio.
- **Condición 1:** con **C3**, E3 y E4 cumplen la firma, **cada una por
  separado**.
- **Condición 2:** con **C2**, **ningún** dominio institucional (Energía,
  EFIPEM deflactado, Finanzas-mundo, B, A2) cumple la firma.
- **Veredicto:** «real» si se cumplen las dos; «artefacto» si fallan las dos;
  «mixto» si falla exactamente una.
- Los descriptivos de §2.3 (C1, R original, arranque, umbral 1000, EFIPEM
  nominal) se reportan aparte y **no cambian la regla**.

## 5. Insumos (SHA-256)

```
21869b75d0e466f3e4a7d1bfc370fa1705e64e51bfb8739d561efaaa62e1473d  data/owid_covid_casos_totales.csv.gz
bc7d9ca5476448d62fd201e07a2af5e7519cda227730e38c0c0f2bd41b3c41c0  data/owid_mpox_casos_totales.csv.gz
d3d1100c55d57b44810871c4461efeae70a338bf8e6c8401233db70b7c806177  reconstruction_real/data/dominio_E3_series_crudas.csv
a6577637b9e9187ee286c64d0dcf1eace817f3065ad443170c53c2a91cdccedf  reconstruction_real/data/friccion_dominios_nuevos_casos.csv
9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de  reconstruction_real/data/energia/owid_energy.csv
5e9667e98dc2672919184e1cdb8f1b22c3f2d367713983c56a55e4547aedcab6  reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv
cf55a8841bd870e95178b53fb36bd65cda86fcf771099abd347e6ad00f081338  reconstruction_real/data/energia/h3e/resultado_2026-12-14_detalle_principal.csv
c1d00984c1eb244805f2f3af20be291c90a4076ca3bd5f4302b96ab4e61a4cac  reconstruction_real/data/efipem/efipem_estatal_anual_1989_2025.zip
7b8d843d0ba96b215b1f0e626cb81f66f9b516428bbb8fdf4eb26879f897e18b  reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-valores.csv
13451cb8bc22d843060c98f681d3756ef8172969649dd857edf2272b9eac7c23  reconstruction_real/data/corpus_v7/wb_FB.AST.NPER.ZS_2010_2024_2026-12-14.json.gz
44ac615da80ab54c5b0bbbba5bf9a5320cfc472bcf318fcfcb4c0510cac1cba7  reconstruction_real/data/corpus_v7/wb_paises_2026-12-14.json.gz
1c0b15ae4b78d54134d3c781e361784ee06c8519762ca6ceb45ef65fc31d54c0  data/maddison_mpd2020.csv
28f76810af93962790449a180402009251bcbc285b3d386f2d83d2f4c63c642d  reconstruction_real/data/dominio_B_corregido_ar1_v32.csv
8eb47691607e7e9a3cafb0c3049d3dff51b4c6bd8c1927c8eb11398baf2d0665  data/wup2018_aglomeraciones_1950_2018.csv.gz
dc1aeb86aed8bfcbbc4661a3da385b67fb074f8d5c62bd53df22752d54ae24af  reconstruction_real/data/conmensurabilidad_polo/inegi_inpc_indicador_mensual_csv_2026-12-14.zip
```

El INPC se versiona en el mismo commit que este protocolo (archivo sin
modificar; términos de libre uso del INEGI, como EFIPEM).

## 6. Salidas

- `reconstruction_real/code/conmensurabilidad_polo.py`: verifica los SHA,
  construye todo lo anterior y escribe el log; dos corridas deben dar salidas
  idénticas byte a byte.
- `reconstruction_real/data/conmensurabilidad_polo/`: ajustes por
  nodo-ventana, resumen por dominio y construcción, tabla por ventana,
  veredicto (`resultado.json`) y log.
- Resultado en `reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_<fecha>.md`,
  resumen en `docs/DOMINIOS.md` y claims de las cifras.

## 7. Lo que este protocolo no permite

- Cambiar construcciones, ventanas, umbrales, hubs, nodos o la regla después
  de ver los resultados sin una adenda fechada.
- Leer el veredicto como prueba confirmatoria de «dos regímenes»: solo decide
  si vale la pena preregistrarla y con qué medición.
