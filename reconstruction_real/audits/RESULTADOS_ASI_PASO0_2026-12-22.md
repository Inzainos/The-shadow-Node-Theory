# Resultado — ASI de mercado, Paso 0 (exploratorio)

**Protocolo:** `docs/PROTOCOLO_ASI_PASO0_2026-12-22.md` (commit `9363660`, anterior a cualquier
cálculo). **Script:** `reconstruction_real/code/asi_paso0.py`, SHA-256 `b95ea8ba…5539f`
(commit `02b4f73`, anterior a la corrida). **Corrida única:** 2026-12-23, 04:20:01–04:20:27 UTC.
**Datos:** `data/binance_cierres_diarios.csv.gz` (SHA-256 `dc9c6cd9…23907`) hasta 2025-12-31.
**Salidas:** `reconstruction_real/data/asi_paso0/`.

## Veredicto: **no pasa**

El ASI no cumple ninguno de los dos criterios. Las dos sensibilidades dan el mismo veredicto.

| Análisis | Filas | `D` medio (ASI − `1 − R²`) | IC95 | `G` medio (completo − base) | IC95 | Veredicto |
|---|---|---|---|---|---|---|
| Principal | 5 872 | +0.011 | −0.015 a +0.037 | +0.0004 | −0.013 a +0.014 | no pasa |
| S1 (sin precio final = peor tercio) | 5 996 | +0.017 | −0.009 a +0.043 | +0.0001 | −0.011 a +0.011 | no pasa |
| S2 (sin BULL, BEAR, PAXG) | 5 853 | +0.011 | −0.015 a +0.036 | +0.0004 | −0.013 a +0.015 | no pasa |

22 cortes, 18 de prueba para el criterio 2. Bootstrap por trimestre, 10 000 réplicas, semilla
20261222. 124 pares no tenían precio final.

## El efecto va al revés de la hipótesis

AUC medio de cada predictor, con la orientación fijada en el protocolo (§6), donde 0.5 es el
azar:

| Predictor | AUC medio | Cortes con AUC > 0.5 |
|---|---|---|
| ASI (más alto = menos riesgo) | 0.449 | 4 de 22 |
| `1 − R²` (más alto = menos riesgo) | 0.437 | 4 de 22 |
| Volatilidad 90 d (más alta = más riesgo) | 0.602 | 19 de 22 |
| Caída previa (más profunda = más riesgo) | 0.447 | 5 de 22 |

- Un ASI alto se asocia con **más** probabilidad de caer en el peor tercio, no con menos. Lo
  mismo pasa con `1 − R²`: el par más independiente de BTC tiende a rendir peor en los tres
  meses siguientes.
- El `D` positivo no es evidencia a favor del ASI. Solo dice que el ASI se equivoca un poco
  menos que `1 − R²` (12 de 22 cortes), y su IC95 cruza el cero.
- Invertir la hipótesis después de ver esto sería un ajuste a posteriori y no se hace.
- La volatilidad es el único predictor estable. En parte es mecánico: los activos más volátiles
  llenan las dos colas, incluido el peor tercio.
- Añadir el ASI al modelo `1 − R² + volatilidad + caída` no mejora la predicción fuera de
  muestra: `G > 0` en 8 de 18 cortes, con AUC base alrededor de 0.6.
- En esta tabla el ASI y `1 − R²` tienen Spearman 0.53, y el ASI y la volatilidad −0.01.

Detalle por corte en `por_corte_principal.csv`, `por_corte_s1.csv` y `por_corte_s2.csv`.

## Consecuencia (protocolo §11)

El ASI queda **descriptivo** en Delta: se reporta junto a la señal, sin valor predictivo
demostrado, y no se sella ningún preregistro. No se hace la revisión retrospectiva de
enero–agosto de 2026.

## Definición de los 48 colapsos del diseño A (motivo del autor, protocolo §0)

El protocolo cita «48 eventos en 11 semestres, 43 de ellos en los 2 últimos». La definición,
dada por el autor en la revisión de este PR:

- semestres que empiezan en 2020-06-30, 2020-12-31, …, 2025-06-30 y terminan en el inicio del
  siguiente (el último, el 2025-12-31);
- pares USDT sin BTCUSDT, con 151 cierres seguidos al inicio del semestre (la misma regla del
  universo, §3);
- caída al inicio < 99 % (cierre del inicio / máximo hasta el inicio − 1 > −0.99);
- colapso: el cierre exacto del último día del semestre es ≤ 1 % del máximo hasta el inicio;
- los pares sin precio ese día no cuentan.

Por semestre: 0, 0, 0, 0, 2, 2, 1, 0, 0, 10, 33 (total 48; 43 en los dos últimos). Se reprodujo
la cuenta exacta con `data/binance_cierres_diarios.csv.gz` hasta 2025-12-31, en un script
aparte que no se versiona. Este cálculo es posterior a la corrida y no cambia el veredicto.

## Declaraciones

- **No es ciego.** Antes del protocolo, el autor ya había visto rendimientos 2020–2025 del
  mismo archivo (colapsos y caídas ≥ 50 % por semestre, al descartar el diseño A).
- **Una sola corrida** de `correr`; no se repitió.
- **Prueba de la maquinaria antes de la corrida:** el análisis se ejecutó una vez sobre los
  predictores reales con un resultado aleatorio, que no viene de ningún precio. Solo se
  comprobó que corre (22 cortes, 18 de prueba). No es dato ni resultado y no se versiona.
- **Regresión logística sin penalización:** en sklearn 1.10, la versión de la corrida, ya no
  existe `penalty=None`. El script usa el equivalente `alpha=0` (el mismo estimador; se comprobó
  contra `statsmodels.Logit`) y `penalty=None` en las versiones que lo aceptan.
- El modo `estructura` (universo de 83 a 371 pares por corte; ningún par sin ASI) se corrió y
  se confirmó antes de `correr`, sin leer precios posteriores a ningún corte.
- Entorno: numpy 2.5.5, pandas 3.1.2, scikit-learn 1.10.0 (en `resumen.json`).
