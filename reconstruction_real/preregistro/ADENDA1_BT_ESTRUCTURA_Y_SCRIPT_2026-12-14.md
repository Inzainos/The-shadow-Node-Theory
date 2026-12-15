# Adenda 1 al preregistro b(t) — estructura de las fuentes y script sellado

**Responde a:** §7, paso 2 de `PREREGISTRO_BT_2026-12-14.md` (sello `d6d5290`), con los dominios 1–3 de la Adenda 0 (`5dd4c4c`).
**Fecha:** 2026-12-14 (hora de México; las descargas están en UTC).
**Estado:** se escribe antes de calcular nada en los dominios de prueba.

Para preparar esta adenda solo se inspeccionó la disponibilidad: qué celdas están vacías o llenas, los periodos, las etiquetas de nodo y los nombres de columna. No se convirtió ningún valor; la §5 dice cómo se comprueba. La única excepción es el valor de la OPS ya declarado en la Adenda 0, que no pertenece a ningún dominio vigente.

## 1. Archivos de entrada

Están en `reconstruction_real/data/bt/fuentes/`. El script verifica estos SHA-256 antes de leer.

| Clave | Archivo | Bytes | SHA-256 | Descarga (UTC) | Origen |
|---|---|---|---|---|---|
| `flunet` | `flunet/flunet_VIW_FNT_2009_2010_2026-12-14.csv` | 1 751 343 | `1b5f94adfce08e2d3aae7c03b58e6be0eccc856782eb3136fd9a48bd11b584d7` | 2026-12-15 03:11 | OMS FluNet, `https://xmart-api-public.who.int/FLUMART/VIW_FNT` con `$format=csv` y `$filter=ISO_YEAR ge 2009 and ISO_YEAR le 2010` |
| `ebola` | `ebola/rowca_data_ebola_public_2026-12-14.xlsx` | 1 955 645 | `2d679a31a66f912da93fe0bd73da82a3c36b0d1143b1fcc298bc921d5f28f9f2` | 2026-12-15 03:11 | HDX `rowca-ebola-cases` (OCHA ROWCA), recurso «Data Ebola (Public).xlsx» |
| `colera_yemen` | `colera_yemen/yemen_colera_gobernacion_2026-12-14.csv` | 180 155 | `c894bd043c2d2d92b613c9a05b34dbdb5aaa7582b5145e6ed8a568d3c94aff13` | 2026-12-15 03:11 | HDX `yemen-cholera-outbreak-daily-epidemiology-update` (OMS), recurso «Yemen Governorate Level Cholera Epidemiology Data.csv» (hoja de Google publicada, `gid=0`) |
| `wb_internet` | `bancomundial/wb_IT.NET.USER.ZS_1960_2025_2026-12-14.json.gz` | 102 223 | `48b7bac963d7e400589fca22d6ddd947cfd21aaa8998f9538c90fd747b2f9095` | 2026-12-15 02:58 | API del Banco Mundial, indicador `IT.NET.USER.ZS` (UIT), 1960–2025 |
| `wb_movil` | `bancomundial/wb_IT.CEL.SETS_1960_2025_2026-12-14.json.gz` | 98 707 | `38ae6f880e83a8386b4b8d4728a7147888cfaa7425835b5f66dd6dbaf6c431d3` | 2026-12-15 02:58 | API del Banco Mundial, indicador `IT.CEL.SETS` (UIT), 1960–2025 |
| `wb_paises` | `bancomundial/wb_paises_2026-12-14.json.gz` | 9 982 | `eabe1f6f99afb9fed543a0143b294b54e0e90961d378c2198ef8b1f7b5c3657a` | 2026-12-15 03:05 | API del Banco Mundial, metadatos de país (para separar agregados) |
| `bea` | `bea/SAGDP9__ALL_AREAS_1997_2025.csv.gz` | 522 917 | `e58e7e16aa0dce432bfff70c66e712f84471e8c1058dc6022e1918e075fb9d8b` | 2026-12-15 02:58 | BEA, `https://apps.bea.gov/regional/zip/SAGDP.zip`, miembro `SAGDP9__ALL_AREAS_1997_2025.csv` |
| `ibge_pib` | `ibge/ibge_5938_v37_N3_2026-12-14.json` | 13 991 | `aa5693cc62117fb4cff8172ab0923a721f7ea25199c40c74a0c56b8fb8fe700d` | 2026-12-15 02:58 | IBGE, API `servicodados`, tabla 5938, variable 37, nivel N3 (UF) |
| `ibge_deflactor` | `ibge/ibge_6784_v9811_N1_2026-12-14.json` | 592 | `e505eb8f0c01b96dbdcc9ac00d82dcba6d76a1992c2684214e788fee7eba7710` | 2026-12-15 02:58 | IBGE, API `servicodados`, tabla 6784, variable 9811, nivel N1 (Brasil) |

