# Protocolo — ASI de mercado, Paso 0 (exploratorio)

**Fecha:** 2026-12-22 · **Estado:** plan fijado en un commit propio **antes de cualquier cálculo**.
**Naturaleza:** exploratorio. No es un preregistro y no se sella en Zenodo. Decide si el ASI de
Delta merece una revisión retrospectiva y después un preregistro, o si se queda como dato
descriptivo.

## 0. Por qué existe este paso

El autor descartó el «diseño A» (el ASI predice colapso ≥ 99 % a 6 meses) con estos motivos,
medidos con `data/` hasta 2025-12-31:

- el colapso de 99 % da 48 eventos en 11 semestres, 43 de ellos en los 2 últimos;
- la caída previa sola separa los colapsos con AUC 0.98–0.99;
- las caídas ≥ 50 % van de 0 a 211 pares por semestre según lo que haga BTC.

Se reproducen después de este commit y se reportan aparte. No cambian ninguna regla de abajo.

**Lo ya visto sobre este periodo (declarado):** esos tres resultados son de rendimientos
2020–2025 del mismo archivo, así que este paso **no es ciego**. La exploración del ASI
(`reconstruction_real/code/asi_mercado_exploracion.py`, 269 ventanas hasta 2025-12-31) no
calculó rendimientos posteriores.

## 1. Datos

- `data/binance_cierres_diarios.csv.gz`, SHA-256
  `dc9c6cd920b2ab723d8744d1c2dab2859ce791b201c20639a2ce9022b9d23907`. El script lo verifica y
  se detiene si no coincide.
- Al cargar se descartan todas las filas con `fecha > 2025-12-31`, antes de cualquier cálculo.
  Ninguna salida puede contener una fecha posterior.

## 2. Cortes

22 cortes trimestrales, del 2020-06-30 al 2025-09-30 (el último día de cada trimestre). El
horizonte de cada corte termina en el corte siguiente; el del 2025-09-30 termina el 2025-12-31.

## 3. Universo por corte

- Pares USDT del archivo, **sin BTCUSDT**.
- Al corte, el par y BTCUSDT tienen un cierre en cada uno de los 151 días naturales que
  terminan en el corte (151 cierres seguidos; `asi_market.MIN_PRICES`).
- Si `compute_asi` devuelve `None` para un par, ese par sale del corte para **todos** los
  predictores, de modo que todos se comparan sobre la misma muestra.
- Un corte entra en los criterios solo si tiene al menos 30 pares con precio final. Si no, se
  reporta y queda fuera.

## 4. Predictores al corte (solo cierres ≤ corte)

| Predictor | Definición |
|---|---|
| ASI | `delta/asi_market.compute_asi` **sin cambios**, sobre los últimos 151 cierres alineados con BTC |
| `1 − R²` | `one_minus_r2` del mismo resultado (90 sesiones contra BTC) |
| Volatilidad 90 d | desviación típica (ddof = 1) de los 90 últimos rendimientos logarítmicos diarios del par |
| Caída previa | cierre del corte / máximo de todos los cierres del par hasta el corte − 1 (≤ 0) |

## 5. Resultado

- **Precio final:** el cierre del corte siguiente; si falta ese día, el último cierre de los 6
  días anteriores. Si no hay ninguno, el par no tiene precio final.
- **Rendimiento a 3 meses:** precio final / cierre del corte − 1.
- **Peor tercio:** `y = 1` si el rango percentil del rendimiento dentro del corte
  (`rank(pct=True)`, empates promediados) es ≤ 1/3; si no, `y = 0`.
- **Análisis principal:** solo pares con precio final.

## 6. Hipótesis

Un ASI alto se asocia con **menos** probabilidad de caer en el peor tercio.

Orientación fijada ahora y que no se invierte después de ver datos. En los AUC, el puntaje de
riesgo es `−ASI` para el ASI y `−(1 − R²)` para la línea base: las dos leen «más autonomía
frente a BTC = menos riesgo». La volatilidad (`+vol`) y la caída previa (`−caída`, más profunda =
más riesgo) solo se reportan.

## 7. Criterio de paso (los dos)

Bootstrap por **trimestre** (se remuestrean cortes con reemplazo, no pares): 10 000 réplicas,
semilla 20261222, IC95 por percentiles 2.5 y 97.5.

1. **El ASI supera a `1 − R²` en AUC medio.** Por corte, `D_k = AUC(−ASI) − AUC(−(1 − R²))`. Pasa
   si la media de `D_k` es > 0 y el límite inferior de su IC95 es > 0.
2. **El ASI mejora el modelo base fuera de muestra.**
   - Base: regresión logística `y ~ (1 − R²) + vol + caída`. Completo: base + ASI.
   - Sin penalización (`sklearn.linear_model.LogisticRegression(penalty=None)`), con las
     variables estandarizadas con la media y la desviación del entrenamiento.
   - Ventana creciente: el corte de prueba `k` se predice con un modelo entrenado solo con los
     cortes anteriores, cuyos resultados terminan a más tardar en el corte `k`. Hacen falta al
     menos 4 cortes de entrenamiento, así que se prueba del 5.º corte (2021-06-30) al 22.º:
     18 cortes de prueba.
   - Por corte de prueba, `G_k = AUC(completo) − AUC(base)`. Pasa si la media de `G_k` es > 0 y
     el límite inferior de su IC95 es > 0.

**Veredicto:** «pasa» si se cumplen 1 y 2; si no, «no pasa». Se toma solo del análisis principal.

## 8. Sensibilidades (se reportan; no deciden)

- **S1:** los pares sin precio final cuentan como peor tercio (`y = 1`) y entran en el análisis.
- **S2:** sin BULLUSDT, BEARUSDT (tokens apalancados de BTC) ni PAXGUSDT (respaldado en oro).

## 9. Lo que se reporta pase lo que pase

- Por corte: tamaño del universo, pares sin precio final, AUC de cada predictor solo, `D_k` y,
  en los cortes de prueba, AUC base, AUC completo y `G_k`.
- Medias, IC95 y veredicto, del análisis principal y de las sensibilidades.
- El resultado se publica aunque sea negativo.

## 10. Orden de trabajo

1. Este commit, solo con el protocolo.
2. El script `reconstruction_real/code/asi_paso0.py`:
   - modo `estructura`: universo y predictores, sin leer ningún precio posterior a un corte;
   - modo `correr`: la corrida única.
3. Commit del script con su SHA-256 antes de correr `correr`.
4. **Una sola corrida** de `correr`. Salidas en `reconstruction_real/data/asi_paso0/` y
   resultado en `reconstruction_real/audits/RESULTADOS_ASI_PASO0_2026-12-22.md`.
5. PR en borrador. No se fusiona sin el visto bueno del autor.

## 11. Qué sigue

- **Si pasa:** revisión retrospectiva en enero–agosto de 2026, que no es una ventana limpia.
  Después, preregistro con DOI y cortes trimestrales posteriores al sello.
- **Si no pasa:** el ASI queda descriptivo en Delta y no se sella nada.
