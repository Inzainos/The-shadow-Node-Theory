# Preregistro — b(t): «b como variable de estado»

**Fecha de sellado:** 2026-12-14. **Estado: SELLADO.** El sello es el commit git que agrega este archivo. Desde ese commit, solo adendas (append-only), con fecha y motivo, sin tocar este texto. El sellado externo es el release v2.9.0 de Zenodo, que debe contener este commit y la adenda 1 **antes** de calcular nada en los dominios de prueba (§7).

**Decisiones del Capitán que rigen este texto (2026-12-14):**
- `t` **absoluto** desde el nacimiento del nodo, sin reiniciar por ventana.
- H-bt1 y **H-bt2 confirmatorias**.
- Dominios de prueba aprobados (§3). Son **7**, no 6: la regla de H-bt1 pasa a «≥ 5 de 7» y el azar de H-bt2 a 1/7 (respuesta del Capitán: «Son 7»).
- Release **v2.9.0 antes de calcular** cualquier cosa en los dominios de prueba.

## 0. Motivación (de datos ya vistos)

La prueba exploratoria de conmensurabilidad del polo (`reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md`, veredicto «mixto») mostró:
- El `b` alto del polo epidémico aparece solo con casos **acumulados** en la ventana de arranque (E3 +0.820 → +0.006 después; E4 +0.292 → +0.003).
- Con la incidencia en ventanas sobre toda la serie, las epidemias no tienen la firma (E3 mediana −0.037; E4 −0.087).
- Los niveles institucionales en ventanas maduras tampoco la tienen (el más cercano, A2, mediana 0.240).

De ahí sale la pregunta: **¿`b` no es una constante del nodo, sino una variable de estado que decae con la madurez?** El motivo de H-bt1 salió de datos ya vistos (§2). Por eso H-bt1 y H-bt2 se prueban solo en dominios no vistos (§3).

## 1. Medición

### 1.1 Variable

- La variable es el **NIVEL** del nodo.
  - **Epidemias:** incidencia, es decir, casos nuevos por semana epidemiológica. Es la media de 7 días a resolución semanal; un factor de escala no cambia `b`.
  - **Resto:** el nivel anual de la serie (§3).
- **Sin acumulados ni cocientes.**
  - Si la fuente publica acumulados, la incidencia es la diferencia entre semanas consecutivas. Una diferencia negativa (revisión de la fuente) cuenta como dato faltante.
  - El cociente hub/nodo solo se reporta como descriptivo (§5.2).
- Un dato con valor ≤ 0 cuenta como faltante en los ajustes log-log. Se reporta cuántos hay por dominio.

### 1.2 Tiempo y nacimiento

- `t` **absoluto** desde el nacimiento del nodo: `t = 1` en el periodo de nacimiento, `t = 2` en el siguiente, y así. **No se reinicia por ventana.** Con `t` reiniciado, cualquier ley de potencia da `b` decreciente por aritmética.
- **Nacimiento en epidemias:** la primera semana con incidencia > 0 después de que el acumulado del periodo del dominio llegue a ≥ 100 casos. El acumulado se cuenta desde la primera semana del periodo del dominio (§3).
- **Nacimiento en el resto:** el primer año con dato, es decir, con celda no vacía y valor > 0 (§1.1).
- La serie de cada nodo va desde su nacimiento hasta el último periodo del dominio con dato.

### 1.3 Ventanas

| Tipo | Ancho | Paso | Mínimo de puntos con dato |
|---|---|---|---|
| Epidemias (semanal) | 9 semanas | 4 semanas | 7 de 9 (≥ 70 %) |
| Anuales | 10 años | 5 años | 7 de 10 (≥ 70 %) |

- La ventana `k` (k = 0, 1, 2…) cubre `t ∈ [1 + k·paso, k·paso + ancho]`.
- Solo cuentan las ventanas **completas**: su último periodo no pasa del último periodo del dominio.
- Una ventana con menos del mínimo de puntos con dato se descarta. Un nodo necesita **≥ 3 ventanas válidas**; si no, queda fuera y se lista.
- En cada ventana válida, `b_k` es la pendiente OLS de `log(nivel)` contra `log(t)`.
- **Ritmo de decaimiento:** `d` es la pendiente OLS de `b_k` contra `k`, sobre las ventanas válidas del nodo. Los huecos de `k` se permiten.

### 1.4 Ajuste de serie completa

