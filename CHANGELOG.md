# Registro de cambios (Changelog)

Todas las versiones relevantes de **Shadow Node Theory (SNT)** se documentan en
este archivo. El formato se basa en [Keep a Changelog](https://keepachangelog.com/es/1.1.0/)
y el proyecto sigue [Versionado Semántico](https://semver.org/lang/es/).

Las fechas corresponden a la integración de cada versión en la rama `main`.

## [No publicado]

### Portada del README (2026-12-24)

- Portada nueva: banner propio (claro y oscuro), insignias (release, DOI de todas las versiones, CI, cifras verificadas, marco v34, SSRN, licencias), índice rápido, resumen de 30 segundos y **mapa de evidencia** con el estado de cada hipótesis tal como lo reportan las auditorías y preregistros. Ninguna cifra ni veredicto cambia.
- Tres figuras nuevas en `figures/readme/`, generadas desde datos versionados por `generar_figuras_readme.py` (reproducibles byte a byte): distribución de `d` por dominio de la corrida única de b(t) (`reconstruction_real/data/bt/corrida/por_nodo.csv`), composición de la tela (`claims.yaml`) y releases de 2026 con DOI.
- La cabecera pierde el DOI en texto plano (pasa a insignia); sigue declarando `v2.9.0`, como pide la prueba de metadatos.
- Sección en inglés: se retira «Layer 5 — Simatic cloth», que contradecía al propio README (la vista cimática es una analogía de forma, no una capa de la teoría).

### Reorganización de la SNT: mapa de estatus (borrador, 2026-12-23)

- `docs/REORGANIZACION_SNT_2026-12-23.md`: clasifica cada pieza de la teoría en núcleo, abierta o retirada, con su evidencia y sus límites, los antecedentes bibliográficos y las decisiones pendientes del autor. No cambia el marco v34, ninguna etiqueta ni ningún resultado.
- `reconstruction_real/audits/ADITIVIDAD_DOMINIO_B_2026-12-23.md`, con script, CSV y prueba: en los 446 pares de B, `b` es exactamente la pendiente del hub menos la del nodo. Salen de 103 países y un número por país reproduce el 98.0 % de su variación. Los `b` publicados no cambian; `b` no mide una relación.
- Precisa dos lecturas: H-bt1 se midió sobre el nivel del nodo, no sobre `R(t)`, y el hazard positivo se respaldó en cripto y en bancos (cualquier fin), pero no en npm.

### Documentación al día (2026-12-23)

- Índices nuevos: `reconstruction_real/preregistro/README.md` (cada documento con el primer release que lo contiene) y `docs/README.md`. `reconstruction_real/audits/README.md` lista ahora todos los informes; faltaban 25.
- `README.md`: agrega a la postura de evidencia `b ⊥ Δ`, el hazard (no respaldado en npm), la aditividad de `b` en B y el ASI en cripto (no pasa).
- `README.md`: lo genómico se describe como lo concluye su propio manuscrito, una señal amplia y no un diagnóstico. `README.md`, `AGENTS.md` y `CLAUDE.md` enlazan su repositorio, que figuraba como pendiente de crear.
- `docs/HISTORIA.md`: cuatro enlaces rotos corregidos.

### ASI de mercado, Paso 0 (exploratorio, 2026-12-22): no pasa

- `docs/PROTOCOLO_ASI_PASO0_2026-12-22.md` (commit propio anterior a cualquier cálculo): datos de Binance hasta 2025-12-31, 22 cortes trimestrales (2020-06-30 a 2025-09-30), pares USDT con 151 cierres seguidos sin BTC, predictores al corte (ASI de `delta/asi_market.py` sin cambios, `1 − R²`, volatilidad de 90 días y caída previa), resultado = peor tercio del rendimiento a 3 meses, y criterio de paso doble con bootstrap por trimestre. El autor descartó antes el diseño A (colapso de 99 %) porque los colapsos se concentran al final del periodo, la caída previa sola los separa casi por completo y las caídas grandes dependen de BTC.
- `reconstruction_real/code/asi_paso0.py` (SHA-256 `b95ea8ba…5539f`, confirmado antes de correr): modo `estructura`, sin precios posteriores a ningún corte, y modo `correr`, corrido una sola vez. Salidas en `reconstruction_real/data/asi_paso0/`.
- **Veredicto: no pasa** (`reconstruction_real/audits/RESULTADOS_ASI_PASO0_2026-12-22.md`). El ASI no supera a `1 − R²` en AUC medio (+0.011, IC95 −0.015 a +0.037) ni mejora fuera de muestra el modelo `1 − R² + volatilidad + caída` (+0.0004, IC95 −0.013 a +0.014). Las dos sensibilidades dan lo mismo. El efecto va al revés de la hipótesis: un ASI alto se asocia con un poco más de probabilidad de caer en el peor tercio (AUC medio 0.449; `1 − R²`, 0.437).
- Consecuencia fijada en el protocolo: el ASI queda descriptivo en Delta y no se sella ningún preregistro (`delta/README.md`).
- `delta/README.md` y las cabeceras de `delta/demo_delta.py`, `reconstruction_real/tests/test_delta_asi.py` y `reconstruction_real/code/asi_mercado_exploracion.py` ya no anuncian ninguna prueba retrospectiva ni confirmatoria del ASI. RESULTADOS agrega la definición del autor de los 48 colapsos del diseño A, reproducida exacta.
- Prueba `test_asi_paso0.py`: recalcula desde los CSV los AUC por corte, las medias y el veredicto, y comprueba los SHA y que ninguna fecha pasa de 2025-12-31.

### Lint local con el entorno virtual (2026-12-22)

- `.flake8` excluye `.venv`. `AGENTS.md` pide crear el entorno virtual en la raíz del repo, pero como `exclude` reemplaza los valores por defecto de flake8, `flake8 .` revisaba también las bibliotecas instaladas y fallaba en local. La CI no cambia: allí no hay `.venv`.

### Delta: alineación por fecha, ASI exploratorio y línea base empírica (2026-12-22)

- **Alineación por fecha.** `delta/data_adapters.py` devuelve series con fecha y `align_pair` cruza por calendario. Antes recortaba por posición: un día faltante desfasaba el hub y la sombra. También se descartan el punto intradía de CoinGecko y la barra viva de Yahoo, que se contaban como cierres.
- **`delta/asi_market.py` (nuevo):** ASI = δH·α/F para un par hub/sombra. **Exploratorio e informativo:** no cambia `direction` ni `confidence`. Se reporta junto a `1 − R²`, la línea base que tendría que superar.
- **Exploración** (`reconstruction_real/code/asi_mercado_exploracion.py`; 269 ventanas, 10 altcoins contra BTC, hasta 2025-12-31): el ASI es casi solo α (Spearman 0.92) y se parece a `1 − R²` (0.72). No se calculó ningún rendimiento futuro. El ASI no se exploró en 2026-01-01 → 2026-08-30, pero no es una ventana limpia: esos datos ya estaban versionados, Delta leyó parte el 2026-07-08 (el mismo día en que se eligió la lista de altcoins) y el backcast de cripto la usó (`reconstruction_real/audits/BACKCAST_PROSPECTIVA_2026-10-26.md`). Sirve como prueba retrospectiva; la confirmatoria usará solo datos posteriores al sello del preregistro.
- **Se retira la `b` esperada por fricción** (0.60 cripto, 0.30 bolsa): φ quedó casi sin soporte. La anomalía compara la `b` reciente con la historia del propio par. **Cambian `anomaly_score` y `confidence`**; `expected_b` desaparece de `DeltaSignal` y entran `b_recent` y `baseline_b`. La fórmula de `b` y sus regímenes no cambian.
- `delta/demo_delta.py` y el notebook usan cierres reales versionados en lugar de series sintéticas.
- `delta/real_delta_signals.json` regenerado con las API en vivo (CoinGecko y Yahoo) el 2026-12-23, de 03:45 a 03:48 UTC: 23 señales (10 cripto, 7 EE.UU., 6 México). La corrida calculó `b` y ASI con precios de 2026 y ningún rendimiento futuro. Bolsa EE.UU. quedó con `as_of` 2026-12-21 porque Yahoo aún no publicaba el cierre del 22 de las 7 acciones (sí el del S&P 500). México quedó en el 22 y cripto en el 23, que es la foto de las 00:00 UTC de CoinGecko, o sea el cierre del 22.
- **Corrección del lector de CoinGecko.** Una corrida entre las 00:00 y las 00:35 UTC, antes de que exista la foto del día, contaba como cierre el precio del momento. Ahora el último punto solo entra si cae exactamente a las 00:00 UTC. No afecta a la corrida versionada (03:45 UTC).
- `delta/README.md` aclara que `anomaly_score` se apoya en unas 5 ventanas independientes en cripto y 3 en bolsa.
- `data/snt_asi_scores_README.md`: α y F decían «exponente de absorción» y «fricción»; ahora siguen el glosario.
- Prueba nueva `test_delta_asi.py`, sobre cierres reales.

### Metadatos al día con v2.9.0 (2026-12-16)

- README: los títulos «Números clave» y «Hallazgos integrados» pasan de v2.8.0 a v2.9.0; su contenido no cambia.
- `papers/marco_teorico.md`: la cabecera de numeraciones independientes nombra el release 2.9.0 (decía 2.8.0). Ningún axioma cambia.
- `sources.md`: fecha de última actualización (v2.9.0).

### Resultado del preregistro b(t) (corrida única, 2026-12-15)

- `reconstruction_real/preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md`. La corrida usó el script sellado (`4aa22941…`) y el DOI de v2.9.0; la segunda corrida salió idéntica byte a byte.
  - **H-bt1 (`b` decae): respaldada**, con 6 de 7 dominios bajo su α* y 446 de 588 nodos con `d < 0`. En PIB de EE.UU. `b` sube.
  - **H-bt2 (`d` distingue dominios mejor que `b`): no respaldada**: 26.9 % de exactitud balanceada con `d` frente a 44.4 % con `b`.
- Desviación declarada: 2 de 75 ventanas de ébola terminan después del último informe. Con el corte del texto sellado ningún veredicto cambia.
- Exploratorio aparte (`reconstruction_real/code/bt_exploratorio.py`): entrenamiento, logística, ruido de los residuos y calibración con los nodos reales. `b` sube en B, A2 y Energía: el decaimiento no es general.
- Datos en `reconstruction_real/data/bt/corrida/` y `exploratorio/`. Claims `bt_*` (17, 175 → 192). Prueba `test_bt_resultado.py`, que recalcula los dos veredictos desde los CSV.
- README (tabla de evidencia y dominios nuevos) y `docs/DOMINIOS.md`.
- DOI de versión de 2.9.0 anotado en el README y en `CITATION.cff`: [10.5281/zenodo.25228211](https://doi.org/10.5281/zenodo.25228211). La versión sigue en 2.9.0; sin tag.

## [2.9.0] — 2026-12-15

Este release incluye:

- el corpus v7, exploratorio;
- la prueba de conmensurabilidad del polo (el polo es efecto de medición; `φ` queda sin soporte empírico) y la corrección de texto correspondiente;
- el preregistro b(t), sellado con sus adendas 0, 1, 1b y 1c y **sin ningún resultado**.

El release existe para que el sello del preregistro b(t) tenga un DOI de Zenodo antes de calcular nada en los dominios de prueba (preregistro §7). La corrida única exige ese DOI (`bt_prueba.py correr --doi`).

### Release

- Versión 2.9.0 en `pyproject.toml`, `CITATION.cff` (título, versión, fecha), `.zenodo.json` y la cabecera del README.
- El resumen de `CITATION.cff` y `.zenodo.json` añade el corpus v7 y el preregistro b(t) sellado sin resultados. La descripción de Zenodo dice que los archivos de fuentes de terceros conservan su licencia y que FluNet no se redistribuye.
- README: nueva fila b(t) en «Dominios nuevos».
- `MANIFIESTO_SHA256.txt` regenerado como último commit de la rama.

### Preregistro b(t) «b como variable de estado» (sellado, sin resultados)

- `reconstruction_real/preregistro/PREREGISTRO_BT_2026-12-14.md` (commit propio `d6d5290`, antes de leer ningún valor de los dominios de prueba):
  - **Medición:** `b` por ventanas sobre el nivel del nodo, con t absoluto desde el nacimiento.
  - **`d`:** la pendiente de `b_k` contra `k`.
  - **H-bt1 (`b` decae):** bootstrap de bloques alrededor de una ley de potencia constante, 2000 réplicas, semilla 20261214. Respaldada si `p < 0.05` en ≥ 5 de 7 dominios y la prueba de signos da `p < 0.05`.
  - **H-bt2 (confirmatoria, `d` identifica el dominio):** centroide más cercano LOO, exactitud balanceada con `d` frente a la de `β` y frente al azar 1/7, con prueba de permutación.
  - **Exploratorio declarado:** logística frente a potencia (AIC), cociente hub/nodo y los datos de entrenamiento.
- `ADENDA0_BT_DOMINIOS_EPIDEMICOS_2026-12-14.md` (`5dd4c4c`): las series semanales de Zika, chikunguña y dengue de la OPS no se pudieron descargar, porque los tableros solo dan resúmenes del año en curso. Se sustituyen por tres dominios con series semanales descargables:
  - gripe A(H1N1)pdm09 por país, de la OMS FluNet (2009–2010);
  - ébola por distrito en Guinea, Liberia y Sierra Leona, de HDX/OCHA (2014–2016);
  - cólera por gobernación en Yemen, de HDX/OMS (2017–2018).

  Se declara el único valor de la OPS que se vio al inspeccionar.
- `ADENDA1_BT_ESTRUCTURA_Y_SCRIPT_2026-12-14.md`:
  - Registra los archivos de entrada con SHA-256, tamaño, fecha y origen, y la licencia de cada uno. FluNet queda **solo por SHA** por los términos de datos de la OMS; está en `.gitignore`, con la consulta exacta para descargarlo.
  - Registra las reglas de lectura: nodos, agregados excluidos, fuentes acumuladas y nacimiento.
  - Incluye la disponibilidad por dominio, que es solo estructura, sin leer valores.
  - Fija las reglas de implementación que el preregistro dejaba abiertas.
  - Sella el SHA-256 de `bt_prueba.py`.
- `reconstruction_real/code/bt_prueba.py` (nuevo):
  - Modo `estructura`: solo disponibilidad; todo valor pasa por `Celda.valor()`.
  - Modo `correr`: la corrida única. Exige el DOI de Zenodo del release v2.9.0 y verifica cada entrada.
- Datos en `reconstruction_real/data/bt/` (`fuentes/`, `estructura/`, `LEEME.md`).
- Pruebas:
  - `test_bt_prueba.py`, sobre los archivos reales: el modo estructura no convierte ningún valor (guardia sobre `Celda.valor()`, con un control); también comprueba los SHA y que la corrida exige el DOI.
  - `test_bt_maquinaria.py`, con **datos reales de entrenamiento ya vistos** (E3 de OWID por semana ISO; B de Maddison 1950–2018): corre `correr` de punta a punta dos veces con el mismo resultado y comprueba en nodos reales el nacimiento, las ventanas, que `b_k` es la pendiente OLS y que el nulo está centrado. No reporta ningún `d` de entrenamiento. Las demás pruebas usan solo vectores explícitos.
- `ADENDA1B_BT_PRUEBAS_Y_CALIBRACION_2026-12-14.md`, a pedido del Capitán antes del push:
  - la prueba de punta a punta pasa de series construidas a datos reales de entrenamiento;
  - registra el SHA nuevo de la prueba y su diff (`ADENDA1B_BT_diff_pruebas_2026-12-14.patch`);
  - el script sellado no cambió (SHA `4404600f…`, diff vacío).
- `docs/SIMULACION_CALIBRACION_BT_2026-12-14.md` y `reconstruction_real/code/bt_calibracion_simulada.py`: **simulación de calibración del método, con series construidas. No es dato ni resultado** y está fuera de claims.
  - El nulo de bloques de H-bt1 está cerca de lo nominal en series semanales (6 %).
  - Es liberal en series anuales cortas con autocorrelación (≈ 14 % a nivel 0.05 con 22–30 puntos y φ = 0.5).
  - La Adenda 1b lo declaró como limitación; la Adenda 1c lo corrige.
- `ADENDA1C_BT_UMBRAL_CALIBRADO_2026-12-15.md`, a pedido del Capitán antes del merge, sin leer valores de los dominios de prueba:
  - la condición (i) de H-bt1 pasa de `p < 0.05` a **`p < α*` del dominio** en ≥ 5 de 7; la prueba de signos conjunta no cambia;
  - α*: gripe 0.0130, ébola 0.0035, cólera 0.0040, internet 0.0015, móvil 0.0040, PIB EE.UU. 0.0010, PIB Brasil 0.0015 (rechazo del nulo ≤ 5 % en el peor AR(1) de {0.3, 0.5, 0.8}; con 0.05 era de 11–19 %);
  - declara la potencia baja con ruido alto y los límites de la calibración;
  - `bt_prueba.py` tiene SHA nuevo (`4aa22941…`), con su diff en `ADENDA1C_BT_diff_script_2026-12-15.patch`;
  - script `reconstruction_real/code/bt_calibracion_alfa.py` y salidas en `reconstruction_real/data/bt/calibracion_alfa/`. Es calibración del método, fuera de claims.
- Adenda 0, §5 añadido:
  - el Capitán pidió el cambio porque los datos de la OPS no se podían descargar;
  - Claude eligió los sustitutos por disponibilidad, sin ver valores;
  - FluNet cuenta muestras confirmadas por laboratorio, que dependen del esfuerzo de prueba de cada país;
  - ébola y cólera son nodos subnacionales.
- Todavía no hay ningún resultado de b(t). La corrida va después del release v2.9.0 (§7).

### Corrección tras la prueba de conmensurabilidad del polo (solo texto)

- Se corrige la lectura del polo epidémico en README, `CITATION.cff`, `.zenodo.json` y el marco, citando `reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md`: el polo aparece solo al medir casos acumulados en la ventana de arranque (E3 +0.820 → +0.006 después; E4 +0.292 → +0.003); con incidencia en ventanas sobre toda la serie las epidemias no tienen la firma, y la firma aparece en cualquier nivel medido en su tramo de crecimiento (B, A2, EFIPEM). Veredicto: mixto. Lectura: efecto de medición, no un régimen.
- README: «tiempos largos sin fricción → superlinealidad» queda como hipótesis no respaldada; la fila ρ = −0.116 sin E3 dice que el `b` de E3 viene de la receta; las filas «Polo sin fricción», corpus v7 y E3 pasan a «robusto como cálculo, pero efecto de medición»; la postura de `φ` dice que queda sin soporte empírico (casi todo su apoyo venía del polo E3; sin E3, ρ = −0.116 por caso).
- `CITATION.cff` y `.zenodo.json`: la frase del polo «robust to autocorrelation» se sustituye por la de efecto de medición y `φ` sin soporte empírico. La versión sigue en 2.8.0; sin tag y sin cambios en Zenodo.
- `papers/marco_teorico.md`: nota por agregación «conmensurabilidad del polo»; ningún axioma cambia de texto ni de etiqueta.
- No cambian datos, claims existentes ni preregistros.

### Conmensurabilidad del polo E3/E4 (exploratoria)

- `docs/PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md` (nuevo, commit propio anterior a cualquier cálculo): ¿el polo sin fricción de E3/E4 (casos acumulados en los 60 días de arranque, `b ≥ 0` por construcción) sobrevive con una medición conmensurable? Entran en la regla C3 (incidencia del nodo: casos nuevos, media de 7 días) y C2 (nivel del nodo en Energía, EFIPEM deflactado, Finanzas-mundo, B y A2), ambos en ventanas móviles sobre toda la serie. Se reportan aparte, con su sesgo declarado, C1 (hub fijo: China, Canadá, Estados Unidos con umbral 1000), la R original y la ventana de arranque con umbrales 100 y 1000. Regla fijada antes: firma = mediana ≥ 0.25 y ≤ 10 % de `b < 0`; real / artefacto / mixto. Versiona el INPC de datos abiertos del INEGI (2003-01 a 2024-07) para deflactar EFIPEM; 1989–2002 y 2024–2025 quedan como limitación.
- `reconstruction_real/code/conmensurabilidad_polo.py` (nuevo): verifica el SHA-256 de 15 insumos y comprueba contra los datos los hubs declarados; salidas y log en `reconstruction_real/data/conmensurabilidad_polo/` (ajustes por nodo-ventana, resumen, tabla por ventana, arranque frente al resto, nodos por umbral, veredicto). Dos corridas idénticas byte a byte.
- **Veredicto: mixto** (`reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md`; resumen en `docs/DOMINIOS.md`). Con C3 ninguna epidemia conserva la firma (E3 mediana −0.037, 52.7 % de `b < 0`; E4 −0.087, 61.4 %); con C2 ningún dominio institucional la tiene (A2, el más cercano, 0.240). El `b` alto del polo aparece solo con el acumulado en la ventana de arranque (E3 +0.820, E4 +0.292; después +0.006 y +0.003), y los niveles de B, A2 y EFIPEM deflactado medidos en todo su período también tienen la firma. Lectura: el polo es efecto de la medición; un preregistro de «dos regímenes» no puede apoyarse en ese `b`.
- Claims `polo_*` (22, 153 → 175). Prueba `reconstruction_real/tests/test_conmensurabilidad_polo.py` (SHA de insumos, veredicto coherente con la regla, hubs y nodos).

### Corpus v7 (exploratorio)

- `docs/PROTOCOLO_CORPUS_V7_2026-12-14.md` (nuevo, commit propio anterior a cualquier cálculo): composición (v6 intacto + A2, B-comercio, D2, E4 + Energía 192 con los b congelados de la ADENDA 2 + EFIPEM 31 «solo Tema» + Finanzas-mundo 143 + BIS retro 206; fuera Estado-Paraguay y Ueno), fricción de los cuatro dominios de diciembre con su criterio (Energía, Finanzas-mundo y BIS = 3; EFIPEM = 2, sensibilidad 3), el dominio como unidad, dependencias declaradas, los cuatro análisis lado a lado v6/v7 y la regla para las series de BIS (sin serie) y de Finanzas-mundo (re-descarga condicionada a reproducir). **Todo lo de fricción en v7 es exploratorio:** los b ya se habían visto.
- `reconstruction_real/code/corpus_v7.py` (nuevo): arma `reconstruction_real/data/snt_corpus_v7.csv` (3 176 casos, 18 dominios) desde las fuentes versionadas, verifica el SHA-256 de los 18 insumos y corre (1) bandas con DW, AR(1) y Newey-West, (2) Spearman fricción–b por dominio con permutación exacta (3 603 600 asignaciones en v7), (3) LOO forma → dominio contra la clase mayoritaria y (4) el polo E3/E4. Salidas y log en `reconstruction_real/data/corpus_v7/`; dos corridas idénticas byte a byte.
- Finanzas-mundo: re-descarga de `FB.AST.NPER.ZS` del Banco Mundial (CC BY 4.0) versionada con SHA-256; reproduce los 143 b y las bandas 81 / 58 / 4, así que entra con serie (opción a).
- Resultados (`reconstruction_real/audits/RESULTADOS_CORPUS_V7_2026-12-14.md`, resumen en `docs/DOMINIOS.md`): sin asociación fricción → b por dominio (ρ = −0.275, p = 0.16 de una cola; ninguna variante con p < 0.05); por caso ρ = +0.035 frente a −0.668 en v6; la forma no supera a la clase mayoritaria (36.2 % frente a 57.4 %); el polo de fricción nula (E3, E4) es robusto a la autocorrelación y fuera de él no hay relación. Controles de v6 reproducidos (ρ por caso −0.678 y −0.116; E3 176 con la cota AR(1)); E3_060 no reproduce su b desde la serie y queda fuera de DW/AR(1)/NW, por eso E3 da 197 estimables y no 198.
- Claims `corpus_v7_*` (40, 113 → 153): 24 de las cifras de v7 y 16 de las de v6 lado a lado recalculadas por `corpus_v7.py` (bandas, fricción por dominio y por caso, LOO, E3 con AR(1)); los claims originales de v6 no cambian. Prueba `reconstruction_real/tests/test_corpus_v7.py` (composición, SHA de insumos, b sin recalcular, fricciones y enumeración exacta).

### Documentación

- DOI de versión de 2.8.0 anotado tras su publicación en Zenodo: [10.5281/zenodo.23959201](https://doi.org/10.5281/zenodo.23959201) (versión 22 del concept DOI 10.5281/zenodo.19027089; título, versión, creador y licencia verificados contra la API de Zenodo el 2026-12-14). Va en la tabla de DOIs del README y en `identifiers` de `CITATION.cff` (paso 8 de `RELEASING.md`). La cabecera de la sección 2.8.0 lleva ya su fecha final. `MANIFIESTO_SHA256.txt` sigue siendo el de v2.8.0; se regenera en el próximo release.

## [2.8.0] — 2026-12-14

Release que integra los dominios nuevos y la postura de evidencia de la auditoría de la teoría, y corrige los metadatos de cita. **Las entradas fechadas del 2026-11-05 al 2026-12-10 de la sección [2.7.5] de abajo son posteriores a los tags `v2.7.5` y `v2.7.5.1` (ambos del 2026-11-04) y se publican por primera vez en 2.8.0.**

### Claims (Paso 1)

- `reconstruction_real/claims.yaml`: 70 claims nuevos (43 → 113), cada uno verificado contra su CSV versionado. Estado (Paraguay): 372 entidades; H1 τ de Kendall 0.34–0.56 y mismo top-3 en 8 pares consecutivos; H2 porción municipal 5.73 % en 2025 (232 municipalidades), máximo 18.05 % (2013), mínimo 0.06 % (2012). Finanzas-mundo: 143 países; 81 / 58 / 4 por banda de `b`; máximo 1.597; 66 cruces de alerta y 25 de crisis; Paraguay `b_R = 0.217`. Ueno: 39 de 45 meses con PDF del MEF; 31 meses con `R(t)`; primer `R ≥ 0.10` en dic 2024 (0.1021); serie completa b = 0.8234, R² = 0.9108. Postura de evidencia: nulo preregistrado de fricción ρ = −0.131 y disparadores abruptos 8 de 8, ambos desde sus CSV.
- `reconstruction_real/data/estado_paraguay/estado_exploratorio_h1.csv` y `_h2.csv` (nuevos): salidas de `estado_exploratorio_h1_h2.py` sobre la tabla DNCP versionada (SHA-256 sin cambios). `reconstruction_real/tests/test_estado_h1_h2_real.py` exige que se regeneren (mismo criterio que EFIPEM: `comparar_csv`, tolerancia absoluta 1e-9 en números). Siguen siendo **exploratorias** (preregistro de Estado §4).
- `docs/ESTADO_EXPLORATORIO_H1_H2_2026-12-05.md`: fe de erratas al final (el texto decía «siete pares seguidos» y «262 municipalidades»; las tablas dan 8 y 232). El texto original se conserva.
- Fricción → b desde `snt_corpus_REAL_v6.csv`, excluyendo D y F (`dominio not in {D, F1, F2, F3}`, n = 714) con el mapa de fricción del corpus (A 2, B 3, C 3, E1 0, E2 3, E3 0): claims `friccion_rho_caso` (ρ = −0.678), `friccion_rho_dominio` (ρ = −0.555, 6 dominios) y `friccion_rho_caso_sin_e3` (ρ = −0.116, n = 480). La revisión externa del 2026-12-14 dio la receta; en un primer intento se había usado D incluido y F excluido (n = 717: −0.668 y −0.356). `docs/HISTORIA.md` redondea el de dominio a −0.556; el dato da −0.5555 y se cita −0.555 en los textos nuevos (HISTORIA no se edita).

### Teoría y README (Paso 2)

- `papers/marco_teorico.md` (v34, sin subir versión): la cabecera decía «corpus Shadow Node Theory v2.5.2»; ahora dice release 2.8.0, con nota de la corrección. Nueva «Nota de integración 2026-12-14» (aditiva): postura de fricción en cuatro niveles, disparadores 8/8, dominios nuevos y lectura de `b` en R-análogo. Ningún axioma cambia de texto ni de etiqueta.
- `README.md`: cabecera v2.8.0 con el concept DOI; nueva tabla «Postura de evidencia»; cifras en la tabla de dominios nuevos; las filas de la tabla «Afirmación | Estado» que habían quedado sueltas tras el párrafo «Conclusiones» vuelven a su tabla; sección Zenodo con la tabla de DOIs verificada contra la API de Zenodo el 2026-12-14.
- `docs/DOMINIOS.md`: cifras de Estado H1/H2, Finanzas-mundo y Ueno, con su CSV.

### Energía (Paso 3)

- `reconstruction_real/data/energia/owid_energy.csv` (nuevo, CC BY 4.0, 9.081.888 B, SHA-256 `9d8efc4a…6de`, igual al registrado el 2026-12-10), con `LEEME.md` y `PROCEDENCIA-owid-energy.md`; SHA-256 también en el manifiesto de evidencia. Versionado antes del sellado, sin leer valores. `.gitattributes`: `-text` para los CSV de energía (el SHA no depende del checkout).
- `reconstruction_real/preregistro/PREREGISTRO_ENERGIA_2026-12-14.md` (nuevo): **preregistro del dominio Energía sellado** con las decisiones del Capitán del 2026-12-14 (D-02 opción (a), D-LIC-2, D-LIC-3, D-LIC-4; ventana 2019→2024, semilla 20261210, `electricity_generation_twh`, n ≥ 10; panel constante 1980–2024 como análisis principal y total con entradas como sensibilidad; orden sellado → adenda 1 → adenda 2 → una corrida → resultado; criterio de BIS/Estado más la etiqueta «no concluyente — por debajo de la línea base»). Commit de sellado sin cálculo previo. El borrador del 2026-12-10 queda como histórico, con una línea que apunta al sellado.
- `ADENDA0_ENERGIA_PANEL_2026-12-14.md` (nueva, antes de la adenda 1): el panel constante sellado (1980–2024) tenía 1 país, porque `electricity_generation_twh` solo tiene dato desde 1985 (75 países con panel completo) o 2000 (193). Decisión del Capitán (opción B), tomada solo con la disponibilidad de celdas: principal = panel 2000–2024 (193 países, Paraguay incluido), ajuste 2000–2019, t = año − 1999; sensibilidad = panel 1985–2024 (75 países), con la posible unión de fuentes del año 2000 declarada; «total con entradas» con la ventana del principal. Corrige el sesgo mal declarado en §3 (el panel de 1985 sí incluye RUS, KAZ, BLR y otros).
- `ADENDA1_ENERGIA_ESTRUCTURA_Y_SCRIPT_2026-12-14.md` (nueva, sin calcular): columnas, regla de entidades por código ISO alfa-3 (220 unidades; se excluyen las 40 etiquetas sin código, entre ellas Kosovo), paneles 2000–2024 (193) y 1985–2024 (75) leídos de la disponibilidad de celdas, reglas del top-5 de 2019 y del hindcast, y SHA-256 del script. `reconstruction_real/code/energia_h3e_prueba.py` (nuevo; modos `estructura`, `congelar`, `probar`, `hindcast`; reutiliza `bis_h3_prueba.analizar`) y `reconstruction_real/tests/test_energia_h3e_prueba.py` (nuevo, sobre el `owid_energy.csv` real y sin datos sintéticos: comprueba que `estructura` y `congelar` nunca convierten a número celdas de 2020–2024). Salida de `estructura` en `reconstruction_real/data/energia/h3e/` (`valores_leidos: 0`).
- `ADENDA2_ENERGIA_CONGELAMIENTO_B_2026-12-14.md` (nueva): b congelados en `h3e/congelar_2026-12-14_b_congelados.csv` (SHA-256 `5e9667e9…cab6`) antes de leer 2020–2024: 193 b en el principal, 75 en el panel 1985 y 212 en «total con entradas»; top-5 de 2019: CHN, USA, IND, RUS, JPN.
- `ADENDA3_ENERGIA_RESULTADO_2026-12-14.md` (nueva): **H3-E no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6)** (veredicto de la regla: no concluyente — por debajo de la línea base). Acierta en 113 de 192 países; la persistencia acierta el 60.9 %; supera al nulo AR(1) (p < 0.0005), que revierte a la media. Sensibilidades: panel 1985 62.7 % de 75 y total con entradas 59.8 % de 194 (ambas «falsa»: el IC95 incluye la mayoría); sin top-5 57.8 % de 187 (por debajo de la línea base); la sensibilidad ponderada por generación de 2019 queda en la adenda, fuera del resumen. Hindcast exploratorio (b hasta 2014): 68–73 %, sin separarse de la persistencia. **Incidente declarado:** en la corrida 1 la clave `panel_1985` del JSON pisó el bloque de resultados de ese análisis y el script salió con código 1; se renombró la clave (script `5d8a04e6…050a`) y la corrida 2 reprodujo byte a byte los CSV de detalle. El veredicto se toma de los archivos de la corrida 1; la corrida 2 solo recupera el JSON. La adenda incluye los SHA-256 de las dos versiones del script y su diff completo (las dos claves y una línea de comentario), y declara que sello, adendas y corrida ocurrieron el mismo día en commits locales, sin sello externo previo, con los datos de 2019–2024 ya públicos: el orden se acredita solo con la historia de git. Claims `energia_*` (9) desde los CSV de detalle y de estructura. H3-E-P (ajuste 2000–2025) aprobado: sus b se congelan y se archivan en Zenodo antes de que OWID o Ember publiquen los datos de 2026; fecha límite 2027-06-30.
- `docs/DOMINIOS.md` (sección Energía nueva), `README.md` (fila en «Postura de evidencia», párrafo de predicción y tabla de dominios), nota de integración de `papers/marco_teorico.md` (dos pruebas predictivas por debajo de la línea base; retira «Energía sin análisis / borrador sin sellar») y resumen de `CITATION.cff` / `.zenodo.json`.
- `ADENDA6_BIS_LAGUNA_CRITERIO_2026-12-14.md` y `ADENDA3_ESTADO_LAGUNA_CRITERIO_2026-12-14.md` (nuevas, informativas): el criterio de BIS y Estado junta en «no concluyente» el caso «IC95 entero por debajo de la mejor línea base»; el retro de H3-BIS ya cae ahí (IC95 0.374–0.510 frente a 0.665). Sin tocar textos sellados, veredictos ni scripts.

### EFIPEM (México, INEGI)

- `reconstruction_real/data/efipem/` (nuevo): crudo de INEGI `efipem_estatal_anual_1989_2025.zip` versionado tal cual, con sus metadatos (SHA-256 `c1d00984…4cac`, Términos de Libre Uso del INEGI, con su cita y el aviso de transformación en `LEEME.md`), salidas y el CSV original del 2026-11-06 como referencia. Hasta ahora las cifras de EFIPEM del README no se podían reproducir desde el repo (auditoría 2026-12-08, fila 26: VERIFICAR).
- `reconstruction_real/code/efipem_ajuste.py` (nuevo): reconstruye línea a línea el script que generó `efipem_snt_fit.csv` el 2026-11-06 (solo existía como heredoc en el log de opencode, línea 117858). Reproduce las cifras citadas: 62 ajustes, b media −0.049, mediana −0.074, 43 / 19 / 0 por banda e Ingresos −0.054 / Egresos −0.045. |Δb| frente al CSV original es como máximo 9×10⁻¹⁶. `reconstruction_real/tests/test_efipem_ajuste.py` exige regenerar las salidas. La comparación byte a byte falló en los dos builds de la CI de GitHub (máx |Δ| 3.7×10⁻¹³, cifras y textos idénticos) con las mismas versiones que el entorno local (numpy 2.4.6, pandas 3.1.2): la diferencia viene de la compilación de las bibliotecas numéricas, no de la versión. Las pruebas de regeneración comparan ahora con `reconstruction_real/tests/comparar_csv.py`: mismas columnas y filas; textos, enteros, conteos y banderas exactos; números con tolerancia absoluta 1e-9. Lo usan `test_efipem_ajuste.py` y `test_estado_h1_h2_real.py`; las pruebas de Energía no regeneran salidas. Verificado en el entorno normal, en un venv con lo más reciente de PyPI y en otro con numpy/pandas/scipy del lock (pandas 2.3.3). La CI sigue instalando `requirements.txt` sin fijar.
- **Corrección declarada:** la receta original suma todos los niveles de desglose (doble conteo). Con solo el nivel «Tema» salen media −0.063, mediana −0.094 y 46 / 16 / 0. En ese nivel el total de ingresos es igual al de egresos en los 1 147 entidad-años, así que son 31 series distintas duplicadas: 23 / 8 / 0 de 31.
- **Control AR(1)** (el del corpus, `snt_utils_v32`): receta original, ρ mediana 0.483 y n_eff mediano 12.91; 49 de 62 significativos sin corregir, 35–46 con la cota AR(1) y 44 con Newey-West. Solo «Tema»: 54, 40–52 y 48 (27, 20–26 y 24 de 31).
- Nota de cuota: R = total / estado es hub/nodo, como en el dominio B (`build_dominio_B.py`) y el glosario, así que b < 0 se lee como convergencia. El total incluye al propio estado y excluye a la Ciudad de México.
- Bloque EFIPEM del README reescrito con el titular de 31 estados (sin la Ciudad de México): 23 convergencia leve / 8 satelización leve / 0 superlineal; AR(1) 20–26 de 31 y Newey-West 24 de 31. Las cifras de 62 quedan como reproducción de lo publicado. Nota de reproducción añadida al final de `papers/snt_ssrn_mexico_v27.5.1_ES.md` y `_EN.md` (sin reescribir su texto). 33 claims `efipem_*`. `README_NEW.md` del checkout local no se integra (decisión del autor).

### Metadatos y release (Paso 4)

- `RELEASING.md`: los PR con preregistros, adendas o corridas confirmatorias se fusionan con **merge commit, no squash**, y se ponen al día fusionando `main` en la rama (no rebase), para conservar en `main` los hashes y el orden sello → corrida que citan las adendas.

- `pyproject.toml` y `CITATION.cff`: 2.7.4 → 2.8.0. `CITATION.cff`: `doi` = concept DOI `10.5281/zenodo.19027089`; resumen actualizado; `identifiers` corregidos con la tabla verificada (19446521 es 2.3.1, no la línea de 721 casos; 19131327 es V2.2, no v2.0; se agregan 20939219 = 2.5.0, 23675319 = 2.7.2, 23955730 = v2.7.5 y 23958082 = v2.7.5.1).
- `.zenodo.json` (nuevo): título y versión 2.8.0; licencia MIT en el campo único de Zenodo, con CC BY 4.0 (datos) y CC BY-NC 4.0 (papers) en la descripción y las notas.
- `sources.md` y `dashboard/app.py`: el DOI 19446521 ya no se presenta como «721-case corpus / v2.5.0»; cita con el concept DOI.
- `code/manifiesto_release.py`, `MANIFIESTO_SHA256.txt`, `reconstruction_real/tests/test_release_metadatos.py`, `RELEASING.md` (nuevos) y paso «Release gate» en la CI: la versión debe coincidir en pyproject, CITATION, `.zenodo.json` y README (siempre) y con el tag (en CI sobre un tag); en tags, el manifiesto debe coincidir con el SHA-256 de todos los archivos del commit etiquetado.

## [2.7.5] — 2026-11-04 (en desarrollo)

### 2026-12-09 — Marco: axiomas 4, 5 y 10 reclasificados; axiomas conceptuales separados; README sin capa simática

Decisiones del autor del 2026-12-09, que ejecutan las filas 14, 17, 18, 19, 24 y 28 de `docs/AUDITORIA_TEORIA_2026-12-08.md`.

- `papers/marco_teorico.md`: Axioma 4 ANCLADO → CONCEPTUAL; Axioma 5 ANCLADO PARCIAL → CONCEPTUAL (anclaje local declarado: fricción → Δ con n = 6 en un dominio y fricción física astronómica; fricción → b sigue NO MEDIDA); Axioma 10 ANCLADO → **CASO** (n = 1, Delta→Ómicron), etiqueta nueva. ANCLADO queda definida y sin ningún axioma. Enmienda fechada dentro de la v34, sin subir la versión (precedente: Axioma 5, 2026-10-26). Cláusula 1, encabezado y estructura operativa llevan una anotación fechada; los «Cierre de versión» se conservan como registro del estado al integrar cada versión.
- `papers/marco_axiomas_conceptuales.md` (nuevo): texto íntegro de los axiomas CONCEPTUAL (2, 3, 4, 5, 6, 7, 9, 11, 12) y de la extensión «cimática del colapso». Verificado por diferencia de secuencias contra `c2c3bf7`: solo difieren las etiquetas de los Axiomas 4 y 5. El marco conserva un índice con los enunciados y la tabla de estatus de los doce. Los Axiomas 0, 0.1, 0.2, 1 y 8 (etiquetas FUNDAMENTAL, ESTRUCTURAL, OBSERVABLE, INFRAESTRUCTURA) y el 10 (CASO) siguen en el marco.
- Las líneas 1–178 del marco conservan su numeración: siguen válidas las referencias externas a `marco_teorico.md:100`, `:110`, `:165` y «líneas 97–118». La cita del Axioma 2 en `PREREGISTRO_RC1_SUPERLINEAL_2026-10-02.md` y `AUDITORIA_REGLA_POR_DOMINIO_2026-10-02.md` (`:163`) ya no coincidía con la línea 163 (en `c2c3bf7` el texto estaba en la 187); ahora vive en el anexo. Los registros históricos no se editan.
- `README.md`: se retira la «Capa 5 — Tela simática» y su figura de la lista de capas, la referencia a `tela_simática.png` y la línea «Cimática del colapso» del Módulo 2; el enlace de Fuentes pasa a llamarse «Clasificación de la tela por forma y tono» (el archivo conserva su nombre). La taxonomía de cinco niveles sale del cuerpo y queda como propuesta B con un puntero al glosario.
- `docs/GLOSARIO_SNT.md`: §4 (B) gana la taxonomía de cinco niveles con su tabla íntegra y salvedades; §5 (C) gana «Tela simática / cimática».
- `README.md` y `docs/DOMINIOS.md`: los dominios nuevos (Estado, Finanzas—BIS, Finanzas-mundo, Ueno como caso, y Energía/Medios/Salud sin análisis) entran en una tabla propia junto a los once originales, con la aclaración de que no suman a los 721 casos ni a las 740 trayectorias de la tela y de que ninguno tiene resultado confirmatorio. Hasta ahora no estaban en ninguna de las dos tablas. El resultado de H3-BIS retro (no concluyente, n = 206) queda en la sección nueva de `DOMINIOS.md` además de en el README. Sin cifras nuevas en el README; las del detalle ya estaban en las adendas.
- `docs/DOMINIOS.md`: 25 enlaces relativos a `reconstruction_real/audits/` y las 2 rutas de imagen `figures/` estaban rotos desde que el texto se movió del README (2026-10-26) y ahora apuntan a `../reconstruction_real/` y `../figures/`; se agrega la línea base mayoritaria (60,5 % dominio, 63,8 % tono) junto al 50,7 % y 66,2 % de la tela, como en el README.
- 2026-12-10, cierre de huecos, ítem 1: el texto original de Finanzas-mundo se recuperó y verificó por reconstrucción (`docs/cierre-huecos-2026-12-10/finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md`, 34 188 B, 258 líneas; SHA-256 `b10a8989…6a978`, MD5 `f26ef328…f24b`). Ningún archivo íntegro con ese hash se encontró. Corrige lo afirmado en el README, en `docs/DOMINIOS.md` y en la entrada anterior de esta misma sección; la entrada del 2026-12-08 («sigue sin localizarse») se conserva como registro histórico de ese día.
- 2026-12-10, cierre de huecos, ítems 2–9 (`docs/cierre-huecos-2026-12-10/`, entregados por quien corrió la recuperación; en la revisión se recalcularon solo los hashes del ítem 1, el del script del ítem 2, el de la evidencia de SICIAP y los totales y hashes del manifiesto GDELT; el resto es «reportado, no recalculado aquí»): verificación C02/C03 recuperada desde Drive (ítem 2); SICIAP sin descargar, portal en mantenimiento (ítem 3); series de energía obtenidas en parte y sieLAC no obtenida (ítem 4); sondeos GDELT (ítem 5); propuesta de hub y sombra de Salud, pendiente del autor (ítem 6); expediente de decisión de Energía (ítem 7); ventana de Medios de 30 días con 2 881 slots y corrección PY → PA/PRY (ítem 8); licencias por fuente (ítem 9), con OLADE sieLAC como único bloqueo. Borrador de preregistro de Energía **sin sellar**. Corrección en la revisión: el ítem 9 decía «8 de 12 fuentes limpias»; la tabla da 5 con términos que permiten el uso, 5 sin licencia localizada, 1 bloqueada y 1 sin publicación propia. `README.md` y `docs/DOMINIOS.md`: la fila de Energía, Medios y Salud ya no dice «faltan datos» sin matices.
- 2026-12-10, decisiones del autor confirmadas: Energía con un solo preregistro país + subnacional (opción b); sieLAC solo consulta con cita (D-LIC-1); Salud con hub MSPBS y sombras clínica informal y farmacia sin registro. Quedan registradas en `docs/DOMINIOS.md`. Se abrió `snt-datasets-salud-2026-12-04.zip` del Drive: trae las fuentes alternativas de Salud, no los 6 CSV de SICIAP (detalle en `docs/DOMINIOS_NUEVOS_VISTO_SIN_VER_2026-12-07.md`).
- 2026-12-10, comprobación en Drive (`docs/DOMINIOS_NUEVOS_VISTO_SIN_VER_2026-12-07.md`, `docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md`, `docs/DOMINIOS.md`): el autor indica que los archivos faltantes no están en Drive; se comprobó por título y contra el manifiesto de los zips. Confirmado: no están los 6 CSV originales de SICIAP, ningún dato de OLADE. El `finanzas-mundo-snt.md` original se recuperó el mismo día por reconstrucción verificada (ítem 1 del cierre de huecos: SHA-256 y MD5 declarados coinciden; Drive conserva una sola copia, de 37 516 B). Corrección: `informe-salud.md` **sí** está en Drive (`kaggle-snt/salida-snt/`, 2 139 B) y concluye «datos insuficientes»; el hallazgo 4 del documento de visto/sin ver decía que no existía.
- 2026-12-10, revisión del PR #129 (segunda ronda): `docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md` (la «Nota 2026-12-10» ya no dice que la discrepancia sigue sin resolverse y apunta a la reconstrucción verificada) y la fila del original en `docs/DOMINIOS_NUEVOS_VISTO_SIN_VER_2026-12-07.md` (aclara que no aparece *en Drive* pero sí se recuperó). `docs/cierre-huecos-2026-12-10/MANIFIESTO-EVIDENCIA-ENERGIA-2026-12-10.md` registra el SHA-256 de `sielac-api-root.html` ya redactado (`77c4e89a…c328d`) y declara que dejó de ser byte-idéntico a la descarga; el hash de la descarga sin redactar no se había registrado. Solo se mueve texto: ninguna cifra ni `claims.yaml` cambia.
- No se borra ningún script, dato, auditoría ni figura (`figures/generar_simaticas.py`, `figures/tela_simática.png`, `tela_cimatica_*.csv`, `TELA_CIMATICA_2026-10-21.md` quedan). `zenodo_manifest_v2.7.5.1.md` conserva el SHA-256 del marco de esa publicación y no se modifica.

### 2026-12-03 — Glosario con estatus A/B/C y salvedades de afirmaciones

- Nuevo `docs/GLOSARIO_SNT.md`: términos del marco (A), propuestas del autor sin
  operacionalizar (B) y analogías (C), con colisiones de nombre. No modifica el
  marco v34 ni `claims.yaml`. Las fuentes que viven en Drive se marcan como no
  versionadas.
- `README.md`: la «separación perfecta» de ASI deja de citarse como resultado;
  el Muro de 5 Eventos pasa de «umbral crítico» a afirmación de trabajo con la
  salvedad de la medición honesta (gradiente, sin acantilado en 5); el LOO de
  la tela en dominio (50.7%) lleva al lado su línea base mayoritaria (60.5%).
  Ninguna cifra de `claims.yaml` cambia.
- `papers/SNT_Colapso_Acoplado.md`: nota junto a ρ = −0.68 (correlación cruda
  no significativa a nivel de dominio ni en la prueba pre-registrada).
- `docs/ueno-2026-11-07/finanzas-mundo-snt.md`: se marca como retirada la
  fórmula de sombra «mueve el mismo flujo sin pagar la luz». El renombre de la
  «luz de costo» y el guion de video quedan pendientes.

### 2026-12-08 — Adenda 3 del BIS: resultado de H3-BIS (retro) = no concluyente

- `reconstruction_real/preregistro/ADENDA3_BIS_RESULTADO_RETRO_2026-12-08.md` y los seis archivos `resultado_retro_2026-12-08_*` (JSON, log, cuatro detalles) en `reconstruction_real/data/bis_finanzas/`, sin edición. `probar` corrido una vez: exactitud 0.442 (n = 206) contra mayoría 0.665 y persistencia 0.515; IC95 0.374–0.510; las tres sensibilidades igual. Falla registrada con sus números: por debajo de la mayoría en las cuatro poblaciones; el criterio da «no concluyente», no «falsa».

### 2026-12-08 — Auditoría de la teoría con la evidencia nueva

- `docs/AUDITORIA_TEORIA_2026-12-08.md`: 28 afirmaciones con evidencia y acción propuesta (mantener, corregir, retirar, verificar). Es una propuesta para decisión del autor: no cambia README, marco ni `claims.yaml`.

### 2026-12-08 — ASI con un solo sentido

- Por decisión del autor, ASI es únicamente el Índice de Soberanía Atómica. Se retira el sentido «seguro sistémico de absorción» (parteaguas v1 de Ueno) y las frases que lo negaban, en `docs/GLOSARIO_SNT.md` (fila de colisión y nota) y en los documentos de `docs/ueno-2026-11-07/` (modelo v2/v3, parteaguas-notas v3, backcast-roche-notas v3, REVISION, AUDITORIA_MOLE_V3 y `podcast/script-v3.txt`). Las filas de auditoría que citaban esa definición quedan con una nota de retiro; solo se mueve texto, sin cambios de cifras ni de código.

### 2026-12-08 — README: correcciones de la auditoría (filas 2, 3, 6, 9, 13, 15, 23)

- `README.md`: la tabla de lectura de `b` del Módulo 0 pasa a etiquetas descriptivas (sin «satelización gradual/activa» ni «estado estacionario») y gana la nota de que, en R-análogo (cuotas), `b < 0` aparece por construcción; φ se rotula «postulado»; el umbral de ASI del Módulo 0 repite su salvedad; el Muro de 5 eventos del Módulo 0 deja de decir «pico de churn en ~5 eventos»; el LOO de tono φ lleva su base; y «Lo que no se presenta» registra el resultado de H3-BIS retro.
- `reconstruction_real/claims.yaml`: 4 claims nuevos (n, exactitud de `b`, mayoría y persistencia de H3-BIS retro) desde el detalle versionado. Verificador: 43/43 OK. No cambia ninguna cifra previa ni el marco v34.

### 2026-12-08 — Adenda 5 del BIS: b congelados de H3-BIS-P; SHA de `verificacion.json` de Finanzas-mundo

- `b_congelados_prosp_2026-12-08.csv` (208 contrapartes, SHA-256 `ca182589…a9c81`), su log y `ADENDA5_BIS_CONGELAMIENTO_B_PROSP_2026-12-08.md`. Ningún valor de 2026 visto; falta el 2026-Q4.
- `reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-verificacion.json` (24 996 B, SHA-256 `45fee9bc…12f97`) registrado en `docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md`; cierra el hueco del SHA. El documento original `finanzas-mundo-snt.md` sigue sin localizarse.

### 2026-12-08 — Adenda 4 del BIS: nota del retro y regla de muestra emparejada

- `ADENDA4_BIS_NOTA_RETRO_Y_REGLA_PROSPECTIVA_2026-12-08.md` y anexo con la revisión de Muse: CUW explica n=205 vs 206 en `sin_filas_break` del retro (veredicto sin cambio, no se re-corre). `bis_h3_prueba.py`: en el perfil `prosp` la población excluye contrapartes con serie < 10 puntos en la variante (retro intacto); el log da n_pob y n_nulo. 2 pruebas nuevas.

### 2026-12-08 — Adenda 2 del BIS: b congelados (perfil retro)

- `reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv` (206 contrapartes, SHA-256 `76fe604d…397cd8`) y `ADENDA2_BIS_CONGELAMIENTO_B_2026-12-08.md`. `.gitattributes` protege sus saltos de línea. No se ha visto ningún valor de 2020–2025; falta correr `probar` una vez.

### 2026-12-08 — Script de la prueba H3-BIS (sin datos)

- Nuevo `reconstruction_real/code/bis_h3_prueba.py` y `reconstruction_real/tests/test_bis_h3_prueba.py`
  (11 pruebas con matriz sintética). Dos modos: `congelar` (solo lee hasta el año de
  ajuste y escribe los b) y `probar` (exige el SHA-256 de los b registrado en la adenda).
  Verifica el SHA-256 de la matriz y aborta si no coincide. No se ha corrido sobre
  datos del BIS; su SHA-256 se registrará en la adenda 1 del preregistro.

### 2026-12-07 — Preregistro del BIS (Finanzas, flujos entre países)

- Nuevo `reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md`: H3-BIS
  (el signo de b congelado con 2000–2019 predice el cambio de R 2019→2025, contra
  mayoría, persistencia y nulo AR(1)) y réplica prospectiva con 2026-Q4. Declara lo
  ya visto (solo agregados de `bis-resumen.md`). La adenda 1 fijará columnas y exclusiones
  por estructura antes de calcular nada. Sin datos ni código de análisis todavía.

### 2026-12-07 — Scripts de origen del análisis de Estado

- `reconstruction_real/code/origen_estado/`: `aplicar_snt_estado.py` (SHA-256 `5ec11841…`, verificado contra el que Muse reportó en noviembre) y `construir_tablas.py`, sin modificar, con LEEME (rutas absolutas de la máquina de Muse; vocabulario retirado en el docstring). `.flake8` excluye ese directorio para no tocar los archivos.
- `reconstruction_real/data/estado_paraguay/verificacion_tablas_2026-12-05.json`: verificación de las tablas contra `estado-snt.md` y los valores congelados.

### 2026-12-05 (3) — Tablas derivadas de Estado en el repo

- `reconstruction_real/data/estado_paraguay/`: `estado_series_R_2012_2026.csv` y `estado_licitado_por_entidad_anio.csv` (3513 filas cada una, 372 entidades, 2012–2026; 2026 parcial), con LEEME, atribución a DNCP (CC BY 4.0) y SHA-256. Son las entradas de los scripts de H3 y de los exploratorios.

### 2026-12-05 (2) — Scripts de H3 y exploratorios de Estado; retiro de «luz» en los modelos de Ueno

- `reconstruction_real/code/estado_h3_prueba.py`: implementa H3 tal como fijan el preregistro y las adendas 1 y 2 (verifica el SHA-256 de los b congelados, población primaria n ≥ 8 y sensibilidad, líneas base (i) y (ii), bootstrap sobre entidades, nulo AR(1) con la especificación de los nulos ACO). Solo probado con datos sintéticos: no se corre sobre 2026 hasta que exista el release completo.
- `reconstruction_real/code/estado_exploratorio_h1_h2.py`: H1 (τ de Kendall, top-3) y H2 (porción municipal) como exploratorios, sin valor de contraste.
- `docs/ESTADO_EXPLORATORIO_H1_H2_2026-12-05.md`: resultados exploratorios de H1 y H2 sobre las tablas de Muse (2012–2025, sin 2026): top-3 estable desde 2017, τ entre 0.34 y 0.56, porción municipal entre 0.06 % y 18 %.
- `reconstruction_real/tests/test_estado_h3_prueba.py`: 8 pruebas; pytest 52 pasan.
- `docs/ueno-2026-11-07/modelo-ueno-resultados-v2.md` y `v3.md`: se retira «luz» por decisión del autor (sin cambio de cifras); nota y glosario actualizados.

### 2026-12-05 — Preregistro del dominio Estado

- `reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md`: H3 (el signo de b, congelado con 2012–2025, predice la dirección de R en 2026) como única hipótesis confirmatoria, con líneas base de clase mayoritaria, persistencia y nulo AR(1); H1 y H2 exploratorias. `docs/estado-snt.md` (de Muse) documenta los datos ya vistos. `docs/estado-snt-valores.csv` y `ADENDA1_ESTADO_CONGELAMIENTO_B_2026-12-05.md` fijan los b congelados (SHA-256 `cdb17b39…`); `ADENDA2_ESTADO_POBLACION_H3_2026-12-05.md` precisa la población de H3 (232 entidades con n ≥ 8, base mayoritaria 84.1 %) y el manejo de ausentes.

### 2026-12-04 (5) — Manifiesto SHA-256 de los datasets de los dominios nuevos

- `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`: 316 archivos (3.14 GB) de energía, estado, finanzas, medios y salud, con bytes y SHA-256. Los datos no se suben al repo: copia en Drive restringido (7 contenedores, 1.63 GB) con sus SHA-256. Revisión de licencias por fuente (12): 4 permitidas, 7 con condiciones, 1 no redistribuir (OLADE); carpeta restringida.

### 2026-12-04 (4) — SHA-256 completos de las fuentes de Drive

- `docs/FUENTES_DRIVE_SHA256.md`: 8 hashes nuevos de originales bajados de Drive (incl. TEORIA_ATRAS_ADELANTE) y taxonomia-llenada confirmada. Falta solo la fila de manuscritos.

### 2026-12-04 (3) — SHA-256 de fuentes de Drive

- `docs/FUENTES_DRIVE_SHA256.md`: 3 hashes nuevos (NOMBRES original, taxonomia-por-dominio, taxonomia-llenada como «probable»). TEORIA_ATRAS_ADELANTE no se hashea (copia local +17 B). 8 pendientes.

### 2026-12-04 (2) — Renombre de «luz de costo», fórmula de sombra y manifiesto de fuentes

- `docs/ueno-2026-11-07/finanzas-mundo-snt.md` y `docs/taxonomia-por-dominio.md`:
  «luz» (lo que cuesta estar en regla) pasa a **«costo de visibilidad»** para no
  chocar con la luz del marco ni con la propuesta del autor. La fórmula de sombra
  «mueve el mismo flujo sin pagar la luz» se retira de ambos; la sombra del
  dominio queda «en revisión» y se conserva lo observado en los datos.
- Nuevo `docs/ueno-2026-11-07/NOTA_GUION_FORMULA_SOMBRA.md`: el guion de video y
  el podcast siguen usando el lenguaje anterior; el audio y el video ya se
  produjeron, así que no se reescriben. La nota lista las líneas y qué regrabar.
  Dos líneas de `modelo-ueno-resultados-v2/v3.md` («retiró luz») quedan sin
  tocar hasta que el autor decida su sentido.
- Nuevo `docs/FUENTES_DRIVE_SHA256.md` y `reconstruction_real/code/sha256_fuentes_drive.py`
  (con test): manifiesto de las fuentes de Drive que sostienen términos B/C, con
  tamaño y SHA-256. Solo hay un SHA calculado; el resto se completa sobre las
  copias originales.
- `docs/GLOSARIO_SNT.md`: se actualizan las entradas de luz de costo y de pendientes.

### 2026-12-04 — Taxonomías por dominio y corrección de la auditoría (taxonomía y glosario)

- Los informes de trabajo de investigadores paralelos (`HALLAZGOS_A/B/C`) no
  entran al repo: duplican el glosario y cargaban 354 IDs de Drive. Se
  retiran del árbol; siguen en el historial de la rama (commit `100cd90`)
  porque el repositorio rechaza reescribir el historial.
- `docs/taxonomia-llenada.md` y `docs/taxonomia-por-dominio.md`: las etiquetas
  «vigente» y «ley» sobre luz / hub / puente pasan a «propuesta del autor (B)»;
  los nombres reales de medios (ABC, Nación, canal de WhatsApp) se sustituyen
  por ejemplos ilustrativos sin nombre; los datasets citados (GDELT, OWID,
  UNICEF WUENIC) se marcan como «datos en Drive, no versionados».
- `docs/NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md`: versión redactada — se
  quitan los IDs de mensajes de chat, las rutas locales y los nombres de medios, se relabela «vigente / ley» como propuesta del autor (B) y se conserva
  quién lo dijo y cuándo para que las citas del glosario sigan verificables.
- `docs/GLOSARIO_SNT.md` §8: se agregan las preguntas abiertas D-01 (Salud),
  D-02 (Energía) y «5 modos de decaimiento» (nombre del autor, 2026-11-10;
  la taxonomía oficial del repo es «modos de colapso»).

### 2026-11-04 — Integración macro como variable exógena en eje u

- `eje_u_permutacion_dimcor.py` genera ahora `eje_u_dimcor_crypto_macro_merged.csv`, uniendo por caso D2 con correlación del índice macro global anual.
- La integración macro se ejecuta automáticamente tras la estimación D2, manteniendo la separación analítica pero proporcionando adjunto exógeno por caso.

### 2026-11-04 — Extensión exploratoria de casos cripto

- Catálogo Binance ampliado de 30 a 60 pares USDT/BTCUSDT con al menos 200
  observaciones de solapamiento. La cohorte adicional se reporta como extensión
  exploratoria, no como parte del pre-registro original.
- Se incorporan indicadores macro de IMF, World Bank y UN SDG, además de costos
  de corredores RPW, en `data/cripto/macro/`.
- Los resultados se regeneran con el estimador corregido por el PR #105. Las
  cifras previas de la implementación inicial de D2 quedan supersedidas.
- Los 60 casos son elegibles con el estimador corregido: mediana D2 emb2
  1.653, IQR `u^D2` 1.367 y Spearman emb2/emb3 0.939. La cohorte original de
  30 da mediana D2 1.652; la extensión de 30, 1.653.

### 2026-11-04 — Definición formal campo φ y pre-registro eje u

- Definición matemática del campo de fricción φ en Axioma 0.1 de `papers/marco_teorico.md` (v2.7.5): `φ: 𝒞 × T → ℝ⁺`, flujo gradiente descendente `-∇_γ φ`, condiciones de borde `φ→∞`/`φ→0`, proxies candidatas (hazard rate, tiempo a absorción, fricción física, gradiente de potencial) y regla de admisión (continuo en tiempo, pre-colapso, invarianza en ≥2 dominios).
- Pre-registro para nuevo candidato eje `u`: Entropía de Permutación (series cortas, Dominio B) y Dimensión de Correlación (series largas, Cripto) con compuertas A–D pre-especificadas. Script `reconstruction_real/code/eje_u_permutacion_dimcor.py` en desarrollo.
- Actualización de `docs/pendientes-2.7.4.md` a estado v2.7.5.

### 2026-11-04 — Cierre crypto y limpieza de datos zips

- Limpieza de `data/cripto`: se retiran `SPX.csv`, `casos_cripto.csv`, `coin_*.csv` y archivos `Zone.Identifier`. Se mantiene únicamente `casos_binance.csv` como catálogo oficial para el eje u Cripto.
- Revisión de `data/zips`: se conservan únicamente los ZIPs con utilidad para casos de uso: `archive (9).zip` IMF/World Bank, `archive (10).zip` Strait of Hormuz, `archive (11).zip` Petrodólar, `archive (20).zip` BTCUSD 1-min, `archive (25).zip` trayectoria satelital, `archive (24).zip` battles y `archive (23).zip` SPX. Se eliminan el resto y los `Zone.Identifier`.
- Resultados iniciales con 30 casos cripto fueron supersedidos tras corregir el
  estimador D2 para seguir el pre-registro; ver la extensión exploratoria de 60
  casos y los resultados regenerados arriba.

## [2.7.4] — 2026-10-27

### 2026-10-27 — ADENDA 5, censura de delistados y utilidades compartidas

- **ADENDA 5** fija el universo v2, trata los pares sin seguimiento completo
  como censurados y exige un manifiesto con URL, fecha UTC, tamaño y SHA-256
  antes de analizar la ventana. Declara explícitamente que es posterior al
  DOI 23678033; quedó sellada en el release 2.7.4 (DOI 23684731) y la descarga
  futura se hasheará y sellará antes de ejecutar el evaluador.
- El evaluador y el backcast ya no toman un último cierre anterior al fin
  como si fuera el cierre de ventana. La re-clasificación histórica da 53
  colapsos observados, 55 censurados, 22 maduros; P2 sigue en banda y P3
  queda inconcluso. El informe y el CSV se regeneraron; los valores previos
  se conservan señalados como supersedidos.
- Se retiraron las definiciones duplicadas de `sha256` y `configurar_log`
  de los scripts activos, migrándolas a `snt`; `nulos_ar1_aco.py` también
  usa el configurador compartido. La consolidación de ajustes de potencia y
  `snt_utils_v32.py` sigue pendiente; quedan bloques puntuales de
  `logging.basicConfig` fuera de esta migración.
- El ajuste importado por RC1 mantiene la firma acordada; la nota de que su
  filtro de valores inválidos cambia el comportamiento de borde, pero no los
  resultados reproducidos, está en el changelog.
- Zenodo asignó el DOI 10.5281/zenodo.23684731 al publicarse el tag 2.7.4.
  El snapshot del release se generó antes de que existiera el DOI; este dato
  se registra en la rama principal sin alterar el archivo ya sellado.

### 2026-11-03 — Consolidación de logging y estabilización numérica tela exógena

- Migración de `logging.basicConfig` a `snt.configurar_log` en
  `reconstruction_real/code/tela_exogena.py`,
  `recalculo_trigger_abrupto_gradual.py`,
  `build_comercio_bilateral_cow.py`,
  `aco_cohortes_ampliadas.py`,
  `npm_pruebas_aco.py`,
  `eje_u_transiciones.py`,
  `prueba_disparadores_ciudades.py`,
  `modelo_jerarquico_b.py`,
  `friccion_por_caso_npm.py`,
  `prueba_discriminante_dominio_B.py`,
  `e3_r2_raw.py`.
- Homologación de firma en `rc1_superlineal.py`: se usa
  `snt.configurar_log` con API canónica `nombre, log_dir, log_file` en lugar de
  `configurar_logging` heredada.
- Estabilización numérica de la capa exógena de la tela:
  `tela_exogena.py` ahora escribe CSV con `float_format="%.12f"` en
  `tela_exogena_estadisticas.csv`,
  `tela_exogena_probabilidad.csv`,
  `tela_exogena_casos.csv`,
  `tela_exogena_series.csv`, eliminando diferencias de última cifra ~1e-16 entre
  regeneraciones. Claims verificados 39/39 OK tras regeneración.
- Documentación de pendientes y plan por partes añadida en
  `docs/pendientes-2.7.4.md` y `docs/plan_por_partes_2.7.4.md`.
- Corrección de imports omitidos y no usados en los scripts migrados para
  recuperar el paso de `flake8` en CI tras integrar el PR #101.

### 2026-10-26 — API SNT adoptada por RC1 y bootstrap reportado con cautela

- Se fija una firma canónica para `snt.fit_power_law` y
  `snt.ajuste_loglog`: `(b, log(a), residuos)` con mínimo de tres
  observaciones válidas. RC1 consume ahora `snt.ajuste_loglog`; la
  consolidación general de utilidades **sigue pendiente**.
- En RC1, el ajuste ahora filtra entradas no positivas/no finitas y devuelve
  `(nan, nan, None)` con menos de tres observaciones válidas, en vez de fallar
  al tomar logaritmos. Los resultados reproducidos con los datos actuales no
  cambian; si apareciera una serie inválida, `perfil()` podría recibir residuos
  `None`, por lo que este cambio de comportamiento queda anotado.
- CI instala el paquete y comprueba su importación fuera del checkout; tests
  fijan la firma, el mínimo de muestra y el ajuste común. CI también
  recalcula la sensibilidad por serie y vigila solo la conclusión `p < 0.05`,
  no el valor puntual `≈0.003`. Ese paso reescribe el CSV versionado en el
  checkout efímero del runner y no compara el resultado regenerado con el
  archivo del repositorio; por diseño, la guarda vigila la conclusión, no la
  identidad de la salida.
- El informe del bootstrap por serie deja de calificar `p ≈ 0.003` como más
  extremo que el nulo base. Explicita que solo se perturba φ, con μ/σ fijos,
  sesgo de muestra pequeña y resolución Monte Carlo limitada; la lectura es
  únicamente robustez cualitativa.

### 2026-10-26 — Ronda de controles de estructura, prospectiva y restauraciones (PENDIENTES_SNT.md)

Sobre la base del operador (`PENDIENTES_SNT.md`, respuestas del 2026-10-26):

- **1.1 + 1.2 — RC1 restaurado** (`code/rc1_superlineal.py`): arqueología
  documentada — el commit `1ac2c02` (fix Roche) reescribió el script
  preregistrado y lo dejó roto y amputado (421→317 líneas, sin P0-P5 ni
  escritores). Restaurado el cuerpo de `a43b52b` + docstring corregido;
  reproduce `rc1_por_caso.csv` y `rc1_calibracion.csv` EXACTAMENTE
  (dif 0.00e+00). Test de regresión `tests/test_rc1_regresion.py` fija la
  compuerta P0 (E3 80.3% · B 96.8% · ACO 48.9%) contra el SCRIPT generador,
  no solo el CSV (35 s).
- **1.3 + 1.4 — Sellado externo + DOI**: CITATION.cff con el DOI
  `10.5281/zenodo.23653089` (archivo versionado v2.7.1 sellado 2026-10-26,
  verificado por API; incluye los 10 preregistros) como DOI preferido;
  sección de sellado en `audits/README.md`.
- **5.1 — Nulos AR(1) para ACO** (`audits/NULOS_AR1_ACO_2026-10-26.md`,
  preregistro `a253b15`): la convergencia |log₁₀m| → 0 (mediana cruda
  0.0712, coincide con la publicada) es MÁS cerrada que la dinámica AR(1)
  propia de cada serie (nulo 0.102 [0.080, 0.135], p = 0.013) — no es pura
  regresión a la media — pero el contraste B (ventanas sin evento: 0.207,
  no convergen) la liga a la regla de selección. VEREDICTO 2
  pre-especificado: reportada, NO interpretada como firma del colapso.
- **5.2 — Cointegración hub-nodo** (`audits/COINTEGRACION_HUB_NODO_2026-10-26.md`,
  preregistro `e76545b`): B era-estable, 93.3% con ambos componentes I(1)
  pero solo **12.3% cointegrado** (Engle-Granger). Para ~82% de B el ajuste
  de potencia sobre R(t) es espurio como equilibrio; b queda como
  **descriptor de deriva**; los 51 pares cointegrados identificados por
  caso son los únicos legibles como relación. E3 descriptivo (3/234
  estacionario); ACO con n<8 no exigible.
- **5.3 — Modelo jerárquico de b** (`audits/MODELO_JERARQUICO_B_2026-10-26.md`,
  preregistro `4107679`): réplica del ancla fricción→b (ρ = −0.6503, n=721,
  aritmética confirmada) PERO el nulo de permutación por dominios da
  p = 0.053 (al borde, no pasa) y el MixedLM b ~ fric + (1|dominio) da
  pendiente −0.208 (SE 0.368, **p = 0.57**); por dominio ρ = −0.006. El
  p = 2.5×10⁻⁹⁷ queda medido como artefacto de independencia asumida.
- **5.4 — Prueba prospectiva ACO-A** (preregistro `df888d0`): cohorte
  cripto CONGELADA y versionada (472 pares vivos al corte 2026-08-31, 409
  candidatos), predicciones P1 (≥1 colapso, h(τ)>0), P2 (mediana Δ en
  [−3.270, −0.115]) y P3 (|ρ(b,Δ)| < 0.3) escritas con banda numérica;
  evaluación 2027-08-31 con criterios sellados. Convergencia a m≈1
  explícitamente NO predicha (5.1 la dejó ligada a selección).
- **5.5 — Fricción por caso** (`audits/FRICCION_POR_CASO_NPM_2026-10-26.md`):
  npm n=450, fricción 0..3 por paquete, UN dominio (la estructura que el
  ancla cross-dominio no tenía): ρ(fricción, b_subida) = **+0.0932**,
  p direccional (ρ<0 pre-registrado) = 0.976 → VEREDICTO 2: dirección del
  Axioma 5 NO respaldada por la vía limpia; el signo es contrario. El ancla
  fricción→b queda triplemente negativo.
- **Backcast de la prospectiva** (`audits/BACKCAST_PROSPECTIVA_2026-10-26.md`,
  a pedido del operador): la receta aplicada a la ventana pasada
  2025-08-31 → 2026-08-31 da **P1 ✓ (89 colapsos de 389) · P2 ✓ (mediana
  Δ = −0.944, en banda) · P3 ✓ (ρ = −0.191, n = 36, la ortogonalidad cripto
  mejor medida)**. La primera pasada con la literal del preregistro daba
  P3 falsa (|ρ| = 0.435) por artefacto de ventana — la ADENDA
  (`ADENDA_PROSPECTIVA_RECETA_2026-10-26.md`) fija la receta histórica
  exacta ANTES de que exista un solo dato de la ventana prospectiva.
- **Manuscrito r33** (`papers/snt_ssrn_v33{,_EN}.md`): adendo §16 con la
  tela integrada, la auditoría de clasificación y los dos controles (5.1,
  5.2); header a v2.7.1 con el DOI nuevo; listo para SSRN (requiere cuenta
  del autor).
- **Axioma 5 actualizado** (`papers/marco_teorico.md`): punto 6 nuevo con
  el control de estructura medido; punto 5 con el p=2.5e-97 como artefacto
  documentado. Etiqueta ANCLADO intacta (decisión del autor).

### Agregado

- **Verificador de claims** (`reconstruction_real/claims.yaml`,
  `code/verificar_claims.py`): 30 cifras del README ligadas a su CSV; el
  verificador falla si una cifra cambia en el README o en el dato sin
  actualizar la otra. Tests en `tests/test_claims.py`, incluida la detección de
  los tres modos de falla.
- **Línea base de la clasificación de la tela**
  (`code/tela_clasificacion_baseline.py`, informe
  `audits/TELA_CLASIFICACION_BASELINE_2026-10-25.md`): línea base mayoritaria,
  exactitud balanceada, nulo de permutación (por filas y por dominios) y
  leave-one-domain-out, con semilla fija. Reproduce al decimal las cuatro
  exactitudes publicadas. Resultado: por dominio, 50,7% queda por debajo de la
  línea base (60,5%) pero la exactitud balanceada (55,6%) supera el azar
  (11,1%); para el tono `φ`, ni el nulo por dominios (p = 0,39) ni LODO
  (p = 0,13) lo distinguen del azar.
- **Test de regresión de la auditoría integral v32**
  (`tests/test_auditoria_integral.py`): re-ejecuta la auditoría y exige los
  mismos estados y valores (rtol 1e-9) que el CSV versionado.
- **CI:** el workflow ejecuta `pytest reconstruction_real/tests` (28 pruebas).
  `pyyaml` entra a `requirements.txt`.

### Cambiado

- **README:** tabla «Estado de la evidencia» al inicio; el párrafo de
  clasificación de la tela incluye la línea base y las pruebas nuevas; aclarado
  qué versión archivan Zenodo (v2.5.0) y el manuscrito r32 (v2.6.1).
- **Lint:** `.flake8` ahora también falla en `F401` (imports sin usar), `F841`
  (variables asignadas y no usadas) y `F811` (redefiniciones). Se limpiaron 29
  casos en código activo sin cambiar resultados.

### Corregido

- **Rutas personales:** `hackerearth_verificacion.py` y
  `hackerearth_entrega_honesta.py` ya no apuntan a
  `/mnt/c/Users/.../Downloads`; usan `--raw` o la variable `SNT_ZERVE_RAW`.
  `make_collapse_landscapes.py` resuelve `figures/` relativo al repo.
- **Reproducibilidad:** el jitter del grafo en `matriz_mexico_ncuerpos.py` usa
  una semilla fija.

### Hallazgos abiertos (no corregidos; requieren decisión del autor)

- `reconstruction_real/code/rc1_superlineal.py` **no se ejecuta en `main`**:
  desempaqueta 5 valores de `ajuste_loglog` (devuelve 3) en las líneas 252 y
  268, y 2 valores de `comparar_modelos` (devuelve un dict) en la 269. El
  script quedó desfasado respecto de `snt_utils_v32.py`. Los CSV `rc1_*.csv`
  versionados no se pueden regenerar desde ese script tal como está.
- `tela_exogena.py` regenera los CSV con diferencias de última cifra
  (~1e-16) respecto a los versionados al cambiar de entorno numérico; no se
  puede exigir igualdad byte a byte para esos archivos.

## [2.7.1] — 2026-10-21 — Tela de incertidumbre integrada

*El corpus SNT de 721 casos no cambia de tamaño. Esta versión incorpora una
capa trazable de trayectorias reales y sombras explícitas, ligada al marco
teórico v34.*

### Agregado

- **Capa exógena de la tela:** 699 series reales (E3 234, B 446, ACO 18, G 1)
  y 50.813 puntos procedentes de fuentes versionadas. La reconstrucción de B
  reproduce 446/446 casos; E3 reproduce 233/234 dentro de ±0,01 en `b`.
- **Tela v2 integrada:** 740 trayectorias y 51.210 puntos; 699 series reales
  y 41 sombras para casos sin series crudas versionadas. Se corrige la lectura
  anterior del cometa: el origen común en `m=1` era un artefacto de las sombras.
- **Capa cimática:** placa continua, figuras por dominio, tonos, huellas y
  evaluación leave-one-out. En esta base, LOO alcanza 50,7% por dominio y
  66,2% por tono; es una medición exploratoria, no un clasificador calibrado.
- **Documentación y visualización:** informes de auditoría, datos derivados,
  scripts reproducibles y figuras PNG/SVG enlazados desde el README.
- **Casos explicados para lectores:** ejemplos concretos de uso de la tela en
  B, E3, ACO y G; guía de lectura de los ejes y una conexión con la prueba
  externa de npm, aclarando que npm aún no está integrado en la tela.
- **Orden pedagógico del README:** primero presenta SNT y la lectura de `b`,
  después ACO-A y la cautela de la banda `b ≥ 1`, y al final la tela integrada.

### Límites explícitos

- `u` sigue sin definición operativa (`NULL`); `φ` es postulado por dominio,
  no una variable continua medida.
- 41 trayectorias son sombras, no observaciones reales. El conjunto de 740
  trayectorias de la tela no sustituye ni amplía el corpus SNT de 721 casos.
- La dirección temprana→destino es descriptiva; ACO (`n=18`) no ofrece
  evidencia concluyente. La selección de E3 condiciona la matriz agrupada.

### Documentación — 2026-10-25

- El README se reorganiza para presentar la evolución de SNT desde `R(t)` y
  ACO-A hasta el marco de incertidumbre v34. Resume solo reconstrucciones y
  resultados auditados, separa series reales de sombras y explicita qué
  conclusiones siguen indecidibles o exploratorias.
- Se amplía la historia metodológica: sustitución del corpus antiguo no válido,
  auditoría de autocorrelación y pseudorreplicación, revisión de `b ≥ 1`,
  separación de ACO-A y desarrollo de proyección/incertidumbre. Las propuestas
  conceptuales y los resultados locales quedan diferenciados de la evidencia
  reproducida; no se presentan como confirmaciones universales.
- Se incorpora una síntesis del desarrollo empírico por dominios A–G y ACO-A,
  con resultados y límites enlazados a sus informes y preregistros. Se
  regeneran las figuras de la tela cimática desde los 51.210 puntos integrados
  (699 series reales y 41 sombras); sus títulos y leyendas reflejan ahora la
  composición v2 en vez de la versión anterior.
- Se documentan Zenodo DOI `10.5281/zenodo.19446521` y SSRN abstract `6418778`,
  aclarando qué release cubre el paquete de replicación, la revisión r32
  preparada y la diferencia entre las versiones archivadas/publicadas y el
  estado actual del repositorio.

## [Marco teórico v34] — 2026-09-14 — Capa de proyección
*Cruzado contra el corpus Shadow Node Theory v2.5.2. Las dos numeraciones son independientes: esta entrada versiona el marco teórico, no el corpus.*

### Agregado

- **Axioma 0.1 (ESTRUCTURAL) — Cubo de incertidumbre.** Corolario estructural del Axioma 0. Formaliza el volumen de estados `𝒞 ⊂ ℝⁿ × T`, instanciado de trabajo como `𝒞(u, m, τ)` con `u` = apertura de posibilidades, `m` = magnitud o capacidad de sostén, `τ` = fase normalizada. Lectura vinculante: **cubo de estados** (no de observación, no ontológico). Se declara de forma explícita que **`u` carece de definición operativa en todos los dominios actuales** y que el volumen opera en `(m, τ)` hasta que se resuelva: sin proxies, misma regla que rige las series vacías del Dominio G. Regla de admisión de ejes: un eje entra a `𝒞` con definición operativa en dos dominios o más; con uno es etiqueta, no coordenada. Responde al horizonte que el cierre de la v33 dejó escrito ("traducir los axiomas a variables, ejes y dinámicas dentro de un espacio 3D").

- **Axioma 0.2 (OBSERVABLE) — Sombra / proyección.** Establece la capa entre el cubo y el dato: `𝒮ᶿ = Π_θ(𝒞)`. Marco de medición obligatorio **`θ = (B, V, ρ, W, λ)`** — base de observación, selección de variables, resolución, ventana temporal y umbral de corte. Define cinco clases de corte admitidas, la **no identificabilidad** de `Π_θ` con sus tres consecuencias normativas, el criterio de **invarianza de proyección** (dos `θ` independientes, diferentes en al menos dos componentes, uno de ellos `B` o `V`), y la reconstrucción como **conjunto `ℛ`** en vez de elemento único. Se ancla el criterio en un caso real del repo: la autocorrelación del Dominio B (99.8 % de 446 casos, `n` efectivo mediano 2.2) es invarianza de proyección fallida.

- **Geometría de la fricción.** La fricción entra al Axioma 0.1 como **campo escalar `φ` sobre el volumen**, no como eje coordenado ni como parámetro por caso, apoyada en el Principio de Mínima Fricción de ACO-A §5 (flujo gradiente sobre un paisaje de estabilidad). El cubo deja de ser espacio neutro y pasa a ser paisaje; los seis paneles de `figures/fig_paisajes_colapso` son ese paisaje dibujado. Se declara que **`φ` está postulado y no medido** — hoy existe fricción por dominio (categórica, 11 dominios) y por caso (ordinal 1–6, cohorte 2008, n=6) — y que operacionalizarla a lo largo de un camino sigue siendo el pendiente prioritario que ACO-A ya registraba.

- **Extensión del Axioma 12 — Cimática del colapso.** Extiende el axioma del extremo de la forma que emerge al de la forma que aparece cuando un sistema pierde o reorganiza regiones del volumen. Toma los modos de ACO-A como familias morfológicas iniciales; fija las cuatro condiciones simultáneas para declarar subfamilia (residual no explicado por la familia madre, `n ≥ 3` en dos dominios o más, separabilidad no explicable por ruido ni por el `n` efectivo, invarianza verificada), con figura de "candidato" para quien cumpla tres de cuatro. Incorpora **cláusula anti-metáfora** explícita (analogía de forma, sin campo vibratorio, sin placa material). Acota el alcance actual al eje **acelera / no acelera** conforme a ACO-A §6.5, porque el piso sigue siendo factor y no variable medida. **Estatus del Axioma 12 sin cambio: CONCEPTUAL**, con condición escrita para pasar a METODOLÓGICO.

- **Etiquetas de estatus.** Tres nuevas: **ESTRUCTURAL** (modelo, obliga a definición operativa por dominio), **OBSERVABLE** (capa que se mide, exige `θ` declarado) y **ESPECULATIVO** (fuera del cuerpo axiomático, no citable como premisa).

- **Cláusulas metodológicas 6, 7, 8 y 9.**
  - **6.** Marco de medición obligatorio: toda figura, sombra o volumen lleva su `θ` completo en el pie; sin `θ` no se cita como evidencia. Aplica también a las figuras ya existentes en `figures/`.
  - **7.** Protocolo ciego con pre-registro: los descriptores morfológicos se calculan sobre la serie cruda `t/R` y **nunca** sobre `b`, `Δ` ni fricción, por ser insumos definicionales del modo; hipótesis fechadas antes de correr.
  - **8.** Prohibición de imputar descriptores faltantes; se registran como faltantes con motivo.
  - **9.** El alcance del marco no se encoge entre versiones: el marco es cosmológico, geofísico y evolutivo, y SNT está contenido en él. Un axioma que pierde anclaje cambia de etiqueta, no se borra ni se subordina.

- **Apéndice especulativo — cubo ontológico.** Se aísla la lectura ontológica del volumen fuera del cuerpo axiomático, junto a la capa humana de la v33, e impide su uso como premisa de resultados del marco o del paper empírico.

- **Cadena operativa.** Capa transversal de proyección que atraviesa los pasos medibles de la cadena 0–8: datos heterogéneos → sombra con `θ` → secuencia → repetición bajo `θ'` → reconstrucción del volumen → familias morfológicas.

### Modificado

- **Aclaración semántica.** "Tela" queda reservada con exclusividad para el Axioma 0. Todo material observado o reconstruido se denomina **sombra** (uso descriptivo) o **proyección** `Π_θ` (contexto matemático). La ambigüedad venía de la propia v33, que usaba "tela" para el lienzo del Axioma 0 y "la tela ya tejida" para lo que SNT describe.
- **Encabezado del documento.** Deja de subtitularse como marco *de* la Shadow Node Theory. Se declara el alcance real y la independencia de las dos numeraciones.

### Mantenido

- **Integridad de la v33.** La v34 es aditiva. Axiomas 1 al 12 intactos, cláusulas 1 a 5 intactas, cadena operativa original intacta. Ninguna cifra, dominio ni etiqueta de estatus de la v33 cambió de valor. Verificado línea por línea: las 115 líneas de la v33 desde la convención de estatus en adelante están presentes sin parafraseo.

### Pendientes declarados en esta versión

- Eje `u` del Axioma 0.1 sin definición operativa en ningún dominio.
- Campo de fricción `φ` postulado, no medido.
- El piso sigue siendo factor y no variable, lo que acota la cimática del colapso al eje acelera / no acelera.

### 2026-10-20 — Hallazgos empíricos y separación del material legado

- **README reorganizado:** los hallazgos empíricos auditados pasan al inicio;
  se reportan sus límites de reproducibilidad e inferencia y se enlazan los
  informes fuente. Los antiguos nombres de archivos se conservan sin exponer
  sus resultados supersedidos como evidencia actual.
- **Zerve integrado como snapshot histórico** en `Legacy/hackerearth_zerve/`;
  se incorpora el export de código y `canvas.yaml`, no el dataset propietario.
  Las métricas actuales de HackerEarth se enlazan desde el informe auditado,
  no desde la narrativa antigua de Zerve.
- **Material legado reubicado** en `Legacy/`: tres CSV históricos, tres
  scripts antiguos y dos figuras asociadas. El script de recálculo histórico
  apunta ahora a los CSV en su nueva ubicación.
- `.flake8`, `AGENTS.md` y las referencias de auditoría/documentación se
  alinean con la separación de `Legacy/`.

### 2026-10-18 — Verificación del reporte HackerEarth "Fractal V3" con datos

Informe: `reconstruction_real/audits/REVISION_REPORTE_HACKEREARTH_2026-10-18.md`.
Datos: `data/hackerearth_zerve/` (5 CSV versionados) + crudo no versionado
(SHA anclado). Script: `code/hackerearth_verificacion.py`.

- **Conteos del PDF reproducen exacto** (4,774 usuarios; cohortes 4,444/306/24;
  tiers 4,444/299/21/10) — el trabajo descriptivo del proyecto es verificable.
- **Circularidad demostrada empíricamente**: "High Risk" == cohorte Basic
  usuario por usuario (4,774/4,774); el modelo de retención reproduce AUC
  1.0000 con CSI_V3 (la variable que define la etiqueta) como feature top;
  CSI_V3 sola contra la etiqueta de churn da AUC 1.0000 — el 0.9994 del modelo
  de 284 features es peor que su propia etiqueta.
- **Prueba honesta temporal** (corte 2025-11-08, outcome 30 días de
  inactividad, features pre-corte): AUC **0.836 ± 0.038** (n=2,058) /
  **0.893 ± 0.041** (antigüedad ≥ 7d). El gap 1.0000→0.836 es la circularidad
  removida; cae en la vecindad de la corrección v32 (0.715 ± 0.019), validando
  la auditoría retrospectivamente.
- **Conexión con la auditoría v32**: el 0.9994 y el "precision 1.0" del PDF
  nuevo son las mismas cifras retiradas del preprint v30 (leaked ROC-AUC
  0.9994 → 0.715; ASI "precision 1.0" tautológica). La rama `zerve`
  (`a4fef75`) documenta el mecanismo; el Dominio D del corpus sigue
  NO_REPRODUCIBLE (los 3 casos no derivan de estos datos agregados).
- Recomendación al autor: no citar 0.9994/1.0 en ningún documento; el valor
  honesto del proyecto es la segmentación + matriz de acción + AUC ~0.84.
- **Entrega de los números reales** (`code/hackerearth_entrega_honesta.py` →
  `data/hackerearth_zerve/`): modelo temporal entrenado al corte 2025-11-08
  (AUC 0.836 ± 0.038, calibración 0.920 vs 0.927), score de los 4,774
  usuarios al fin de los datos, matriz 2×2 honesta (Reactivar 2,334 /
  Intervenir ya 2,259 / Cuidar 179 / Vigilar 2), señales dominantes
  antigüedad 25% + recencia 23% + días activos 16%. Documento de entrega:
  `data/hackerearth_zerve/NUMEROS_REALES_2026-10-18.md`.
- **SNT actualizada con los números reales**: SSRN r32 (EN+ES) RC7 con la
  verificación post-preprint; README tabla RC7 con el AUC honesto y la
  referencia a la entrega.

### 2026-10-18 — Desbloqueo de pendientes con datos (post-hoc, declarado)

Informe: `reconstruction_real/audits/RESULTADOS_DESBLOQUEOS_2026-10-18.md`.

**Resuelto**
- **E3 r2_raw**: re-descarga OWID byte-idéntica al snapshot anclado (SHA
  `8473d0f0…`); `e3_r2_raw.py` computa r2_raw con la receta verificada
  (233/234, E3_060 NA conservador). Corpus v6 regenerado: **r2_raw 720/721**
  (antes 487). SHAs nuevos en FUENTES.md.
- **WUP sin filtro ≥300k**: zip completo enumerado (SHA verificado) — la ONU
  no publica series por ciudad <300k. Pendiente cerrado como imposible con
  la fuente pública.

**Acotado**
- **APC**: comparación mismo-edad cohortes bancarias 1934 vs 1970 — la
  diferencia es selección por truncamiento (razón 0.25–0.62 joven, 0.85–0.92
  donde ambas completas), no efecto periodo.
- **Fricción → Δ**: ACO n=18 (canales documentados, post-hoc, a validar por
  el autor): ρ=−0.377, p=0.121 — la ρ=−1.000 de 2008 no generaliza. npm n=450
  (codificación pre-registrada): ρ=+0.163, p=0.0005, dirección anticipada.
- **npm hazard decreciente**: se mantiene dentro de cada cohorte de
  nacimiento (−0.47/−0.34/−0.77) — no es puro artefacto de mezcla.

**Scripts nuevos**: `e3_r2_raw.py`, `friction_aco_18.py`,
`npm_followup_cohorte_friccion.py`; `apc_separacion_crypto.py` extendido con
la sección mismo-edad. Todo determinista; descargas verificadas por SHA.

### 2026-10-17 — RC1 en dominios restantes (A, E2, C)

**Agregado**
- Informe `reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md` (pre-registro `4e9cb9e`).
- Fuentes nuevas versionadas: `data/us_census_poblacion_estatal_1900_2025.csv` (32 estados, FRED), `data/lynx_1821_1934.csv` (Rdatasets), `data/hare_lynx_1900_1920.csv` (dsem/CRAN, extraído de `.rda` con `pyreadr`).
- Script `reconstruction_real/code/rc1_dominios_restantes.py` (semilla `20261017`, determinista).
- Salidas SHA-256: `rc1_resto_{recetas,por_caso,calibracion,resumen}.csv`.

**Resultados**
- **A**: 1/4 reproduce (A_001 espuria, n=69 vs n=7) → no reproducible.
- **E2**: E2_01 reproduce exacto (b, R², DW); E2_02 no reproducible → calibración solo E2_01 (caso único).
- **C**: 23/23 reproducen (receta anual 1900-2025) → calibrado.
- P0 C: error AIC banda `b ≥ 1` = 22.6% → no interpretable (umbral 20%), pero muy lejos de E3/B (80-97%).
- P5 C: exponencial verdadera → `b ≥ 1` = **0.7%** (vs 70-100% en E3/B/ACO) → la tautología **no se replica** en series n=126.
- Series C: ρ AR(1) mediana 0.970, DW 0.032 → **12/23 casos no estimables** (`n_eff < 3`) bajo marco v32 (misma salvedad que B).
- Pendiente README "Test b ≥ 1 on the other domains' raw series": cerrado en lo cerrable (7 dominios con veredicto).

**Desviaciones declaradas**
1. C tiene 23 pares (no 22) → umbral ≥90% se cumple 23/23.
2. Descarga censo vía FRED (b) sin intentar census.gov (a) — FRED identificó la receta al primer intento.
3. E2 tratado por caso (listas de recetas distintas) no por dominio.
4. A_001 coincidencia espuria ignorada (n mismatch).

### 2026-10-17 — Corpus v6: p_exacto + r2_log/r2_raw y separación APC crypto

**Agregado**
- Script `reconstruction_real/code/corpus_p_exacto_r2_split.py` (determinista,
  sin descargas) → `reconstruction_real/data/snt_corpus_REAL_v6.csv` (SHA-256
  `0ebbd56a…`): enriquece el corpus v5 (721 casos) con `p_exacto` (sin
  truncado a 0.0), `r2_log` y `r2_raw`, `dw`, `rho_ar1`, `n_eff` donde las
  series raw lo permiten.
- **680/721 casos con `p_exacto`** (B: 446 desde `se_b`; E3: 234 desde
  `p_ols`; 41 sin serie raw → NA). Ningún `p_exacto` == 0.0 (en v5: 557
  truncados a 0.0).
- **680 casos con `r2_log`**, **487 con `r2_raw`** (split completado donde
  procede).
- Audit v32 bloque 5 actualizado para reportar conteos exactos vs truncados.
- Script `reconstruction_real/code/apc_separacion_crypto.py` (determinista,
  lee `data/aco_hazard_bandas.csv`): separación APC completa no identificable
  (`periodo = cohorte + edad` es dependencia lineal exacta); pendientes de
  edad por cohorte reportadas (cripto ACO +0.474/año; bancos 1970 +0.0014/año).

**Desviaciones declaradas**
- ACO: los IDs de `snt_corpus_aco_timeseries_v29.csv` no coinciden con los
  `id` del corpus v5 → no se pudo recomputar p_exacto/r2 para esos 18 casos;
  quedan NA.
- E3: `r2_raw` no disponible (series OWID crudas no versionadas en el repo);
  solo `r2_log` y `p_exacto`.

## [No publicado]

### Seguridad
- Los puertos publicados de `genomic_agent` para `mock_services` (`8081`) y
  `agent_core` (`8501`) quedan ligados a `127.0.0.1`, evitando su exposición en
  todas las interfaces del host.

### Añadido
- **Pre-registro del eje `u` por entropía condicional de transiciones.** Fija una
  compuerta de admisión sin proxy: dos dominios de cocientes, dos proyecciones
  independientes y pruebas de cobertura, invariancia, variación y no colapso a
  magnitud o dispersión antes de admitir `u` como coordenada de `𝒞`.
- **Implementación reproducible del evaluador pre-registrado de `u^H`.** Reconstruye
  los cocientes de Dominio B y cripto desde las fuentes versionadas, registra
  SHA-256 de entradas y salidas y aplica cada compuerta por dominio sin usar `b`,
  `Δ` ni fricción como descriptor.
- **Resultado pre-registrado del candidato `u^H`.** No queda admitido como eje:
  B (96 casos elegibles) y cripto (571) pasan cobertura, variación y no colapso,
  pero fallan invarianza entre `θ1` y `θ2` (medianas Spearman `−0.065` y `+0.076`,
  respectivamente). Por diseño, `u` sigue sin definición operativa; procedencia,
  CSV por caso y compuertas viven en
  `reconstruction_real/audits/RESULTADOS_EJE_U_TRANSICIONES_2026-10-17.md`.

### Corregido
- **Resumen de SSRN r32 alineado con la auditoría vigente.** Declara que E1 no es
  reproducible, retira la lectura que atribuía la asociación del corpus a un contraste
  entre epidemias y el resto, y describe las conclusiones de v30 como correcciones,
  acotaciones o retiros.
- **El régimen superlineal `b ≥ 1` queda sin respaldo como régimen físico, y RC1 queda
  cerrado como no decidible por AIC** (2026-10-02; pre-registro
  `preregistro/PREREGISTRO_RC1_SUPERLINEAL_2026-10-02.md`, commit `1a2ac0e`, informe
  `audits/RESULTADOS_RC1_SUPERLINEAL_2026-10-02.md`). Tres dominios con serie cruda,
  cada uno con su proxy y su calibración, sin agrupar ni ordenar (Axioma 0.1): E3 (234
  casos, 90 superlineales), B (446, 6) y las 18 series del ACO como control.
  - **Compuerta pre-registrada: los tres dominios resultan NO INTERPRETABLES.**
    Simulando desde una ley de potencia **conocida** con la σ y la ρ AR(1) de cada
    caso, el AIC elige otro modelo en el **80.3%** de las réplicas en E3, **96.8%** en B
    y **48.9%** en el ACO, dentro de la banda `b ≥ 1`. El umbral de admisión era 20%.
  - **Y el error crece con `b`** (E3: 14.1% → 57.0% → 88.6%). Eso activa el desenlace
    que el pre-registro declaró como el más informativo: **el hallazgo de la auditoría
    v32 —"a mayor `b`, peor ajusta la ley de potencia", ρ = −0.796 sobre 18 series—
    queda explicado como artefacto del estimador.** Es lo que el AIC produce aunque
    todos los casos sean leyes de potencia puras.
  - **La etiqueta sí se cae, por una prueba que no usa el AIC.** Una exponencial
    verdadera ajustada como ley de potencia produce `b ≥ 1` en el **99.9%** de las
    réplicas en la banda alta de E3 y en el **100%** del ACO, contra **0.0%** donde la
    `b` real es menor que 0.5. **`b ≥ 1` solo tiene significado si se mantiene por
    periodos muy largos (cavidad superlineal sostenida → cambio inminente). Si es
    transitorio/puntual, NO es superlineal: el sistema entra en ACO (Colapso Orbital
    Acoplado), es decir, colapso del sistema.** La banda `b > 1` de `snt_utils.py` —*"Satelización
    rápida sin fricción / Roche Radius"*— **no separa un régimen de un desajuste**, y
    el 14.1% (102 de 721) no es un conteo de régimen.
  - **El ρ no replica entre dominios:** −0.796 en el ACO, −0.250 en E3 y **+0.039 sin
    significancia en B**. Tres dominios, tres valores, uno con el signo contrario — la
    regla por dominio afirmándose sola.
  - Reproducción verificada antes de probar nada: E3 **233/234** (±0.01), B
    **446/446** (±1e-4), ACO **13/4/1 exacto**. E1 (4 casos, los 4 superlineales), F2
    (1) y F3 (1) no tienen serie cruda y se reportan como no testeables, sin imputar.
  - **Sexta vez el mismo patrón** —tras el 5.9×, el ROC-AUC filtrado, la precisión del
    ASI, el apego preferencial de N-cuerpos y la inferencia del Dominio B—: la
    aritmética estaba bien, la interpretación no.
- **El código deja de afirmar el régimen: se retiran las etiquetas de `b > 1`.**
  Consecuencia directa del resultado de RC1, señalada por el autor. `code/snt_utils.py`
  y `code/snt_utils_v32.py` emitían *"Satelizacion rapida sin friccion"* para `b > 1` y
  *"Satelizacion extrema (b>2)"* para `b > 2`. Como el umbral **no separa un régimen de
  un desajuste de forma** —una exponencial verdadera da `b ≥ 1` en el 99.9% de las
  réplicas—, las dos etiquetas pasan a **`"Exponente b>1 - sin clasificar (ver RC1
  2026-10-02)"`** y su equivalente para `b > 2`. Se conservan las bandas y sus límites
  para que las columnas de salida sigan siendo comparables; **lo que se retira es la
  afirmación, no la medición.** Las bandas por debajo de `b = 1` quedan intactas: la
  misma prueba midió 0.0% de falso `b ≥ 1` ahí, así que el hallazgo no las toca.
  Verificado antes de cambiar: ningún test asierta sobre esas cadenas y ningún CSV
  versionado las contiene.
- **`comparar_modelos()` lleva su advertencia de calibración en el docstring.** La
  función se documenta como "RC1 test" y su AIC supone residuos independientes;
  ahora dice con cifras que en la banda `b ≥ 1` se equivoca en el **80.3% / 96.8% /
  48.9%** de las réplicas (E3 / B / ACO) cuando los datos son una ley de potencia pura,
  y que `ganador` y `delta_aic_potencia` **no deben contarse como evidencia de forma a
  `b` alta** sin una calibración al lado.
- **Corregido el signo de una cifra de la auditoría v32.** La prosa de
  `audits/AUDITORIA_INTEGRAL_v32.md` tecleaba `rho = +0.657` donde corresponde negativo.
  El runner (`code/snt_auditoria_integral_v32.py:209`) siempre registró `−0.657`, su CSV
  de salida marca la fila `REPLICA_SIGNO`, y la tabla y la conclusión de esa sección
  siempre apuntaron en dirección negativa. Recomputado sobre las mismas 18 series:
  **ρ = −0.796, p = 0.0001**, idéntico al runner. Las otras cinco cifras del bloque
  reproducen exactas. Detectado al leer los resultados previos del eje **antes** de
  pre-registrar RC1.
- **La trayectoria de formas (potencia → lineal dentro de un caso) no recibe respaldo**
  (2026-10-02; pre-registro `preregistro/PREREGISTRO_DERIVA_FORMA_2026-10-02.md`,
  commit `e9a152c`, informe `audits/RESULTADOS_DERIVA_FORMA_2026-10-02.md`). Tres
  brazos: Dominio B (446 pares, fricción 3, cociente), cripto (571 cocientes
  moneda/BTC, fricción ≈ 0) y npm (450 paquetes, fricción ≈ 0, nivel).
  - **El contraste entre dominios se retira por inadmisible** (corregido el mismo día,
    a señalamiento del autor; auditoría completa en
    `audits/AUDITORIA_REGLA_POR_DOMINIO_2026-10-02.md`). El estadístico principal
    —Dominio B 10.1% − cripto 55.5% = −45.4 puntos— compara tres proxies distintos en
    tres cavidades distintas, y el **Axioma 0.1** no licencia leerlo como medición de
    la fricción: *"cada eje tenga definición operativa por dominio... no entra en
    ningún ajuste para ese dominio"*. Se conserva el número por transparencia, no como
    resultado. Agravante: la nota del **Axioma 5** ya registraba que ese ordenamiento
    por fricción se probó pre-registrado el 2026-09-27 y **falló en las cinco
    variantes**, y el dominio digital **ya estaba codificado** en ese eje como "D2
    cuotas digitales — baja (1)"; la afirmación de que faltaba ubicarlo era falsa.
  - **Y ese único resultado positivo es un artefacto de selección.** En cripto,
    **70.1% de las series tienen su máximo dentro de su primer 10%**, porque un
    exchange lista una moneda cuando está en auge. Partiendo por posición del pico, la
    deriva descendente va de **57.5%** (pico temprano) a **0.0%** (pico tardío).
    Diagnóstico post hoc, etiquetado como tal.
  - **El resultado negativo del Dominio B es interpretable**, porque tiene el **mejor
    poder** de los tres (31.7% contra una deriva de 1.5 → 0.5) y la **menor** detección
    (10.1%, contra 11.9% ascendente: simétrico, es decir nulo).
  - **El cruce de `b = 1` no ocurre:** 0.0% en el Dominio B, 0.4% en cripto. Cripto no
    se vuelve lineal, se pasa de largo hasta −2.3.
  - **Sin firma pre-colapso:** en npm, extinguidos 17.1% contra persistentes 14.7%, y
    los extinguidos con deriva mediana **+0.187**.
  - **Consecuencia, leída por dominio:** en el Dominio B `b` se comporta como
    constante dentro del caso al poder disponible, así que el régimen superlineal **no**
    es "un caso atrapado temprano en su trayectoria". El pendiente de RC1 se queda
    donde estaba. En cripto y npm no hay resultado interpretable: uno es artefacto de
    listado y el otro tiene 6.7% de poder.
- **Auditoría de la regla por dominio sobre toda la ronda del 2026-10-02**
  (`audits/AUDITORIA_REGLA_POR_DOMINIO_2026-10-02.md`). Revisa **todas** las
  afirmaciones de la ronda, no solo la señalada, contra el Axioma 0.1 y el Axioma 2, y
  fija la distinción que decide cada caso: entre dominios solo se admiten réplica
  independiente, refutación de un universal por contraejemplo y conteo de resultados
  independientes; no se admite ordenar dominios en una escala compartida ni leer su
  diferencia como medición. **Resultado: se retiran 2 afirmaciones, se reformula 1, y
  los otros tres bloques de la ronda —npm, rango-tamaño internacional y valor puntual
  del Dominio B— sobreviven íntegros**, porque se construyeron como pruebas
  independientes por dominio con nulo por dominio. El bloque que falla es el único
  diseñado como contraste entre cavidades. Se añade la regla como sexto criterio de
  admisión en `CASOS_DE_USO.md` y se registra la causa de raíz: el pre-registro se
  escribió antes de leer el marco y los resultados previos del eje.

### Añadido
- **Hallazgo de instrumento: el momento de listado de un exchange es un sesgo de
  selección de primer orden** para análisis temporales en cripto. 70.1% de 571 series
  de Binance empiezan dentro del 10% de su máximo (mediana de la posición del máximo:
  0.019). Anotado en `data/FUENTES.md` para quien reutilice esos datos. Es la cuarta
  vez que este proyecto se topa con esta clase de defecto —tras el filtro de ciudades
  ≥ 300 mil de la WUP, el ROC-AUC filtrado y la precisión tautológica del ASI— y la
  primera que se detecta **antes** de publicar.
- **Herramienta reutilizable: nulo simulado por caso para derivas de exponente.** A
  ρ = 0.94 con `b` verdaderamente constante mantiene 4.7% de falso positivo contra el
  5% nominal, en el mismo régimen donde el OLS del Dominio B tiene 59.5%.
  `code/deriva_forma_friccion.py`, con su tabla de poder por brazo.
- **El bloque de resultados de la auditoría v32 pasa a mostrar el `ρ = −0.796, p =
  0.0001` recomputado**, reemplazando el `−0.657, p = 0.0031` publicado (decisión del
  autor, 2026-10-03, a petición de la revisión del PR #54). El motivo del cambio es el
  que la revisión dio: el bloque contradecía a la nota que lo sigue, y un lector se
  topaba con una cifra desnuda refutada cuatro líneas después. **La cifra publicada no
  se pierde**, y queda en los dos lugares que le corresponden: la nota fechada debajo
  del bloque, y la **columna de valor esperado del runner**
  (`code/snt_auditoria_integral_v32.py:209`), donde la auditoría la compara contra el
  recómputo y marca la fila `REPLICA_SIGNO`. Ese valor esperado **no se toca**: poner
  ahí el −0.796 haría que la auditoría se comparara contra sí misma y dejara de señalar
  la discrepancia. Lo que se corrigió el 2026-10-02 —y sigue corregido— fue el **signo**
  de la prosa, que decía `+0.657` cuando el runner siempre registró `−0.657`.
- **Y de paso, una afirmación de esa misma sección que RC1 dejó obsoleta.** El informe
  v32 cerraba con *"A mayor b, peor ajusta la ley de potencia"*. RC1 (2026-10-02)
  partió ese enunciado en dos y la sección ahora lo dice: (1) **queda retirado como
  hallazgo sobre los sistemas**, porque simulando desde una ley de potencia **conocida**
  el AIC se equivoca de modelo en el 80.3% / 96.8% / 48.9% de las réplicas de la banda
  `b ≥ 1` y el error **crece con b** — era el estimador, no las cavidades; (2) **pero la
  etiqueta sí se cae**, por evidencia que no usa el AIC. Se añade también que esa ρ no
  se promedia con las de los otros dominios: por Axioma 0.1 son tres resultados y **no
  concuerdan** (−0.796 ACO, −0.250 E3, +0.039 n.s. Dominio B).
- **Se implementan los dos puntos secundarios pre-registrados que faltaban en la
  prueba de deriva**, S2 y S4, a señalamiento de la revisión del PR #54. La primera
  versión del informe los **omitió sin declararlo**, que es exactamente el defecto que
  un pre-registro existe para impedir; queda escrito en la sección de desviaciones del
  informe y no en una nota al pie. Los dos van **en contra** de la hipótesis del autor:
  - **S2 — la bimodalidad de los ambientes digitales no aparece.** El pre-registro fijó
    el punto pero no el umbral de "cae" ni un estadístico, así que se declaran como
    operacionalización posterior: retención `r` = mediana de la última ventana / máximo
    de la serie, cae si `r < 0.10`, se mantiene si `r ≥ 0.90`. Cada brazo digital se
    compara contra **su propio nulo** (`b` constante con su ρ y su σ, 299 réplicas),
    porque con `b` negativa una serie baja sola. Resultado: el hueco en medio **no
    existe, es lo contrario** —la banda gradual sale más llena que su nulo, +6.4 puntos
    en cripto y +6.2 en npm—; la fracción que cae es **menor** que la del nulo (70.1%
    contra 76.7%; 43.8% contra 50.0%); y la banda "se mantiene" está casi vacía en los
    datos **y en el nulo** (0.5%/0.3% y 0.0%/0.0%), así que **no es medible** con esta
    definición y su vacío no se reporta como hallazgo. El empinamiento de la caída da
    −3.474 en cripto y **+2.867** en npm, y ninguno es interpretable: el primero es el
    brazo del artefacto de listado, el segundo el del crecimiento del ecosistema.
  - **S4 — los `b ≥ 1` no están "atrapados temprano", y la respuesta es por dominio.**
    `b ≥ 1` se usa como corte numérico y no como régimen, porque RC1 ya le quitó ese
    estatus. **Dominio B da lo contrario de la predicción:** sus 6 casos arrancan con
    `b` de ventana 0.007 —indistinguible del resto— y terminan en `b` global 1.082, con
    **0.0%** de deriva descendente contra 10.2% del resto del brazo. **npm es
    compatible:** arrancan en 1.110 y derivan abajo en 33.3% contra 13.4%, pero con
    6.7% de poder, en el brazo de nivel y con 33 casos. **Cripto tiene n = 2** y no
    dice nada. La consecuencia no se sostiene como enunciado general.
  - Reproducibilidad: S2 usa un generador propio (semilla `20261004`) para no desplazar
    el consumo del RNG de los puntos ya publicados. **Verificado:**
    `deriva_forma_por_caso.csv` conserva su SHA-256 al bit; solo cambia
    `deriva_forma_resumen.csv` y solo por las filas nuevas. Hash actualizado en
    `data/FUENTES.md`, con el anterior anotado al lado.
- **El brazo npm de la prueba de deriva pasa a ser reproducible sin el crudo**, a
  señalamiento de la revisión del PR #54: su insumo era
  `data/raw_npm/descargas.jsonl.gz`, 15 MB, **no versionado y sin hash registrado**, de
  modo que el resultado no era verificable por nadie más.
  - Se registra el **SHA-256 del crudo exacto** que se usó
    (`455acba1…1ac71`, 15,486,679 bytes) en `data/FUENTES.md`.
  - Se versiona el **agregado mensual** que el brazo consume de verdad:
    `data/npm_descargas_mensuales_deriva.csv.gz`, 35,002 filas `nombre,mes,descargas`
    para los 450 paquetes de la cohorte, **183 KB** en vez de 15 MB
    (`20fc2f6b…8345b`). Es el patrón que el repo ya seguía con
    `owid_covid_casos_totales.csv.gz` y `binance_cierres_diarios.csv.gz`.
  - `deriva_forma_friccion.py` prefiere el derivado y recae en el crudo con un
    `warning` en el log si no está. Conserva el orden de paquetes del crudo, no el
    alfabético, porque el nulo por caso consume el RNG caso por caso y reordenar
    cambiaría las réplicas. **Verificado:** con el derivado, `deriva_forma_por_caso.csv`
    y `deriva_forma_resumen.csv` reproducen sus SHA-256 registrados **al bit**.
  - De paso se corrige en `data/FUENTES.md` la nota de calidad del valor puntual, que
    seguía diciendo "ninguno de ellos es admisible", y en el encabezado del informe de
    deriva la frase "no recibe respaldo en ninguno de los tres brazos", que atribuía a
    cripto y npm un negativo que su poder (11.7% y 6.7%) no sostiene.
- **El valor puntual del Dominio B vuelve a cerrarse como INDECIDIBLE** (2026-10-03,
  14:47 UTC; adenda `preregistro/ADENDA_RECALIBRACION_DOMINIO_B_2026-10-03.md`
  comprometida **antes** de correr —commit `8952d59`, 14:34:56 UTC, contra un arranque
  de corrida a las 14:36:16—, script `code/dominio_B_recalibracion.py`, informe
  `audits/RESULTADOS_RECALIBRACION_DOMINIO_B_2026-10-03.md`, salida
  `data/dominio_B_recalibracion.csv`). **Esto revierte el cierre en 33/156 de la misma
  mañana.**
  - **La cifra.** Con `N = 200,000` —estrato estimable de **69,827** casos— `ar1_inf`
    mide **7.962%** de falso positivo, IC95 de Wilson **[7.76%, 8.17%]**, contra el 7.1%
    que midió con 2,000. Queda **fuera** de la banda `[2.5%, 7.5%]` por 0.46 puntos, y
    su intervalo **ni toca** el techo. Ninguno de los doce métodos es admisible: el
    segundo mejor, `gls_pw`, mide 12.9%. Por la regla del pre-registro base, **el valor
    puntual no se declara** y el 33 **vuelve a ser cota conservadora**, no estimación.
  - **Las dos corridas no se contradicen.** Las **doce** estimaciones de 200,000 caen
    **dentro** del IC95 de la corrida de 2,000, y el poder de `ar1_inf` reproduce a la
    décima (84.03% contra 84.1% a `b = −0.30`). Son dos mediciones independientes
    —semillas `20261002` y `20261003`— de la misma cantidad, y concuerdan. **El 7.1% no
    era un error ni un defecto de código: era el mismo número con 1/10 de la precisión,
    caído del lado bajo de su propio intervalo**, lo bastante bajo como para cruzar el
    techo por 0.4 puntos.
  - **Y era el riesgo declarado.** La reserva 1 del informe, escrita antes de medir
    esto, decía literalmente *"con otra semilla el método podría medir 7.6% y quedar
    fuera"*. Midió **7.96%**. La reserva no era una formalidad: se cerró, y se cerró en
    contra.
  - **La regla de decisión se fijó antes y se honró como cayó.** La adenda declaró por
    anticipado que gobierna el estimado de 200,000 —mide lo mismo con error diez veces
    menor—, que la banda `[2.5%, 7.5%]` **no se toca**, y que si `ar1_inf` salía arriba
    de 7.5% el valor puntual volvía a no declararse con el informe reescrito en esa
    dirección. Es el desenlace que se publicó, con el mismo detalle que habría tenido
    el que confirmaba el cierre.
  - **Dos validaciones del propio diseño.** El estrato simulado reproduce la proporción
    real con tres cifras —**34.91%** contra 34.98% en los datos—, que con 200,000
    réplicas deja de ser indicativo y pasa a ser verificación estricta de la
    estratificación por el caso de origen. Y `ar1_inf` sigue devolviendo **33 de 156**
    sobre los datos reales, recomputado de forma determinista.
  - **Lo que sí queda más firme.** La cuantificación del 374/446 publicado: el OLS con
    el que se construyó el corpus rechaza la nula el **58.0%** de las veces bajo la nula,
    ahora con un IC95 de **[57.6%, 58.4%]** en vez de [55.9%, 63.0%].
  - **Regla de operación nueva, y es la lección del bloque:** **la precisión de la
    simulación se dimensiona contra el ancho de la regla de decisión, antes de
    pre-registrarla.** El pre-registro base fijó `N_SIM = 2,000` para decidir con una
    banda de 5 puntos de ancho, cuando con 733 casos en el estrato el error Monte Carlo
    es de ±1.9: la admisibilidad la decidía el ruido de simulación y no el método. Ese
    es el defecto de procedimiento del bloque, y es del pre-registro, no de la corrida.
  - El script original y sus salidas **no se tocaron**: la recalibración escribió sus
    propios archivos, y el informe del 2026-10-02 **se conserva sin recortar** con un
    bloque de supersesión al inicio, porque es el registro de una decisión tomada
    correctamente sobre la mejor medición disponible en su momento.
- **La retractación de la banda `b > 1` se propaga al código que faltaba.** La
  retirada de la etiqueta "Roche Radius" (RC1, 2026-10-02) se había aplicado a
  `code/snt_utils.py` y `code/snt_utils_v32.py`, pero tres lugares seguían
  afirmando el régimen retirado, a señalamiento de la revisión del PR #54:
  - `delta/snt_market_core.py`: el enum `DominanceRegime` tenía `ROCHE_RADIUS` y
    `EXTREME`, y `classify_regime()` los devolvía para `b > 1.0` y `b > 2.0`. Pasan a
    `UNCLASSIFIED_B_GT_1` y `UNCLASSIFIED_B_GT_2`, con la razón de la retirada en el
    docstring del módulo y la nota de que quedan en sincronía con `snt_utils`.
    **Cambio visible para consumidores:** la cadena `regime` que emite `delta_engine`
    para `b > 1` ya no es `"roche_radius"` ni `"extreme"`. Ningún artefacto versionado
    la cargaba (`delta/real_delta_signals.json` solo tiene bandas por debajo de 1).
  - `dashboard/app.py`: la anotación del trazo `b = 1` decía "Roche Radius (b=1)" y
    pasa a "b=1 (unclassified above)"; el bloque de bandas de la pestaña de teoría
    explica por qué queda sin clasificar; y la fila RC1 de la tabla de
    falsabilidad pasa de "NOT REFUTED" a **"NOT DECIDABLE BY AIC" (2026-10-02)**,
    que es lo que el informe concluyó.
  - `README.md` y `reconstruction_real/code/generate_figures_v29.py` (con su
    `figures/figure_captions_v29.txt` versionado): el bloque de bandas y el pie de la
    Figura 1 citaban la etiqueta. Los trazos `b = 1` de las figuras no llevan texto,
    así que no hubo que regenerar ninguna imagen.
- **El valor puntual del Dominio B se cierra en 33 de 156 estimables (21.2%)**
  — ⚠ **SUPERSEDIDO el mismo día a las 14:47 UTC por la recalibración a N = 200,000;
  ver la entrada de arriba. El valor puntual NO se declara.** La entrada se conserva
  porque documenta el defecto de estratificación y la decisión intermedia.
  (2026-10-02, **corregido 2026-10-03**; pre-registro
  `preregistro/PREREGISTRO_DOMINIO_B_PUNTUAL_2026-10-02.md`, commit `05bc9ee`,
  informe `audits/RESULTADOS_DOMINIO_B_PUNTUAL_2026-10-02.md`). Era el último número
  abierto de la teoría.
  - En vez de elegir una corrección por autoridad —el razonamiento que produjo el
    120/156 imposible de Newey-West— se midió la de cada una: 2,000 casos sintéticos
    con `b = 0` y la terna `(n, ρ, σ)` de un caso real, donde todo rechazo es un falso
    positivo por construcción. **Uno de los doce métodos cae en la banda de admisión
    [2.5%, 7.5%]** fijada por anticipado: la cota inferior AR(1), con **7.1%**. Los
    demás quedan fuera: Prais-Winsten GLS 11.3%, bootstrap por bloques 15.6%,
    Newey-West 40.8%, y el **OLS con el que se construyó el corpus, 59.5%**.
  - **El método admisible no lo es por ser ciego:** su poder es **84.1%** a
    `b = −0.30` y 95.6% a `b = −0.60`. Es el menos potente de los doce —los otros once
    compran poder gastando tamaño— pero detecta cinco de cada seis efectos moderados.
  - Sobre los 446 casos reales la cuenta va de **33 a 134 de 156** según el método.
    Ese abanico, con los mismos datos y la misma hipótesis, es el argumento de por qué
    la calibración tenía que decidir en lugar de la autoridad del método.
  - **Tres reservas van con el número**, escritas en la §6.1 del informe y no después:
    (1) la admisión es **marginal** —7.1% está a 0.4 puntos del techo de la banda y su
    IC95 de Wilson, [5.5%, 9.2%], la rebasa—; (2) el chequeo pre-registrado "¿cae
    dentro de [33, 112]?" es **tautológico** para este método, porque `ar1_inf` *es*
    el estimador que produjo la cota inferior, así que se satisface en el borde exacto
    y por construcción; (3) al ser el menos potente, el 33 se lee **"al menos 33 de
    156"**, no "exactamente 33".
  - **Consecuencia:** el Dominio B conserva capacidad inferencial, **reducida en un
    factor de 11** respecto a lo publicado (33 contra 374 de 446). Las 446 `b` siguen
    siendo descripciones válidas y reproducibles. Ni el exponente ni la dirección de
    los hallazgos del dominio cambian. El 374/446 queda **cuantificado** en vez de
    solo sospechado: el procedimiento que lo produjo rechaza el 59.5% bajo la nula.
  - Cuatro validaciones del propio diseño: 446/446 series reproducen su `b` publicada
    con |Δ| ≤ 1×10⁻⁴, `nw_auto` devuelve el 120/156 de la auditoría, `ar1_inf`
    devuelve el 33/156 publicado y el estrato simulado reproduce la proporción real de
    estimables (36.7% contra 35.0%).
  - **Corrección del 2026-10-03 (defecto de estratificación).** La primera corrida
    concluía lo contrario —ningún método admisible, valor puntual indecidible— porque
    el estrato de estimabilidad de la simulación se clasificaba por la **realización
    simulada** en vez de por el **caso real de origen**. Con `b = 0`, ρ se subestima
    en series cortas, `n_eff` sale inflada y el 86.9% de las simulaciones caía en un
    estrato que en los datos reales es del 35.0%, contaminado con casos de ρ alta.
    Todas las tasas salían demasiado pesimistas. Corregido, el estrato pasa a 36.7% y
    las doce tasas bajan entre 4.6 y 13.1 puntos; una sola cruza la banda. El defecto
    lo detectó la revisión automatizada del PR #54. El informe trae las dos tablas de
    números y declara la corrida doble; el punto 3 sobre datos reales es idéntico al
    dígito en las dos corridas, porque no toca la simulación.
- **Corregido el diagnóstico de Newey-West.** La auditoría anotaba que subcorrige *por
  la ρ alta*. Con **ruido blanco puro** (ρ = 0, n = 69, `b` = 0) ya rechaza el 12.2%
  —y el 25.2% con rezago `n/4`— contra un 5% nominal: el estimador HAC está mal
  calibrado **a estos tamaños de muestra**. La ρ ≈ 0.94 empeora el cuadro, no lo causa.
- **La cota superior del Dominio B es 112 o 113, según el redondeo.** Recomputada
  desde las series crudas da 113. La diferencia es un único caso, `B042`
  (Belgium→Spain), cuyo p vale 0.0490 con el `dw` sin redondear y 0.0503 con el `dw`
  redondeado a tres decimales del CSV versionado. Ninguna de las dos está mal; lo que
  muestra es que la cota superior es frágil en el margen. La cota inferior da 33 por
  las dos vías.
- **La lectura de apego preferencial del Módulo de N-cuerpos se retira** (2026-10-02;
  pre-registro `preregistro/PREREGISTRO_LOGNORMAL_2026-10-02.md`, commit `9718808`,
  informe `audits/RESULTADOS_LOGNORMAL_2026-10-02.md`). La comparación contra la
  lognormal que el README declaraba pendiente desde la auditoría v32 ya está hecha, y
  **la ley de potencia pierde**: sobre la curva rango-tamaño la lognormal da R² crudo
  0.9755 contra 0.8377, con ΔAIC = 65.04 e igual número de parámetros. La prueba de
  distribución de Clauset no puede decidir (p = 0.974; Vuong p = 0.75), y una prueba
  de poder pre-registrada explica por qué: con n = 32 y 0.81 órdenes de magnitud, el
  procedimiento no descarta la ley de potencia en **964 de 1,000** muestras que son
  lognormales por construcción. La medición no cambia (b = −0.4732 replica exacto) ni
  el gradiente compuesto de Tlaxcala (9.3×), que no depende de la forma de la
  distribución.
- **El README decía que la serie rango-tamaño no estaba en el repositorio.** Sí
  estaba: `data/matriz_mexico_32.csv`, con los 32 valores de `pib_pc`, y el ajuste
  publicado se regenera exacto desde ahí. La comparación llevaba declarada como
  bloqueada por un dato falso.
- **Discrepancia de R² del módulo explicada:** el 0.8705 de `mexico_nbody_real.csv` y
  el 0.8377 del README son la misma cifra en escala logarítmica y en escala cruda, el
  mismo defecto de reporte que la auditoría v32 documentó para el corpus.
- **Los códigos "Extra-Regio" de Eurostat contaminaban los niveles NUTS.** Eurostat
  publica, por país y por nivel, un código residual (`BEZ`/`BEZZ`/`BEZZZ`,
  `FRZ`/`FRZZ`/`FRZZZ`, …) con la actividad económica que no puede asignarse a ninguna
  región: embajadas, plataformas marinas, buques. Son 16 por nivel, tienen la longitud
  de código correcta y pasaban el filtro de exclusiones. **No son unidades
  territoriales**, ocupaban toda la cola baja de la UE —desde 22.62 MIO_EUR— e
  inflaban el rango dinámico europeo de ~3 a 4.5 órdenes de magnitud, que es la
  cantidad decisiva del método de Clauset. Se excluyen con `es_region()`; la corrida
  que los incluía quedó descartada. Conteos corregidos: 111 NUTS1, 293 NUTS2,
  1,327 NUTS3. Anotado en `data/FUENTES.md` para quien reutilice `nama_10r_3gdp`.
- **`nbody_lognormal_clauset.py` configuraba el registro al importarse**, así que al
  reutilizarlo desde la réplica se adueñaba del logger raíz y sobrescribía el log de
  México. Corregido en los dos scripts; el log de México se regeneró y
  `nbody_lognormal_resultados.csv` queda idéntico bit por bit.

### Añadido
- **Apartado nuevo: `CASOS_DE_USO.md`.** Índice de las aplicaciones de la teoría
  **fuera del corpus de 721 casos**, con el protocolo común obligatorio (pre-registro
  antes del primer byte y citado por su hash, ceguera declarada, se reporta todo
  resultado, log, SHA-256 en `data/FUENTES.md`, sección de desviaciones, semilla
  fija), los dos casos completados (capa ACO-A en npm; réplica internacional del
  ajuste rango-tamaño), los dos bloqueados por acceso a datos (ZEE mexicana y
  N-cuerpos municipal, con la causa técnica verificada: bloqueo del lado del origen
  en los CDN mexicanos), la tabla de **lo que los casos de uso le han hecho a la
  teoría** —tres de seis filas negativas— y los cinco criterios para proponer un caso
  nuevo. Enlazado desde el README y desde el árbol del repositorio.
- **Réplica internacional del ajuste rango-tamaño de N-cuerpos** (2026-10-02;
  pre-registro `preregistro/PREREGISTRO_RANGO_TAMANO_2026-10-02.md`, commit
  `5b97328`, informe `audits/RESULTADOS_RANGO_TAMANO_2026-10-02.md`). Seis niveles
  territoriales de Brasil y la Unión Europea, de 27 a 5,570 unidades, para resolver
  si el hallazgo de México era general o una peculiaridad de n = 32.
  - **La lognormal gana en 5 de 6 niveles** (ΔAIC de +41 a +4,868) y en **4 de 4**
    con cantidades per cápita. La hipótesis pre-registrada de que ganaría en todos
    **falla**: los 5,570 municipios de Brasil favorecen la ley de potencia
    (ΔAIC = −914.6, b = −1.394), y así se reporta.
  - **La prueba de bondad de ajuste de Clauset nunca alcanza poder suficiente.** La
    tasa de falso "sobrevive" va de 96.8% (n = 27) a **42.6% (n = 5,570)**, siempre
    por encima del umbral del 20% fijado por anticipado, así que el punto 3 **no se
    interpretó en ningún nivel**. El 96.4% de México no era una limitación mexicana:
    es la curva de poder del método.
  - **El "artefacto de n" queda descartado** por un diagnóstico post hoc
    (`code/rango_tamano_diagnostico.py`, etiquetado como no pre-registrado): con el
    rango dinámico de Brasil fijo en 4.66 órdenes, la ley de potencia gana en 93–99%
    de 200 réplicas a **todos** los tamaños entre n = 27 y n = 2,785. No hay motivo
    para revisar la retirada del 2026-10-02, que **se refuerza**.
  - **Pero el rango tampoco explica la diferencia.** Los 1,327 municipios mayores de
    Brasil y las 1,327 regiones NUTS3 de la UE tienen el mismo n, rango casi igual
    (3.05 contra 3.11), σ casi igual (1.05 contra 1.12) y b casi igual (−1.057 contra
    −1.047), y dan **veredictos opuestos y aplastantes** (−2,919 contra +4,868). Es
    una diferencia de forma entre los dos sistemas cuya causa queda **sin
    identificar**, y obliga a matizar la afirmación de invariancia para la forma de la
    distribución de tamaños (no para el eje de satelización ni para ACO-A).
  - Control de consistencia: México con `pib_pc` reproduce en la tubería nueva el
    ΔAIC = 65.04, b = −0.4732 y R² 0.8705 / 0.8377 ya publicados.
- **Capa ACO-A en el ecosistema npm** (2026-10-02; pre-registro
  `preregistro/PREREGISTRO_NPM_2026-10-02.md`, commit `3ff9fca`, informe
  `audits/RESULTADOS_NPM_2026-10-02.md`). Aplicación independiente, fuera del corpus
  de 721 casos: cohorte de 450 paquetes muestreados de un marco de 4,446,361.
  Ortogonalidad b ⊥ Δ **respaldada** (ρ = +0.114, IC [+0.016, +0.209]), con el signo
  opuesto al de cripto, así que RC9 deja de depender de un solo dominio y un solo
  ciclo de mercado. Positividad del hazard **no respaldada** (tres bandas de edad sin
  fines) y forma **decreciente** (ρ = −0.716, p = 0.013 a dos colas): tercer dominio,
  tercera forma. Modos de colapso **no evaluable** (la regla selecciona 1 caso).

## [2.6.1] — 2026-09-27

Parche, sin análisis nuevos: cifra corregida de E3, runner de la auditoría con las
filas antes bloqueadas, entrada retroactiva [2.5.3] y preprint de SSRN **r32** con
los resultados del pre-registro. El corpus de 721 casos no cambia. PR
[#47](https://github.com/Inzainos/The-shadow-Node-Theory/pull/47) a
[#49](https://github.com/Inzainos/The-shadow-Node-Theory/pull/49).

### Añadido
- **Preprint SSRN, revisión r32** (2026-09-27, a pedido del autor, que ahora pide
  subir a SSRN todo lo nuevo): `papers/snt_ssrn_v32_EN.md` (+ `.pdf`, `.docx`),
  versión en español `papers/snt_ssrn_v32.md` (+ `.pdf`, `.docx`) y el texto del
  formulario `papers/SSRN_revision_v32.md` (título, resumen de 2,007 caracteres,
  palabras clave, JEL, comentarios). Parte de la r31 (que no se subió) y agrega los
  resultados del pre-registro del 2026-09-27: disparadores a ciegas respaldada
  (§5, nueva tabla de 8 casos; Hallazgo 3), prueba de fricción con dominios nuevos
  no respaldada (Hallazgo 1, nueva tabla de 7 dominios), E3 reproducido desde las
  series crudas con la cota AR(1) conservadora 176/198 y E1 no reproducible (§3.3,
  Hallazgo 2, §9), hub comercial variable en el tiempo no respaldada (Hallazgo 4
  (d)), cohortes ampliadas de ACO-A (§13.1–13.2, RC-Δ1/RC-Δ3), exclusión del
  dominio D del n = 714, límites de las pruebas pre-registradas (§9), líneas
  futuras resueltas y abiertas (§15.3) y referencias de las fuentes nuevas (WUP
  2018, OWID, StatCounter, FDIC, Binance). Título y pie pasan a v2.6.1. La r31 y su
  formulario quedan como registro (`SSRN_revision_v31.md` marcado como sustituido,
  nunca subido); la v30 queda intacta.

### Corregido
- **Preprints alineados con RC1 ampliado y persistencia de `b ≥ 1`**
  (2026-10-20). Se conservan los resultados recientes del corpus v6 y de RC1
  por dominio; se aclara que el aparente empeoramiento del ajuste con `b` se
  reproduce bajo simulaciones de leyes de potencia conocidas y no se atribuye a
  los sistemas. `b ≥ 1` se trata como régimen solo si persiste durante periodos
  muy largos; un valor transitorio o puntual se interpreta en el marco como
  entrada en ACO. Las figuras ACO regeneradas en `main` se mantienen vigentes.
- **Actualización de GitHub Actions para Node.js 24** (2026-10-20).
  `actions/checkout` y `conda-incubator/setup-miniconda` pasan a sus versiones
  compatibles con Node.js 24 para evitar la advertencia de deprecación de Node.js 20.
  La advertencia de alias de Conda no proviene de un archivo de configuración
  versionado; no se añadió configuración local para ocultarla. Se conserva
  `ubuntu-latest`: el aviso sobre la migración a Ubuntu 26 es informativo y no
  evidencia una incompatibilidad del flujo.
- **Resumen canónico de reproducibilidad del README** (2026-10-20). Se corrige
  el estado obsoleto del valor puntual del Dominio B: la recalibración
  pre-registrada de `N = 200,000` lo cerró como indecidible; 33/156 queda como
  cota inferior conservadora, no como estimación. También se distingue la
  reproducción de datos de la evidencia inferencial y se aclara el estado de
  E1, del resultado histórico 5.9× y de los datos propietarios.
- **Estado canónico de reproducibilidad y cierre de referencias no reproducibles**
  (2026-10-02). Se unifica el estatus en `README.md`, `reconstruction_real/audits/README.md`
  y `sources.md`: B reproducible desde MPD2020, E3 reproducible desde la serie cruda
  con la cota AR(1) conservadora, E1 y el 5.9× histórico declarados no reproducibles,
  y los datos faltantes marcados como bloqueados. La documentación no vuelve a citar
  esos puntos como evidencia activa del corpus vigente.
- **Cifra corregida de E3 y valor puntual de B** (2026-09-27, revisión posterior a
  2.6.0). El runner de la auditoría (`snt_auditoria_integral_v32.py`) ya no marca como
  BLOQUEADAS dos filas que ahora tienen datos: reconstruye las 446 series de B desde
  Maddison 2020 (446/446 b idénticos) y lee la reconstrucción cruda de E3. Resultado:
  Newey-West con el rezago estándar da 120/156 casos de B significativos, **por encima**
  de la cota superior AR(1) (112): con residuos casi de raíz unitaria (ρ ≈ 0.94) ese
  rezago subcorrige, así que el valor puntual de B sigue abierto (GLS o bootstrap por
  bloques). Por la misma razón, la cifra a citar para E3 no es el 233/234 de
  Newey-West sino la **cota AR(1) conservadora: 176 de 198 estimables**. Corregido en
  README, figura 1 (ahora cotas AR(1) para B y E3), informe del pre-registro, índice
  de auditorías, README del corpus, nota del Axioma 5 del marco v34 y docstring de
  `tests/test_correccion_ar1.py`. El runner pasa a 54 filas (13 INFO, 2 RANGO).

### Documentación
- **Revisión de documentos desactualizados tras 2.6.0** (2026-09-27): el README del
  corpus (`reconstruction_real/README.md`) deja de afirmar que "la fricción predice la
  satelización… gradiente nítido y altamente significativo", corrige el bootstrap
  (−0.434), añade el pre-registro, E3 reproducido, E1 no reproducible y la lista de
  scripts nuevos; `papers/SNT_Colapso_Acoplado.md` incorpora las ampliaciones
  pre-registradas de ortogonalidad (n = 242) y hazard (cripto 663, bancos 27,771);
  `sources.md` actualiza E1/E3; la auditoría v32 lleva un seguimiento con fecha. El
  preprint r31 no se modifica (decisión del autor).
- **Versión 2.6.1** (2026-09-27, a pedido del autor): README (título, nota de
  versiones con lo que agrega 2.6.1, pie, BibTeX, árbol), `CITATION.cff` (versión y
  resumen), `sources.md`, dashboard (`app.py`, `README_DEPLOY.md`), `CONTRIBUTING.md`,
  README del corpus y el preprint r32 con su formulario pasan a v2.6.1; las
  menciones de lo que agregó 2.6.0 (recuadro, figuras) se conservan.
- **README y fuentes tras la r32** (2026-09-27): el pendiente 1 del README ("corregir
  E3 por AR(1)") se marca hecho; la tabla de envíos, el árbol de `papers/` y el índice
  de auditorías apuntan a la r32; `data/FUENTES.md` marca hecha la recuperación de
  las series crudas de E3.
- **Versión 2.5.3 retroactiva** (2026-09-27, a pedido del autor): lo integrado en los
  PR #42 a #45 (auditoría, dominio B, SSRN r31) pasa de la entrada [2.6.0] a una
  entrada [2.5.3] propia, que corresponde a la etiqueta `2.5.3.0` sobre `28eabb1`.
  [2.6.0] queda con lo del PR #46 (pre-registro, nota del Axioma 5, figuras).

## [2.6.0] — 2026-09-27

**Pre-registro con cinco pruebas** de la teoría, nota de auditoría en el Axioma 5 del
marco v34 y figuras del README regeneradas. El corpus de 721 casos no cambia. PR
[#46](https://github.com/Inzainos/The-shadow-Node-Theory/pull/46), sobre 2.5.3.

### Documentación
- **Figuras del README regeneradas para v2.6.0** (2026-09-27). Nuevo
  `reconstruction_real/code/generate_readme_figures.py` (con log), que genera desde
  los CSV del repo cinco figuras en versión clara y oscura
  (`figures/snt_v260_fig*_{light,dark}.png`, servidas con `<picture>`): (1) b por
  dominio y significancia nominal vs corregida (B: cotas AR(1); E3: Newey-West);
  (2) b̄ por dominio y fricción con los dominios nuevos del pre-registro; (3) R² con
  la advertencia de las definiciones mezcladas; (4) disparadores a ciegas;
  (5) hazard por edad en cripto y bancos. Paleta de referencia validada (claro y
  oscuro). Se retiran `figures/snt_fig{1,2,3}_final.png` (rotuladas v2.5.0, sin
  script generador, solo significancia nominal). Las figuras del paquete PLOS
  (`fig*_v29`, `Fig*.tif`) no se tocan.
- **Barrido del README y del dashboard** (2026-09-27): recuadro "NEW in v2.6.0";
  "Central Finding" marcado como afirmación publicada con su estado actual (n = 714
  excluye D; prueba pre-registrada no respaldada); series crudas de E3 ya
  presentes (antes decía "not in the repo"); pendientes y RC3/RC4 actualizados;
  el dashboard deja de llamar a la fricción "predictor dominante" y marca RC3 como
  NOT REFUTED por la prueba pre-registrada.
- **Marco v34, nota de auditoría en el Axioma 5** (2026-09-27, a pedido del
  autor): sin cambiar el texto ni la etiqueta ANCLADO, registra que fricción → b
  no es significativo por dominio (ρ = −0.556, p = 0.25), que el n = 714 excluye
  el Dominio D (con D, sin E3 ni B: ρ = −0.145, p = 0.39) y que la prueba
  pre-registrada con dominios nuevos sin COVID no lo respalda (ρ = −0.131,
  p = 0.39); el polo sin fricción (E3) sí es robusto con series crudas. La fila
  del Axioma 5 en la tabla de estatus remite a la nota. Registrado en
  `papers/CHANGELOG_marco.md`.

### Añadido
- **Pre-registro y cinco pruebas de la SNT** (2026-09-27, seis puntos pedidos por el
  autor). Pre-registro `reconstruction_real/preregistro/PREREGISTRO_2026-09-27.md`
  subido (commit `c319fac`) antes de descargar datos o correr pruebas; informe
  `reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md` con desviaciones.
  - **Punto 1, hub variable en el tiempo** (`prueba_hub_temporal.py`): no
    respaldada (H = 20: d mediana −0.009, p = 0.95); H = 30 contraria (p = 0.0002).
    Funciones COW/Maddison compartidas en `comercio_maddison.py` (la reconstrucción
    estática reproduce salidas y log idénticos).
  - **Punto 2, fricción con dominios nuevos sin COVID**
    (`prueba_friccion_dominios_nuevos.py`; E4 mpox, D2 StatCounter, A2 ciudades
    WUP, B-comercio): no respaldada (ρ = −0.131, permutación exacta p = 0.39).
  - **Punto 3, series crudas de COVID** (`covid_E3_series_crudas.py`): receta de E3
    identificada (233/234); Newey-West p < 0.05 en 233/234; E1 no reproducible.
  - **Punto 4, disparadores a ciegas** (`prueba_disparadores_ciudades.py`):
    respaldada (8/8, Wilcoxon p = 0.0039; capitales 5.1×; salvedad de
    supervivencia de WUP).
  - **Punto 5, cohortes ACO-A** (`descargar_binance_klines.py` con reintentos,
    `aco_cohortes_ampliadas.py`): ortogonalidad respaldada por equivalencia (242
    pares, ρ = −0.119); h > 0 respaldada en cripto (663) y bancos FDIC (27,771);
    hazard creciente solo en cripto (confundido con el calendario), bancos en
    bañera; fricción → Δ no ampliable.
  - Subconjuntos versionados de cada fuente nueva y SHA-256 en `data/FUENTES.md`;
    README (RC3 no refutado por prueba pre-registrada; fila de fricción; RC9; hazard)
    e índice de auditorías actualizados.

## [2.5.3] — 2026-09-26

Auditoría, prueba discriminante y reconstrucción del dominio B y revisión r31 del
preprint de SSRN. El corpus de 721 casos no cambia. PR
[#42](https://github.com/Inzainos/The-shadow-Node-Theory/pull/42) a
[#45](https://github.com/Inzainos/The-shadow-Node-Theory/pull/45). Etiqueta
retroactiva (decidida el 2026-09-27, después de 2.6.0; publicada el 2026-10-02 como
`2.5.3.0`, porque GitHub reserva el nombre `2.5.3` de un release inmutable anterior
que apuntaba al commit equivocado y fue borrado) sobre el commit `28eabb1`
(merge del PR #45, 2026-09-26 23:18 hora de México; algunas entradas llevan la fecha
UTC 2026-09-27): es el estado del repositorio que corresponde al preprint r31.
Hasta entonces estas entradas figuraban dentro de 2.6.0.

> **Nota de trazabilidad.** Las entradas fechadas en julio de 2026 (auditoría
> integral v32 y su runner, prueba discriminante inicial del dominio B y
> `owid-maddison.csv`, parche v31 del marco, validaciones del agente genómico,
> Delta, `.flake8`, `SECURITY.md`, `AGENTS.md`/`CLAUDE.md`) ya estaban en el
> código de la etiqueta 2.5.2, pero su entrada no las listaba; se conservan aquí
> como registro. Lo nuevo de 2.5.3 son las entradas de septiembre de 2026.

### Documentación
- **Preprint SSRN r31 en español y notas del formulario** (2026-09-27): nuevo
  `papers/snt_ssrn_v31.md` (+ `.pdf`, `.docx`), traducción completa de la r31 en
  inglés con la tabla de metadatos en español (JEL, palabras clave, datos,
  conflicto de interés); `snt_ssrn_v30.*` queda intacto. Nuevo
  `papers/SSRN_revision_v31.md` con título, resumen (1,877 caracteres), palabras
  clave, JEL y comentarios de revisión listos para el formulario "Revise my
  Submission"; `SSRN_revision_v30.md` queda como registro de lo enviado. La r31
  en inglés incorpora la reconstrucción del dominio B (resumen, §3.5, §9 (iii),
  Hallazgo 4 (c), §15.2–15.3) y corrige tres detalles de la primera redacción:
  "89% significant" → nominal en §9, la redacción del 77/91 (son 77 de los 91
  países que actúan como hub) y §15.1 ("operates across all domains" / "follows a
  power law" → propuesta con salvedades; rango-tamaño pendiente de lognormal).
  PLOS y la figura del ASI de `generate_figures_v29.py` (paquete PLOS) no se
  tocan, por indicación del autor.
- **Preprint SSRN, revisión r31** (2026-09-27): nuevo
  `papers/snt_ssrn_v31_EN.md` (+ `.pdf` y `.docx`); `snt_ssrn_v30_EN.*` queda
  intacto como registro de lo enviado el 2026-06-28. Nota de revisión al inicio
  y cambios, todos con la cifra verificada contra los archivos del repo:
  - **Retirado** "abrupto 5.9× más rápido que gradual" (resumen, §1.3, §2.1,
    §5.1, Hallazgo 3): proviene de 2 vs 2 casos (5.87×, p = 0.33); n = 486 no
    corresponde a ningún conjunto; el corpus activo no tiene disparador.
  - **§6.3 HackerEarth:** ROC-AUC 0.9994 (fuga de datos) → **0.715 ± 0.019**
    (primera sesión, como documenta `code/hackerearth_validation_final.py`).
  - **ASI "precision = 1.0, cero falsos positivos" retirado** (resumen, §9, §10
    RC7, §15.1; nueva §6.6): la etiqueta `soberania` es ASI > 1, así que la
    clasificación es tautológica (verificado: TP 13, FP 0, FN 0 por
    construcción; 13/4,774 = 0.27 %).
  - **Hallazgo 1 (fricción):** tabla por caso / por cluster (ρ −0.556,
    p = 0.25, n = 6) / bootstrap (−0.434, IC95 [−0.722, −0.006]) / sin E3 /
    sin E3 ni B; se deja de llamar "estadísticamente robusto".
  - **Hallazgo 2:** el polo sin fricción son 238 casos COVID-19 (E1 ya no se
    llama "invasión biológica").
  - **Hallazgo 4 (soberanía como freno):** pasa a hipótesis con los resultados
    de la prueba discriminante (nulo calibrado + comercio bilateral COW). La
    frase "b > 1 sin importar el sustrato" pasa a conjetura: 94 de los 102
    casos con b ≥ 1 son series COVID-19 (E1 + E3).
  - **Hallazgo 5 / §9:** AIC en las 18 series crudas (potencia 13, exponencial
    4 con b̄ +1.54, lineal 1); posible mala especificación en b ≥ 1.
  - **§3.3 / §9:** 89 % de significancia marcado como nominal (B: 156/446
    estimables, 33–112 significativos tras AR(1)); reproducibilidad parcial
    (B exacto con MPD2020; E1/E3 crudos ausentes; HackerEarth propietario);
    p truncados (557/721) y dos definiciones de R².
  - **§8 / §14 N-cuerpos:** "confirma el apego preferencial" → consistente con,
    pendiente de comparar contra lognormal (Clauset et al. 2009).
  - **Referencias:** Maddison 2023/2024 → Bolt & van Zanden (2020), MPD2020;
    añadidos Barbieri & Keshk (2016), Barbieri, Keshk & Pollins (2009) y
    Clauset, Shalizi & Newman (2009).
- **`md_to_pdf.py` / `md_to_docx.py`** (2026-09-27): las líneas consecutivas
  forman un solo párrafo (antes cada línea del Markdown era un párrafo, lo que
  dejaba `**` literales en negritas partidas entre líneas), soporte de salto
  duro (dos espacios finales), citas `>` de varias líneas como un párrafo, y
  log en `reconstruction_real/logs/`. El PDF usa DejaVu Sans (sistema o la que
  trae matplotlib): con la Helvetica base-14 el PDF v30 mostraba ρ como "r",
  b̄ como "bn", ≈ como "»" y 10⁻⁹⁷ como "10nnn". El encabezado de las tablas del
  PDF ahora es blanco (antes gris sobre fondo negro, ilegible).
- **Actualización integral de la documentación a la versión actual (release
  2.5.2, marco teórico v34) e integración de los hallazgos de la auditoría v32**
  (2026-09-26). Toda cifra nueva se recalculó desde los datos versionados.
  - `README.md`: marco activo v34 y numeraciones independientes; aviso de estado
    de la inferencia; tabla del corpus con fuentes reales por dominio (E1 =
    OWID COVID-19 *spatial spread*, no invasiones biológicas; C = US Census 23 +
    INEGI 1; F1 = Open Exoplanet + NASA) y significancia marcada como nominal;
    hallazgo central con variantes por cluster/bootstrap/sin E3 (ρ por cluster
    −0.556, p = 0.25, n = 6); columna de estado en los tres hallazgos (5.9× **no
    reproducible**; hallazgo 3 apoyado en el dominio B, **inconcluso**); nueva
    sección *Audit v32 — inference status*; advertencias en N-cuerpos y ASI;
    notas de auditoría en RC1–RC11; árbol del repositorio completo (`audits/`,
    `tests/`, `dashboard/`, todos los scripts); sección de reproducción con
    fuentes por dominio.
  - `AGENTS.md`, `CONTRIBUTING.md`, `dev-guide.md`: marco v34, mapa completo,
    comandos de prueba de regresión y de la auditoría, regla de inferencia
    honesta; `dev-guide.md` alinea `compileall` con el CI (incluye `delta`).
  - `CITATION.cff`: marco v34 y salvedad de inferencia en el resumen (versión
    y fecha de release sin cambio).
  - `reconstruction_real/README.md`: **E2 corregido de 4 a 2 casos** (el corpus
    tiene 2; con 4 el total sumaría 723), fuentes reales por dominio, salvedades
    de integridad (557/721 p truncados, dos R², `trigger` fijo), estado de
    reproducibilidad y lista de archivos.
  - `reconstruction_real/audits/`: sección de seguimiento con la re-verificación
    del 2026-09-26 y aviso fechado en `AUDITORIA_INTEGRAL_v32.md`. **Corrige el
    §5 de la auditoría:** RC9 sí es verificable desde
    `data/orthogonality_crypto_v25.csv` (ρ = +0.009, p = 0.98, n = 11). **Localiza
    el origen del 5.9×:** texto fijo en `Legacy/code/generate_publication_figures.py` (v28).
  - `sources.md`: encabezados con el conteo activo real y la fuente que usan los
    casos activos (C 24, D 3, E1 4, E2 2, F1 2, F2 1, F3 = Multiplanet; F4 y
    agujeros negros no están en el corpus activo); la bibliografía previa se
    conserva como corpus histórico.
  - `data/FUENTES.md`: estado real por fuente, checksums re-verificados (6/6
    coinciden), bloque del Dominio G actualizado (G03 ajustado).
  - `genomic_agent/README.md` + `SCALING.md`: oráculo de 44 filas / 17
    enfermedades (no 9), baseline empírico de 51 pares / 14 hubs / 11
    cromosomas, árbol con `analysis/` y `hpa_db_builder.py`.
  - **Release de origen del corpus corregida:** el corpus de 721 casos entró en
    **2.4.0** (según la entrada `[2.4.0]` de este CHANGELOG), no en 2.5.0 como
    decían `README.md`, `sources.md` y `CONTRIBUTING.md`; 2.5.0 introdujo la
    capa acoplada ACO-A.
  - `delta/README.md`: tabla de módulos con adaptadores reales y nota sobre el
    prior de fricción. `dashboard/`: versión 2.5.2 (antes 2.4.0/2.5.0) y
    salvedad de la auditoría junto al hallazgo central.
- **Datos:** `reconstruction_real/data/auditoria_integral_v32_resultados.csv`
  regenerado; única diferencia: `data/owid-maddison.csv` pasa de
  `AUSENTE/NO_REPRODUCIBLE` a `PRESENTE/OK`.
- **Estructura de esta entrada:** los ítems de adición que estaban bajo
  *Corregido* (patch v31, validaciones del agente genómico, Delta, `.flake8`,
  `SECURITY.md`, `AGENTS.md`/`CLAUDE.md`) se movieron a *Añadido*.
- Alineación de metadatos y documentación principal con la versión activa
  **2.5.2**: `CITATION.cff`, `README.md`, `reconstruction_real/README.md` y
  `sources.md` distinguen ahora entre el release activo del repositorio, el
  corpus real de 721 casos introducido en `2.5.0` y el marco teórico activo
  **v33**.
- `genomic_agent/README.md`: documenta el baseline empírico (n=40 tejido sano
  TCGA) y las validaciones con pacientes reales (rondas 1/2 + escala 976).
- `README.md`: árbol de archivos de `delta/` actualizado con los adaptadores de
  datos reales (`data_adapters.py`, `run_real_delta.py`).

### Añadido
- **Reconstrucción del dominio B con hub emergente del comercio** (2026-09-27;
  pendiente 9 de la auditoría). Nuevo
  `reconstruction_real/code/reconstruccion_B_hub_comercio.py` (con log) →
  `reconstruction_real/data/dominio_B_hub_comercio.csv` y
  `dominio_B_hub_comercio_intra_nodo.csv`; informe
  `reconstruction_real/audits/RECONSTRUCCION_DOMINIO_B_HUB_COMERCIO.md`. Hub =
  mayor destino de exportación de cada país (COW v4.0, entidades del mismo
  territorio en Maddison 2020) en su primera década de datos; mismo ajuste que
  `expand_B_massive.py`. 102/103 países, 19 hubs; solo 9/102 pares existen en el
  dominio B; 62/95 nodos convergen hacia su hub; hub vs controles con la misma
  brecha: d mediana −0.014, Wilcoxon p = 0.78 (cluster por hub p = 0.62) — **sin
  acoplamiento**; la prueba dentro de cada nodo (ρ parcial mediana +0.115,
  permutación p = 0.15) no es concluyente. Marca de cobertura CMEA dudosa
  (Mongolia, Vietnam: comercio con la URSS faltante en COW; verificado). El
  dominio B del corpus no cambia.
- **Bloques 2–3 de la prueba discriminante del dominio B (comercio bilateral)**
  (2026-09-27). Fuente: Correlates of War Trade v4.0 (`data/COW_Trade_4.0.zip`,
  SHA-256 `c44c4b5c…`). Nuevo `reconstruction_real/code/build_comercio_bilateral_cow.py`
  → `data/comercio_bilateral.csv` (exportaciones direccionales por espejo,
  ventana de cada par, reglas de entidad para URSS / Yugoslavia / Vietnam del
  Norte / Pakistán unificado, fila RESTO_DEL_MUNDO con control exacto de
  totales; log). 432/446 pares. **Acoplamiento SNT no respaldado:** participación
  media nodo→hub ρ = −0.043 (permutación intra-región p = 0.72), R² parcial
  0.0001; participación inicial ρ = −0.185 (cluster por nodo p = 0.022,
  permutación p = 0.026), **signo opuesto** al predicho. Modelo conjunto R²
  0.290 (solo brecha 0.286). El Bloque 2 del script ahora descarta los años con
  exportaciones totales = 0 (share 0/0 indefinido; antes daba `nan`) e informa
  cluster por nodo y región, permutación intra-región y ρ por región. Salida
  `discrim_bloque2_acoplamiento.csv`.
- **Recálculo de "abrupto vs gradual" (cifra 5.9×)** (2026-09-27):
  `reconstruction_real/code/recalculo_trigger_abrupto_gradual.py` →
  `reconstruction_real/data/trigger_abrupto_gradual_recalculo.csv` (con log).
  Recalcula la comparación sobre todos los conjuntos del repo con etiqueta de
  disparador. **Origen del 5.9×:** tabla v1.0 de 2 abruptos vs 2 graduales
  (5.87×, Mann-Whitney p = 0.33). Histórico v2.0 (57 casos): razón 6.3,
  p = 0.053, no citable (7 casos con R² < 0). n = 486 no corresponde a ningún
  conjunto. El corpus de satelización activo (721) no tiene variable de
  disparador. Los 18 casos ACO sí la tienen, pero su b es un **exponente de
  absorción** (R = masa absorbente / masa pico del hub), así que prueban
  RC-ACO-2, no esta afirmación: ahí gradual ≥ abrupto (0.47×, p = 0.10, n.s.;
  permutación intra-dominio p = 0.94; disparador confundido con dominio).
- **RC3 del README pasa de NOT REFUTED a UNTESTABLE** (2026-09-27, decisión del
  autor tras la revisión): la prueba publicada no es reproducible y el corpus
  activo no puede evaluarla. Se agrega una nota de numeración: el RC3 del
  README (abrupto vs gradual) no es el RC3 del marco v30 / SSRN v30 EN
  (inextractabilidad cualitativa) ni el del SSRN v30 ES §2.3 (convergencia
  espontánea). **Pendiente del autor:** el resumen del preprint SSRN v30 EN
  (en revisión) afirma la cifra 5.9× y su estabilidad "57 → 114 → 721".
- **Prueba discriminante del dominio B — acoplamiento vs convergencia**
  (`reconstruction_real/code/prueba_discriminante_dominio_B.py`,
  `audits/DISCRIMINANTE_DOMINIO_B.md`). Separa dos hipótesis sobre qué mide el
  exponente `b` del dominio B (62% del corpus): acoplamiento hub-satélite (SNT)
  vs β-convergencia de PIB per cápita. **Bloque 0** (diagnóstico estructural, sin
  datos externos) muestra que el rol de "hub" es una propiedad del par, no del
  país — **85% de los hubs también aparecen como satélites** (Italia: hub en 3
  pares, satélite en 12; México 1/9) — y que `b` depende fuertemente de la región
  (Kruskal-Wallis H=63.5, p=1.2e-8) con un gradiente coherente con convergencia
  (negativo en regiones ya convergidas, positivo en rezagadas). Mueve el *prior*
  hacia H-CONVERGENCIA sin cerrarla. **Bloque 1 corrido (2026-07-25) con
  `data/owid-maddison.csv` real, contra su nulo correcto: INCONCLUSO
  (confundido).** El Spearman `b` vs brecha inicial `log(PIB_hub/PIB_nodo)` =
  −0.4725 (n=441) *parecía* respaldar convergencia contra cero, pero brecha y `b`
  salen del mismo ajuste y el hub se asigna por PIB promedio → anticorrelación por
  construcción. El **nulo que corresponde es sintético calibrado al Maddison real
  (Bloque 1d):** deriva +0.0215, volatilidad 0.0647, nivel inicial log media 7.804
  sd 0.670, n=446, semilla 20260725. Da media −0.4244, IC95 [−0.5796, −0.2608]
  para el test completo y −0.2465, [−0.4132, −0.0902] para el partido. **Los dos
  observados (−0.4725 y −0.3676) caen DENTRO del nulo → no hay señal por encima
  del artefacto de asignación de hub**, ni en el test completo ni en el de datos
  disjuntos (1c). El Bloque 1b (re-emparejamiento, media −0.57) NO es un nulo
  válido —conserva el mecanismo que se quiere aislar— y se conserva sólo como
  observación aparte. **Conclusión:** el dominio B no queda respaldado ni como
  β-convergencia ni como acoplamiento SNT; lo único firme (sin supuestos ni
  nulos) es el Bloque 0 (85% de dualidad de rol hub/satélite). Se añaden Bloques
  1b/1c/1d al script (`--n-placebo`) y las salidas
  `discrim_bloque1_convergencia.csv` / `discrim_bloque1c_split.csv`. **Corrige la
  redacción de dos commits previos de esta rama** ("RESPALDADA" primero, y luego
  la justificación vía el nulo 1b inválido). Bloque 2 (comercio bilateral) sigue
  sin correrse: reconstruir el dominio con un hub emergente, no rescatarlo.
- **`data/owid-maddison.csv`** — descargado del grapher OWID
  `gdp-per-capita-maddison` (Maddison Project Database, cobertura 1–2022, 178
  entidades; CC BY 4.0). Cierra el hallazgo de reproducibilidad #7 de la
  auditoría v32 para el dominio B. Provenance (URL, fecha, SHA-256) en
  `data/FUENTES.md`.
- **Auditoría integral v32 (`reconstruction_real/audits/`).** Recorrido completo
  de las cifras publicadas: 14/33 replican exacto; la aritmética del corpus está
  limpia (`MASTER_cifras_v5.json` 8/8, `MASTER_resumen_v5.csv` 40/40). Lo que
  falla es la capa de inferencia, en cuatro puntos independientes:
  (1) **autocorrelación serial** del dominio B —62% del corpus— con DW mediana
  0.112, 99.8% de casos con DW<1, ρ AR(1)≈0.944 y **n efectivo mediano ≈2.2**
  (no 69), que infla la significancia por caso; (2) el **régimen superlineal
  b≥1 puede ser artefacto de modelo** (por AIC sobre las 18 series ACO la
  potencia gana 13/18, pero los 4 casos exponenciales tienen b̄ +1.54:
  a mayor b, peor ajusta la ley de potencia); (3) **la dirección aguanta pero el
  p no** (doble inflación: autocorrelación + 714 casos no independientes);
  (4) **defectos de reporte** (557/721 p-values truncados a `0.0` por
  `round(p,6)`, dos definiciones de R² promediadas juntas, `trigger`
  hardcodeado a `'gradual'`). Nuevos scripts, retrocompatibles:
  `code/snt_utils_v32.py` (extiende `snt_utils.py`: DW para todos los ajustes,
  `rho_ar1`/`n_eff`/`p_ar1` Newey-West, `r2_log`+`r2_raw`, `p_exacto`,
  `comparar_modelos` por AIC —la prueba RC1 que el README afirmaba sin
  implementar—, `ajustar_mle_clauset`, `spearman_cluster`, `corregir_corpus`,
  `fdr_bh`, `plegado_trigger`) y
  `reconstruction_real/code/snt_auditoria_integral_v32.py` (runner único, 43
  cifras, salida a CSV; absorbe rc12/rc13) y una prueba de regresión
  `reconstruction_real/tests/test_correccion_ar1.py`. Salidas:
  `dominio_B_corregido_ar1_v32.csv` y `auditoria_integral_v32_resultados.csv`.
  **Corrección AR(1): estimabilidad primero (dos rondas de revisión cruzada
  2026-07-25).** El conteo original de 145/446 significativos del dominio B
  estaba mal por dos razones independientes: (1) media corrección incoherente
  (recortaba gl pero no inflaba el error estándar `√((1+ρ)/(1−ρ))`, mediana
  5.9×); (2) contaba como significativos casos con `n_eff < 3`, que no admiten
  un ajuste de dos parámetros. Marco correcto, tres cifras: **156/446 estimables
  (n_eff≥3), 290/446 NO estimables (n_eff<3)** —reportados como no estimables,
  no como no significativos: el hallazgo más limpio, sale directo de n_eff sin
  convenciones—; entre los 156 estimables, los significativos caen a un rango
  **[33 (21.2%), 112 (71.8%)]** según la variante analítica; el valor puntual
  requiere Newey-West/GLS sobre residuos crudos (ausentes del repo).
  `corregir_corpus()` expone `estimable`/`se_infl` por caso y emite un
  `UserWarning`; `reconstruction_real/tests/test_correccion_ar1.py` fija
  156/290/33/112 (cifras invariantes a la convención de gl — no 145).

- **v31 — Patch Módulo Micro + Macro (2026-07-06):** integración de Principio
  del Paisaje Vivo, axiomas Ax-M1 a Ax-M4, dinámica del 5-Event Wall (cuatro
  trayectorias tipo), Análisis de Divergencia Retrospectiva, extensión de
  Filogenia Predictiva a clados biológicos, y Recurrencia de Poincaré
  operacionalizada. Operador universal (b, F, E_res, C_k) demostrado invariante
  a cualquier escala (individuo, linaje, civilización, planeta). Roadmap Item 5
  abierto: corpus multi-escala con trayectorias completas etiquetadas.
  Archivo: `papers/marco_teorico_v31_patch.md`.
- **Validación del agente genómico con datos reales de paciente**: el pipeline
  completo (Triage Nivel 1 → Escáner de bloques Nivel 2 → análisis ACO-A) se
  ejecutó de extremo a extremo contra un caso TCGA-BRCA genuino y de acceso
  abierto (`TCGA-BH-A18H`, vía la API pública NIH GDC), confirmando que corre
  sin errores sobre RNA-seq real (59/60 genes del panel SNT, 23 coincidencias
  confirmadas, 23 anomalías huérfanas). Script reproducible, datos y reporte en
  `genomic_agent/analysis/real_patient_validation/`.
- **Validación a escala (976 pacientes reales)**: el pipeline se ejecutó contra
  la cohorte completa de tumor primario TCGA-BRCA (976 casos únicos, descarga en
  10 lotes de ~100 vía GDC POST /data), contra el baseline empírico. 976/976 sin
  excepciones; distribuciones estables y discriminantes (confirmadas media 7.49,
  huérfanas 14.79, hubs ACO-A 3.86). Reporte, agregado y runner en
  `genomic_agent/analysis/real_patient_validation/scale_976/`.
- **Ronda 2 de validación (lote de 8 pacientes reales)**: el pipeline se ejecutó
  en batch contra 8 casos TCGA-BRCA de tumor primario (vía API NIH GDC), esta vez
  contra el baseline empírico. 0 excepciones; resultados heterogéneos y
  biológicamente plausibles por paciente (confirmadas media 5.5, huérfanas media
  13.75, hubs ACO-A media 2.5). Runner, datos y reporte en
  `genomic_agent/analysis/real_patient_validation/round2/`.
- **Baseline genómico derivado de tejido sano real**: `BASELINE_NETWORK` (el
  denominador del Z-score en los escáneres Nivel 1/2) pasó de valores sintéticos
  calibrados a mano a valores derivados de n=40 muestras TCGA-BRCA de tejido
  normal-adyacente (vía API NIH GDC). 50/51 pares empíricos; solo `NRAS→PI3K`
  permanece sintético. Con el nuevo baseline el escáner es más selectivo en el
  paciente real (confirmadas 23→10, huérfanas 23→14) y los Z-scores caen a un
  rango biológicamente plausible. Script y procedencia en
  `genomic_agent/analysis/baseline_derivation/`.
- **Carpeta del proyecto Delta** (`delta/`): scaffold del modelo independiente
  de predicción cripto & bolsa sobre el exponente de colapso Δ (ACO-A), con la
  línea Omega (Ω(t)) como precursor.
- **Delta — motor SNT + datos reales**: núcleo de satelización portado
  self-contained (R(t)=a·t^b + régimen), motor de señal (b vs fricción →
  DeltaSignal), y adaptadores de datos reales sin API key (CoinGecko para
  cripto BTC vs top-10 alts; Yahoo Finance para bolsa S&P 500 + IPC/BMV).
  Corrida real: 23 señales (`delta/real_delta_signals.json`). Señal descriptiva,
  no consejo financiero.
- **`.flake8`**: configuración de linting como fuente única (antes vivía solo
  inline en el flujo de CI).
- **`SECURITY.md`**: política de seguridad y manejo de datos sensibles (PHI,
  secretos, datos propietarios).
- **`AGENTS.md` + `CLAUDE.md`**: guía operativa para agentes de IA en la raíz,
  espejo del estándar del repo `workspaces` (rama→PR→merge, datos reales,
  Conventional Commits, no PHI/secretos, CI verde antes de merge).

### Corregido
- **Prueba discriminante del dominio B re-corrida con la edición del corpus**
  (2026-09-27). La corrida original usó la edición OWID posterior (441 pares).
  Con MPD2020 (446 pares) y 5000 iteraciones de los nulos: Bloque 1 ρ = −0.4893
  vs nulo calibrado −0.4226 [−0.5765, −0.2418] → DENTRO (p empírico 0.213);
  Bloque 1c ρ = −0.3846 vs −0.2508 [−0.4050, −0.0788] → DENTRO **en el límite**
  (p empírico 0.050, margen 0.020). **Veredicto con el criterio IC95: sigue
  INCONCLUSO**; el test limpio se acerca a β-convergencia (p 0.080 → 0.050).
  El script ya no imprime "VEREDICTO H-CONVERGENCIA: RESPALDADA" por la
  comparación contra cero (declarada inválida): calcula el veredicto contra el
  nulo calibrado (`veredicto_nulo_calibrado`), usa MPD2020 por defecto y acepta
  `--omitir-1b`. Salidas `discrim_bloque1_convergencia.csv` y
  `discrim_bloque1c_split.csv` regeneradas con MPD2020.
- **Filas fijas del runner de la auditoría v32** (2026-09-27).
  `dominio_B_regenerable` era un literal (`NO`) escrito cuando faltaba
  `owid-maddison.csv` y nunca comprobaba nada; ahora el runner regenera el
  dominio B en un directorio temporal con cada script constructor y lo compara
  caso a caso: `expand_B_massive.py` → 441 vs 446 casos, corr(b) = 0.979,
  12/408 b idénticos (`PARCIAL`); `expand_dominio_B.py` → 254 casos
  (`PARCIAL`). La fila de RC9 (fija en `NO_REPRODUCIBLE`) ahora se calcula desde
  `orthogonality_crypto_v25.csv` (ρ = +0.009 → `REPLICA`). *(Esa medición usó la
  edición OWID posterior; con la edición del corpus, MPD2020, la reproducción
  es exacta — ver "Dominio B: edición de Maddison identificada" abajo.)*
- **Script regenerador del dominio B mal atribuido.** README,
  `reconstruction_real/README.md`, `DOMINIO_B_METODOLOGIA.md` y
  `data/FUENTES.md` decían que `expand_dominio_B.py` reproduce los 446 casos;
  produce 254. El que genera el dominio es `expand_B_massive.py`. El `trigger`
  fijo en `'gradual'` está en ambos scripts.
- **Dominio B: edición de Maddison identificada y fijada; reproducción exacta**
  (2026-09-27). La edición del corpus nunca se había fijado: era el **Maddison
  Project Database 2020** (cobertura 1–2018), no la 2023 que citaban README,
  `sources.md` y `CITATION.cff`. Se buscó en Google Drive del autor (solo estaba
  `mpd2023_web.xlsx`) y se descargó la 2020 de la GGDC. Nuevo
  `data/mpd2020.xlsx` (SHA-256 `d20853c2…`) y
  `reconstruction_real/code/build_maddison_mpd2020_csv.py` →
  `data/maddison_mpd2020.csv` (nombres OWID por ISO3; "Sudan (Former)" →
  "Sudan"). Con ella `expand_B_massive.py` reproduce los 446 casos **byte a
  byte** (SHA-256 idéntico, 19 columnas iguales). `expand_B_massive.py` acepta
  `--maddison`/`--salida` y por defecto lee la edición fijada; el runner de la
  auditoría verifica la reproducción exacta (`REPLICA`) y mide la sensibilidad
  a la edición OWID posterior (`PARCIAL`, 441 vs 446). Citas corregidas de 2023
  a 2020 en README, `reconstruction_real/README.md`, `sources.md`,
  `DOMINIO_B_METODOLOGIA.md`, `data/FUENTES.md` y `CITATION.cff`. No fue
  necesario re-publicar B.
- **Dashboard:** las 16 llamadas con `use_container_width=True` (deprecado)
  pasan a `width="stretch"`; verificado con Streamlit 1.58.0 (versión del
  despliegue en Hugging Face) y 1.64.0: 6/6 páginas, 0 excepciones, 0 avisos.
- **Provenance y circularidad (higiene de la auditoría v32).** `data/FUENTES.md`
  ancla las fuentes externas (Maddison Project y OWID COVID) con URL, edición,
  fecha y SHA-256, y documenta que `data/owid-maddison.csv` está **ausente** en
  el repo (por eso el dominio B, 62% del corpus, no se regenera clonando).
  `data/snt_asi_scores_README.md` marca la columna `soberania` como **umbral de
  ASI** (separación perfecta ASI>~1), advirtiendo que usarla como target sería
  circular por construcción (solo 13/4,774 = 0.27% positivos).

### Cambiado
- `dashboard/requirements.txt`: `streamlit>=1.58.0` (antes `>=1.30.0`, que no
  garantiza el parámetro `width`); `.gitignore`: ignora `reconstruction_real/logs/`.
- Estado de publicaciones: revisión v30 de **PLOS Complex Systems** (PCSY-D-26-00059)
  enviada; ponencia **MIT GCFP** (13ª conferencia anual) enviada.
- CI: el paso de `flake8` ahora lee su configuración desde `.flake8` en vez de
  pasar las banderas `--select`/`--exclude` inline.

## [2.5.2] — 2026-09-10

[Release en GitHub](https://github.com/Inzainos/The-shadow-Node-Theory/releases/tag/2.5.2) ·
PR [#37](https://github.com/Inzainos/The-shadow-Node-Theory/pull/37) +
[#38](https://github.com/Inzainos/The-shadow-Node-Theory/pull/38)

### Añadido
- **Dominio G — Paquetes cósmicos / desempaquetado de vida** (`reconstruction_real/code/build_dominio_G.py`,
  `data/snt_corpus_dominio_G.csv`, `data/snt_corpus_dominio_G_fuentes.md`,
  `data/snt_corpus_dominio_G_ajustes_complementarios.csv`). Primer puente entre
  el marco teórico v33 (Axiomas 1 y 8) y el aparato ACO-A. 5 casos con
  metadatos y citas primarias (4 verificadas en sesión). Registra una relación
  transversal candidata (ratio purina/pirimidina vs amoníaco entre Ryugu,
  Bennu y Orgueil) sobre el eje del receptor (Axioma 2), no ajustada — n limpio
  con ambas variables = 2, sigue sin ajustar.
- **G03 Bennu — primera serie real poblada (n = 3).** Fuente: Mojarro A. et al.
  (2025), PNAS 122(49) e2512461122, Table 2 (datos crudos en Astromat). Tres
  piedras de Bennu, mismo protocolo, medición única por piedra:
  t = ΣC1-alquilnaftalenos/fenantreno (proxy de alteración acuosa),
  R = fracción de los 20 α-aminoácidos proteicos detectados.
  Puntos: angular (8.6, 11/20), hummocky (9.4, 8/20), mottled (17, 4/20).
  Ajuste principal: **b = -1.371, R² = 0.931, p = 0.123, n = 3**
  (no significativo al 5 %; 1 grado de libertad). Complementarios:
  sensibilidad con el agregado (excluido por los autores por sesgo de masa,
  punto medio 8.1, 15/20): b = -1.587, R² = 0.846, p = 0.042, n = 4;
  forma ACO-A A = 1 − div/15: Δ = +1.223, R² = 0.869, p = 0.296, n = 3.
  Signo del exponente coherente con la lectura de los autores ("α-amino acid
  diversity decreased with increasing ΣC1-Np/Ph") y con el modo "regulado"
  de ACO-A (ley de potencia suave, exponente negativo, como en astro).
- Cifras de Glavin et al. (2025, Nat. Astron.) agregadas a G01/G02/G03/G04
  (mismo protocolo hot-water): aminoácidos C2–C6 Murchison 250, Bennu ~70,
  Ryugu 15 nmol/g; purina/pirimidina Bennu 0.55, Orgueil ~1.1, Murchison
  ~2.8; amoníaco Bennu 13.6 µmol/g (12× Murchison, 75× Ryugu). GX01 sigue
  sin ajustar: n limpio con ambas variables = 2.
- **Marco teórico v33 — marco conceptual con base** (`papers/marco_teorico_v33.md`,
  `papers/CHANGELOG_marco.md`). v32 íntegra + **Axioma 0: tela de incertidumbre**
  (capa FUNDAMENTAL: vacío cuántico + fondo estocástico de ondas
  gravitacionales; no medible por SNT ni pretende serlo; relación con
  `h(τ) > 0` escrita como lectura de compatibilidad, no derivación) + etiqueta
  de estatus en cada axioma (FUNDAMENTAL 0; ANCLADO 4, 5, 10; INFRAESTRUCTURA
  1, 8; CONCEPTUAL 2, 3, 6, 7, 9, 11, 12) + cavidad/modos propios como
  vocabulario del Axioma 2 (Schumann como caso medido) + cimática como
  evidencia del Axioma 12 + cadena operativa renumerada 0–8 + cinco cláusulas
  metodológicas (metáfora vs validación; etiquetas visibles; Dominio G no es
  evidencia hasta n≥3; marco y paper empírico separados; capa humana fuera del
  cuerpo axiomático) + nota fechada bajo Axioma 8 con el resultado de G03.

### Cambiado
- Versión activa: **2.5.2**. `README.md`, `AGENTS.md` (marco teórico v33
  activo) y `data/FUENTES.md` (bloque Dominio G regenerado) actualizados.
  El corpus de 721 casos y los 18 casos ACO no cambian. Etiqueta de estatus
  del Axioma 8 **sin cambio** (INFRAESTRUCTURA) hasta decisión del autor.

### Nota metodológica
- n = 3 es el mínimo que `fit_power_law` acepta. R es un conteo de diversidad
  (entero de 0 a 20), no una concentración; una sola medición por piedra; los
  autores advierten heterogeneidad a masas < 1 mg. El ajuste existe y es
  real; su peso inferencial es bajo. La regla 3 de v33 ("G no es evidencia
  hasta n ≥ 3") se cumple en su umbral literal, no en su espíritu.

### Nota de nomenclatura
- Existen dos "v32" no relacionadas: el marco teórico v32 (fusión v31 + marco
  conceptual, 2026-07-24, no versionada en el repo) y `AUDITORIA_INTEGRAL_v32.md`
  / `snt_utils_v32.py` (auditoría estadística del corpus). Los items de
  `[No publicado] — 2026-07` no se incluyen en 2.5.2 hasta decisión del autor.
  Nota histórica: este trabajo se integró a `main` en dos PRs consecutivos
  (esqueleto del Dominio G + marco v33, y luego el ajuste de G03); ambos
  quedan bajo esta única entrada y etiqueta `2.5.2`, sin release `2.5.1`
  separado en GitHub.

## [2.5.0] — 2026-06-28

### Añadido
- **Capa de Colapso Orbital Acoplado (ACO-A)**: el colapso se reformula como un
  eje universal y transversal de SNT, con un segundo exponente ortogonal (Δ)
  ajustado sobre el reloj propio τ desde la extinción funcional.
- **Capa de hazard `h(τ) > 0`**: enunciado falsable de que "ningún sistema es eterno".
- **Taxonomía de modos de colapso** en tres factores (fricción × disparador ×
  piso/techo): Decaimiento Orbital Regulado, Cracquelure, Floor-Arrested,
  Catastrophic Cliff y Logistic Sweep.
- **Principio de Mínima Fricción** como criterio unificador (flujo de gradiente
  sobre un paisaje de estabilidad).
- Evidencia de colapso en **5 dominios** con datos reales (finanzas, historia,
  cripto, biología y astronomía): `reconstruction_real/data/collapse_multidomain_v29.csv`.
- Teoría completa en `papers/SNT_Colapso_Acoplado.md`; figuras de paisajes de
  estabilidad y catástrofe de cúspide (`figures/fig_paisajes_colapso.*`,
  `figures/fig_catastrofe_cuspide.*`).
- Marco teórico v30 (ES + EN, MD/PDF/DOCX) y preprint SSRN v30 (ES + EN).
- Criterios de refutación ampliados a RC9–RC11.

### Cambiado
- Revisión SSRN v30 enviada el 2026-06-28; estado del registro Zenodo
  actualizado al corpus de 721 casos.

## [2.4.0] — 2026-06-26

### Añadido
- **Corpus REAL de 721 casos** reconstruido íntegramente desde fuentes primarias
  públicas (`reconstruction_real/`), reemplazando el corpus sintético previo.
- **Módulo XVI — Arquitectura de Colapso Orbital (ACO)**: 18 casos verificados
  en 4 dominios (financiero, tecnológico, histórico, industrial).
- **SNT Genomic Topologic Analyzer** (`genomic_agent/`): agente de análisis de
  topología regulatoria con arquitectura de dos niveles.
- Dashboard interactivo en Streamlit (`dashboard/`).
- Figuras de publicación v29 generadas desde el corpus real (SVG + PNG).
- Reporte de proyecto `SNT_Project_Report_v29.pdf`.

### Cambiado
- Auditoría v2.4.0: scripts v28 marcados como obsoletos/deprecados.
- Verificación de integridad: R² ∈ [0,1] en todos los casos.

### Obsoleto
- Datos y papers de la era de 502 casos movidos a `archive/` (no citables).

## [2.3.1] — 2026 (preprint y validación)

### Añadido
- Paquete de replicación completo y envío a J. Complex Networks (rechazado).
- Validación de la hipótesis H-φ: resultado negativo en rondas independientes
  (H-φ refutada; no afecta el hallazgo central fricción–satelización).
- Corrección de fuga de datos en validación HackerEarth (ROC-AUC corregido).
- ORCID del autor y DOI de Zenodo v2.3.1.

## [2.2.0] — 2026 (paquete de replicación)

### Añadido
- Paquete de replicación v2.2 y figuras de publicación (Fig1–4, 300 dpi).
- Envío a PLOS Complex Systems.

## [2.0.0] — Inicial

### Añadido
- Publicación inicial del marco SNT, preprint SSRN y primeras versiones del
  corpus y del marco teórico.

---

> **Nota histórica.** El corpus de 502 casos (v2.3.1 y anteriores) contenía
> valores generados sintéticamente y una columna r² con valores imposibles.
> Esos archivos se conservan en `archive/` como registro histórico, pero
> **no deben citarse en publicaciones académicas**. La versión activa es la v2.5.2.