**Compresión.** Los `.json.gz` del Banco Mundial y el `.csv.gz` del BEA se hicieron con gzip determinista (`mtime = 0`) sobre el archivo tal como se descargó. Los SHA de lo descargado:

| Archivo descargado | Bytes | SHA-256 |
|---|---|---|
| `SAGDP.zip` | 10 381 511 | `3d3c5bc7bd243138cd4ec07d6f5e862bdb533683a538c3a6db61aa2fbc7085ef` |
| Miembro `SAGDP9__ALL_AREAS_1997_2025.csv` | 1 771 130 | `90190e5dd796532623055d64dc1481c9c789301a4a12074e7be58f2390fac7bf` |
| JSON `IT.NET.USER.ZS` | 4 099 165 | `1c2eba862b0ab9c0523e793297b505be530c825bf63b18c7f6ae73bbf44c1ca7` |
| JSON `IT.CEL.SETS` | 3 689 275 | `e06fcdb8e7937d518f6091cb0bc5668e66e8de7acf25ac72dd2a7e973dcba275` |
| JSON de países | 113 954 | `ba006d57b1fb243ff5a6d13a9fd1283e0a758ab6750cc4159eebbd454a98b462` |

El zip completo del BEA no se versiona (10 MB); solo se versiona el miembro usado.

**Archivos auxiliares versionados.** No los lee el script:

| Archivo | Bytes | SHA-256 |
|---|---|---|
| `ebola/hdx_metadatos_rowca-ebola-cases_2026-12-14.json` | 5 351 | `c03b8763180d04334556323595f2b95fe66cd85c8fa6871429c50c8462763976` |
| `colera_yemen/hdx_metadatos_yemen_2026-12-14.json` | 9 785 | `53cc97e3dd5945329d2e085277e9e9f9e0e3205a96a1efde9b9c0697a747a64c` |
| `colera_yemen/yemen_colera_codebook_2026-12-14.csv` | 1 170 | `276ad35ca5d116ed26a547ccf14d21bf2c4b7ba7be356e7e39041ff0e4826395` |

## 2. Licencias y qué se versiona

| Fuente | Licencia o términos | Se versiona |
|---|---|---|
| Ébola (HDX/OCHA) | Dominio público / CC0, según los metadatos de HDX | archivo |
| Cólera Yemen (HDX/OMS) | CC BY-IGO, según los metadatos de HDX | archivo |
| Banco Mundial (UIT) | CC BY-4.0, según los metadatos del indicador | archivo |
| BEA | Dominio público (obra del Gobierno de EE.UU.) | archivo |
| IBGE | Datos abiertos, con cita de la fuente | archivo |
| FluNet (OMS) | Términos y condiciones de datos de la OMS (ver abajo) | solo SHA |

La página de FluNet no nombra una licencia y remite a los «Terms and conditions» de datos de la OMS. Esos términos:

- permiten usar, reproducir y distribuir los datos solo «for public health purposes»;
- mantienen el copyright en la OMS;
- prohíben «sell or otherwise transfer the Datasets … to any third party».

Un depósito público en GitHub y Zenodo no encaja con seguridad en ese permiso. Por eso, según la regla de licencias de §3 del preregistro, de FluNet se versiona solo el SHA-256 y la consulta exacta, que también están en `bt_prueba.SOLO_SHA`. El archivo está en `.gitignore`.

La descarga queda reproducible con:

```
curl -G -o flunet_VIW_FNT_2009_2010_2026-12-14.csv \
  'https://xmart-api-public.who.int/FLUMART/VIW_FNT' \
  --data-urlencode '$format=csv' \
  --data-urlencode '$filter=ISO_YEAR ge 2009 and ISO_YEAR le 2010'
```