- Por nodo, `log(nivel) = α + β·log(t)` por OLS, con todos los puntos válidos desde el nacimiento.
- **`β` es el «b de la serie completa»** que usan el nulo de H-bt1 y la comparación de H-bt2.

## 2. Datos de entrenamiento (ya vistos)

E3, E4, B, A2, Energía, EFIPEM y Finanzas-mundo.
- **Son vistos:** sirvieron para la prueba de conmensurabilidad, que motivó H-bt1.
- Las ventanas y los umbrales de §1 los fijó el Capitán con esa prueba a la vista.
- **No se calculó `b(t)` ni `d` en ellos antes de este sello.**
- No entran en ninguna prueba confirmatoria. Después de la corrida se pueden reportar como exploratorio, con la misma maquinaria y declarado como tal.

## 3. Dominios de prueba (no vistos)

| # | Dominio | Nodo | Variable | Periodo | Fuente |
|---|---|---|---|---|---|
| 1 | Zika | país | casos nuevos por semana (sospechosos + confirmados) | 2015-SE1 a 2016-SE52 | OPS (plataforma PLISA / portal de arbovirus) |
| 2 | Chikungunya | país | ídem | 2014-SE1 a 2014-SE52 | OPS |
| 3 | Dengue | país | ídem | 2023-SE1 a 2024-SE52 | OPS |
| 4 | Usuarios de internet | país | % de la población (`IT.NET.USER.ZS`) | todos los años | UIT, World Telecommunication/ICT Indicators Database, vía la API del Banco Mundial |
| 5 | Suscripciones móviles | país | conteo (`IT.CEL.SETS`) | todos los años | UIT vía la API del Banco Mundial |
| 6 | PIB real por estado, EE.UU. | estado (50 + DC) | PIB real, dólares encadenados (SAGDP9) | 1997 en adelante | BEA, `SAGDP.zip` |
| 7 | PIB real por estado, Brasil | unidad de la federación (27) | PIB a precios corrientes (tabla 5938, var. 37) deflactado | 2002–2023 | IBGE, API de agregados |

**Lo que se declara de cada fuente:**
- **Internet:** la UIT no da conteos de usuarios por esta vía; **solo hay %**, y queda declarado. No se deriva un conteo con la población. El DataHub de la UIT respondió 403 desde el entorno de trabajo; por eso la vía es el Banco Mundial, que redistribuye las mismas series de la UIT.
- **Brasil:** el PIB por unidad de la federación solo está disponible a precios corrientes. Se deflacta con el **deflactor implícito nacional** del IBGE (tabla 6784, variable 9811, variación anual %). El índice se encadena con 2002 = 1. Usar un deflactor nacional y no uno por estado es una limitación declarada.
- **OPS:** la serie semanal por país se exporta de los tableros de la OPS. El archivo exacto, el formato y si la fuente da incidencia o acumulados se registran en la adenda 1.
- **Agregados:** en todos los dominios se excluyen los agregados (regiones, grupos de ingreso, totales), decididos por códigos y etiquetas en la adenda 1.

**Licencias.** Si una fuente no permite redistribuir, en el repo queda solo su SHA-256 (como BIS) y se declara.
- **BEA:** dominio público (gobierno de EE.UU.).
- **IBGE:** datos abiertos con cita.
- **Banco Mundial:** CC BY 4.0, salvo restricción propia del indicador de la UIT, que se revisa en la adenda 1.
- **OPS:** se decide en la adenda 1 según sus términos. Por defecto, solo SHA.

## 4. Hipótesis confirmatorias

### H-bt1 — `b` decae con la madurez

- **Nulo explícito, por nodo:** una ley de potencia constante, `log(nivel) = α + β·log(t)` ajustada a la serie completa (§1.4), con residuos `e`.
- **Sustitutos:**
  - Bootstrap de bloques móviles de los residuos, en el orden temporal de los puntos válidos.
  - Longitud de bloque `L = max(2, round(n^(1/3)))`, con `n` = puntos válidos del nodo.
  - Los bloques se sacan con reemplazo, con inicio uniforme en `0 … n − L`; se concatenan y se recortan a `n`.
  - Sustituto: `log(nivel*) = α + β·log(t) + e*`, en los mismos `t` (los faltantes siguen faltando).