Si la OMS cambia filas históricas, el SHA no coincidirá y el script se detiene; cualquier sustitución iría por adenda.

Para la cita, la OMS pide: «WHO, FluNet, año, fecha de acceso», con reconocimiento a los países que aportan los datos (los laboratorios del GISRS).

## 3. Estructura y reglas de lectura

Las reglas se fijaron mirando solo etiquetas, columnas y celdas vacías o llenas.

### 3.1 Gripe A(H1N1)pdm09 (FluNet)

- **Columnas:** `COUNTRY_CODE` (ISO3), `COUNTRY_AREA_TERRITORY`, `ISO_YEAR`, `ISO_WEEK`, `ORIGIN_SOURCE`, `AH1N12009`.
- **Filas:** 9630.
- **Origen de la muestra:** valores `NOTDEFINED` y `SENTINEL`. Hay 36 semanas-país con dos filas, una por origen. Se suman: la celda es vacía si todas las partes lo están y, si no, es la suma de las no vacías.
- **Celdas vacías:** 1094 de `AH1N12009`.
- **Nodo = país (ISO3).** Los códigos que empiezan por `X` (X09 Inglaterra, X11 Irlanda del Norte, X12 Escocia) son subnacionales y quedan fuera. En 2009–2010 FluNet no trae fila `GBR`, así que el Reino Unido no entra.
- **Calendario:** 2009-SE01 a 2010-SE52, 105 semanas ISO (2009 tiene semana 53).
- **Acumulado para el nacimiento:** la suma de las positivas del periodo hasta esa semana.

### 3.2 Ébola, África Occidental (ROWCA)

- **Hoja:** «ROWCA Ebola All Sec Review». Columnas `Country`, `Localite`, `Category`, `Value`, `Date`, `Sources`, `Link`; 58 635 filas.
- El xlsx se lee como XML crudo; ningún número pasa por una biblioteca que lo convierta.
- **Filas usadas:** `Country` ∈ {Guinea, Liberia, Sierra Leone} y `Category = "Cases"`. Es el acumulado de confirmados, probables y sospechosos por fecha de informe.
- **Nodo:** `País: localidad`, con la localidad normalizada (NFKD, sin acentos, minúsculas, espacios colapsados).
- **Etiquetas que quedan fuera** (10 en total):

  | Etiqueta | Motivo |
  |---|---|
  | `national` (×3) | total nacional |
  | `western area` | agregado de Western Area Rural + Urban |
  | `freetown` | ambigua con Western Area Urban |
  | `port` | etiqueta truncada |
  | etiquetas que empiezan por `(`, o contienen `,` o ` and ` (×4) | varios distritos juntos |

  La regla «`lofa county` asignada a Guinea» no tuvo aplicación en la categoría `Cases`.
- **Filas sin fecha:** quedan fuera, con su número de fila.
- **Fechas:** son números de serie de Excel (origen 1899-12-30).
- **Resultado:** 61 nodos (Guinea 32, Liberia 15, Sierra Leona 14).
- **Calendario:** 2014-SE01 a 2016-SE13, 118 semanas ISO. Los informes de la hoja llegan hasta 2015-SE13; las ventanas que pasan de ahí quedan sin datos y no cuentan.

### 3.3 Cólera, Yemen