- **Réplicas:** 2000, con semilla fija **20261214**. En cada sustituto se recalcula `d` con las mismas reglas de §1.3.
- **Por dominio:** `p` es la fracción de réplicas en las que la mediana de `d*` del dominio (sobre sus nodos, con la misma réplica para todos) es ≤ la mediana de `d` observada. Es unilateral.
- **En el conjunto:** prueba de signos unilateral sobre todos los nodos de prueba con `d ≠ 0`. `k = #{d < 0}`; `p = P(X ≥ k)` con `X ~ Bin(n, 1/2)`.
- **Respaldada** si se cumplen las dos condiciones:
  1. `p < 0.05` en **≥ 5 de los 7** dominios de prueba;
  2. prueba de signos con `p < 0.05`.
- **No respaldada** si falla cualquiera de las dos.
- **Crecimiento que acelera:** si la mediana de `d` es > 0 en la mayoría de los dominios (≥ 4 de 7), se reporta explícitamente así y no como «no concluyente».

### H-bt2 — el ritmo `d` distingue dominios mejor que `b`

- **Clasificador:** centroide más cercano, leave-one-out por nodo, solo en los 7 dominios de prueba.
  - Rasgo unidimensional: `d` en un caso, `β` (§1.4) en el otro.
  - En cada paso, el centroide de cada dominio es la media del rasgo en sus nodos restantes, y el nodo va al dominio de centroide más cercano (distancia absoluta).
  - Los empates van al dominio de menor número en la tabla de §3.
- **Métrica:** exactitud balanceada, es decir, la media del recall por dominio.
- **Permutación:** 2000 permutaciones de las etiquetas de dominio entre los nodos (tamaños fijos), semilla **20261214**. `p` es la fracción de permutaciones con exactitud balanceada (con `d`) ≥ la observada.
- **Respaldada** si se cumplen las dos condiciones:
  1. la exactitud balanceada con `d` es > que con `β`;
  2. es > 1/7 con `p < 0.05`.
- **Si con `d` queda por debajo del azar o de `β`**, se reporta así.

## 5. Exploratorio declarado (sin valor de contraste)

1. **¿`b(t)` es solo saturación?** Por nodo, en la serie completa y en espacio log, se comparan dos ajustes por AIC con errores gaussianos: ley de potencia `log y = log a + b·log t` (k = 2) contra logística `log y = log K − log(1 + exp(−r(t − t0)))` (k = 3). Se reporta la fracción de nodos que prefieren la logística por dominio, y si `d` difiere entre unos y otros.
2. **Cociente hub/nodo (descriptivo).** El hub es el nodo del dominio con mayor suma del nivel en el periodo. Se calcula `b` del cociente en las mismas ventanas, solo para describir.
3. **Entrenamiento (§2):** la misma maquinaria sobre E3, E4, B, A2, Energía, EFIPEM y Finanzas-mundo, declarado como visto.

## 6. Lo que se reporta pase lo que pase

- Por dominio:
  - nodos con dato, nodos con ≥ 3 ventanas válidas y nodos excluidos con su motivo;
  - mediana de `d`, % de `d < 0` y `p` de H-bt1;
  - mediana de `β`.
- Prueba de signos.
- Exactitud balanceada con `d` y con `β`, la matriz de confusión y `p` de la permutación.
- Los SHA-256 de todas las entradas, el del script y el log de la corrida.
- Cualquier desviación de este texto, por adenda, con el resultado anterior reportado igual.

## 7. Orden de trabajo (obligatorio)

1. **Sello:** commit propio con este texto, sin cálculo.
2. **Adenda 1, estructura:**
   - Descargar los archivos y registrar SHA-256, tamaño y fecha de descarga.
   - Inspeccionar **solo disponibilidad**: celdas vacías o llenas, fechas, países y estados. De ahí sale qué nodos pueden cumplir los mínimos por dominio, como cota superior: el nacimiento real exige valores y se fija en la corrida.
   - **Ningún valor numérico se convierte ni se lee.**
   - El script de análisis queda con su SHA-256. Una prueba sobre los archivos reales aborta si el modo de estructura convierte un valor, igual que en Energía.
   - Commit.
3. **Release v2.9.0** con este preregistro y la adenda 1, antes de calcular. El Capitán verifica el registro de Zenodo.
4. **Solo después de esa verificación:** una corrida única con el script registrado, con log. Dos corridas deben dar salidas idénticas. El resultado va tal como salga en `ADENDA2_BT_RESULTADO_<fecha>.md`.

Si el script cambia después de ver resultados, el cambio es una adenda y el resultado anterior se reporta igual.