- **Columnas:** `Date` (ISO), `Governorate`, `Cases` (acumulado desde el 27-04-2017, según el codebook), `COD Gov English`, `COD Gov Pcode`.
- **Filas:** 2914, en 136 fechas de informe.
- **Nodo:** `YE` + pcode. Las etiquetas con pcode `#N/A` son Moklla y Say'on, las dos mitades en que los boletines de la OMS dividen Hadramaut (YE19). Quedan como nodos con su etiqueta.
- **Resultado:** 22 nodos (20 con pcode, más Moklla y Say'on). Tras la asignación de clave no hay pares nodo-fecha duplicados.
- **Calendario:** 2017-SE14 a 2018-SE52, 91 semanas. Los informes van del 2017-05-22 al 2018-02-18.

### 3.4 Fuentes acumuladas (ébola y cólera)

Se aplica la regla de la Adenda 0 §3:

- El valor de la semana es el del último informe de esa semana ISO, ordenando por (fecha, orden en el archivo). Si una fecha se repite, gana la última fila del archivo.
- La incidencia de la semana `w` es `acumulado(w) − acumulado(w−1)` solo si ambas semanas tienen informe. Si no, falta; no se interpola.
- Una incidencia negativa es faltante.
- La incidencia de la primera semana del calendario es faltante.
- Para el nacimiento cuenta el acumulado de la propia fuente.

### 3.5 Nacimiento semanal (preregistro §1.2)

El nacimiento es la primera semana con incidencia finita y > 0 en la que el acumulado llega a ≥ 100.

### 3.6 Dominios anuales

- **Internet y móvil (Banco Mundial):**
  - Nodo = país ISO3.
  - Quedan fuera las filas sin ISO3 (5) y los agregados (44). Los agregados son las economías cuya región, en la metadata de países del Banco Mundial, es «Aggregates».
  - Las suscripciones móviles empiezan con ceros en los primeros años; un cero es faltante (≤ 0, §1.1), y el nacimiento es el primer año > 0.
- **PIB real, EE.UU. (BEA SAGDP9):**
  - `LineCode = 1` (All industry total), en dólares encadenados de 2017.
  - Nodo = FIPS de estado (50 estados y DC).
  - Quedan fuera el total de EE.UU. (`00000`) y las regiones BEA (`≥ 90000`), 9 en total.
  - Las marcas `(D)`, `(NA)`, `(NM)`, `(L)`, `(X)`, `(S)` son vacías.
- **PIB real, Brasil (IBGE):**
  - El PIB nominal por UF (27) se divide entre el índice del deflactor implícito nacional.
  - El índice se encadena con 2002 = 1, a partir de la variación anual (%) de la tabla 6784.
  - Un año sin deflactor queda faltante.
- **Calendario anual:** del primer al último año con alguna celda llena en el dominio.

  | Dominio | Calendario |
  |---|---|
  | Internet | 1990–2025 |
  | Móvil | 1960–2024 |
  | BEA | 1997–2025 |
  | IBGE | 2002–2023 |

### 3.7 Disponibilidad

La tabla nodo por nodo está en `data/bt/estructura/estructura_nodos.csv` (SHA-256 `6d2fd7d017364c5768cb3f039695adb8d9eacb18b6845914573dd94f6e5f7a5b`). El log está en `estructura_log.txt`.

«Cota» es el número de nodos con ≥ 3 ventanas que cumplen el mínimo de puntos, contando como t = 1 la primera celda llena. Es una cota superior, porque el nacimiento real exige valores.

| Dominio | Nodos | Fuera por regla del lector | Cota de nodos aptos | Periodos |
|---|---|---|---|---|
| 1 Gripe | 123 | 3 | 110 | 105 semanas |
| 2 Ébola | 61 | 10 | 54 | 118 semanas |
| 3 Cólera | 22 | 0 | 22 | 91 semanas |
| 4 Internet | 217 | 49 | 201 | 36 años |
| 5 Móvil | 217 | 49 | 210 | 65 años |
| 6 PIB EE.UU. | 51 | 9 | 51 | 29 años |
| 7 PIB Brasil | 27 | 0 | 27 | 22 años |

## 4. Reglas de implementación que el preregistro no fijaba

1. **Celda no numérica.** Antes de convertir se quitan las comas de miles y los espacios. Una celda no vacía que aun así no es un número cuenta como faltante. Se cuentan por dominio (`celdas_no_numericas` en `resumen_dominios.csv` y `resultado.json`). En FluNet, si una de las partes sumadas no es número, la semana es faltante.
2. **«La misma réplica para todos» (§4).** La réplica `r` de cada nodo sale de un solo generador (`default_rng(20261214)`), recorriendo los dominios en el orden de §3 y los nodos por código ordenado. Cada nodo saca su matriz de bloques de 2000 × n.
3. **Bootstrap.**
   - Las réplicas son `y* = ajuste + residuo[índices de bloque]` y se calcula `d*` con los mismos pesos lineales de ventanas que el `d` observado.
   - El ajuste es la ley de potencia constante, por OLS sobre los puntos válidos.
   - Los puntos de una réplica son los puntos válidos del nodo, en orden.
4. **Permutación de H-bt2.** Usa un generador aparte con la misma semilla, así no depende del número de sorteos del bootstrap.
5. **§5.1.** Además de la fracción de nodos que prefieren la logística, se reporta la mediana de `d` en los que la prefieren y en los que no.
   - La logística se ajusta con `scipy.optimize.curve_fit` (valores iniciales: K = máximo, r = 0,1, t0 = mediana de t; 20 000 evaluaciones).
   - Si no converge, se reporta como NaN y el nodo cuenta como «prefiere potencia».
6. **§5.2 hub.**
   - El hub es el nodo con mayor suma del nivel (incidencia en las semanales) en todo el calendario. Si hay empate, gana el código menor.
   - Para cada nodo distinto del hub se calcula `d` del cociente hub/nodo en las ventanas del nodo, con t desde el nacimiento del nodo.
   - Se reporta la mediana por dominio. Es descriptivo.
7. **§5.3 entrenamiento.** Va después de la corrida confirmatoria, con las mismas funciones de `bt_prueba.py` importadas sobre las series de entrenamiento que ya están en el repositorio. Su script se registra con su SHA en la Adenda 2. Es exploratorio y está declarado como visto.
8. **Resultados que se escriben:** `por_nodo.csv`, `por_ventana.csv`, `resumen_dominios.csv`, `resultado.json` y `corrida_log.txt`.
   - El log incluye el DOI del release, el SHA del script y el de cada entrada.
   - La corrida se repite una vez en otra carpeta; los dos `resultado.json` deben ser idénticos.

## 5. Script y pruebas

- **Script:** `reconstruction_real/code/bt_prueba.py`, 34 790 bytes.
  - **SHA-256 `4404600fe56a0c4c40fcf5740da504c6ce1fe8eb11e52913369fc8295aff95cb`**. Es el que figura en `estructura_log.txt`.
  - La corrida (`correr`) exige `--doi 10.5281/zenodo.…` del release v2.9.0 y verifica todas las entradas.
  - Cualquier cambio en el script después de este sello va por adenda.
- **`reconstruction_real/tests/test_bt_prueba.py`** (SHA-256 `4fe6301829c9074638f1d1450bc7456b5673f277b3ac473c8c825db05eed252d`). Corre sobre los archivos reales.
  - `Celda.valor()` es el único punto de conversión. La prueba lo sustituye por uno que aborta y corre `estructura` en todos los dominios con archivo: si algo convierte un valor, falla.
  - Un control comprueba que el guardia sí detecta una conversión (leer el deflactor aborta).
  - También comprueba:
    - los SHA de las entradas;
    - que una `Celda` no se convierte con `float()` ni `int()` y que su texto no muestra el valor;
    - los largos de los calendarios ISO;
    - que la corrida sin DOI se detiene.
  - En la CI, sin FluNet, el SHA de FluNet se salta y la estructura corre en los otros seis dominios.
- **`reconstruction_real/tests/test_bt_maquinaria.py`** (SHA-256 `1c55a91364a37a6bf7673d1f26fb999fa9cd2e7962292f871f60ec8aa4dbccdd`). Usa series construidas: no son datos ni sostienen claims.
  - Comprueba la aritmética:
    - las ventanas completas con el mínimo de puntos;
    - `b_k` igual a la pendiente OLS;
    - `d = 0` en una ley de potencia exacta y `d < 0` si `b` decae;
    - los bloques móviles;
    - la prueba de signos exacta;
    - el desempate del centroide;
    - el tratamiento de celdas no numéricas.
  - Corre `correr` de punta a punta con tres dominios construidos (sustituyendo lectores, réplicas = permutaciones = 50) y verifica que dos corridas dan el mismo `resultado.json`.
- **Comprobación de calibración** (no versionada). Con 200 dominios construidos de 15 nodos cada uno (ley de potencia con ruido AR(1), φ = 0,5, 60 semanas, 400 réplicas), la `p` por dominio fue < 0,05 en el 6 % de los casos y < 0,10 en el 11,5 %, con media 0,51. El nulo de bloques está aproximadamente calibrado.

## 6. Lo que no cambia

H-bt1 y H-bt2, las reglas de decisión (≥ 5 de 7; azar 1/7), la semilla, las réplicas, las ventanas, el orden de trabajo (§7) y los dominios de la Adenda 0.

El siguiente paso es el release v2.9.0. La corrida única se hace solo después de que el registro de Zenodo esté confirmado.
