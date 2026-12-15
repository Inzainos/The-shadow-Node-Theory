# Adenda 2 al preregistro b(t) — resultado de H-bt1 y H-bt2 (corrida única)

**Fecha:** 2026-12-15
**Responde a:** §4–§7 de `PREREGISTRO_BT_2026-12-14.md`, con las adendas 0, 1, 1b y 1c. Resultado tal como salió.

## 1. Veredictos

- **H-bt1 (`b` decae con la madurez): respaldada.** 6 de 7 dominios con `p < α*` (la regla pide ≥ 5) y prueba de signos conjunta con 446 de 588 nodos con `d < 0`, p = 8.1·10⁻³⁸.
- **H-bt2 (`d` distingue dominios mejor que `b`): no respaldada.** La exactitud balanceada es 26.9 % con `d` y 44.4 % con `b` de la serie completa. `d` supera el azar (14.3 %; ninguna de 2000 permutaciones lo iguala, p < 0.0005), pero la regla exige también superar a `b`.
- **«Crecimiento que acelera»:** no aplica al conjunto (mediana de `d` > 0 en 1 de 7 dominios). Sí describe al PIB de EE.UU.

**Alcance de H-bt1.** Lo que la regla respalda es que una ley de potencia con `b` constante no describe estos niveles y que `b(t)` baja en 6 de 7 dominios. No identifica la causa, y en el exploratorio no es una propiedad general (§5.1).

## 2. Sello y corrida

| Paso | Momento (UTC) |
|---|---|
| Registro de v2.9.0 en Zenodo, DOI 10.5281/zenodo.25228211 (tag sobre `de55c8d`) | 2026-12-15 08:04:17 |
| Corrida única | 2026-12-15 08:16:48 |

- **Antes de correr** se comprobó que `bt_prueba.py` (SHA-256 `4aa229417874002e639673a6cb9ab835ee5af7d2a8962e76f740345cdb52f0e2`) es el de la Adenda 1c y el del tag, y que las 9 entradas, FluNet incluido, coinciden en SHA-256 y tamaño con la Adenda 1.
- **Segunda corrida:** `por_nodo.csv`, `por_ventana.csv`, `resumen_dominios.csv` y `resultado.json` idénticos byte a byte. El log solo difiere en la hora.
- **Entorno:** Python 3.11.16, numpy 2.4.6, scipy 1.17.1.
- **Salidas** en `reconstruction_real/data/bt/corrida/`, guardadas en un commit propio (`6936829`) antes de cualquier análisis exploratorio:

| Archivo | SHA-256 |
|---|---|
| `resultado.json` | `0c2d74dafa20bda1eb70b0e7b916dc67ec6f3e07ab126e0d62589c8244839bb7` |
| `resumen_dominios.csv` | `6cc713a84069071ed35216dcd7d7253abe213ae41e9cab4d34e50e55ae158186` |
| `por_nodo.csv` | `72bc1c60864e4df232a44073a094b79d6d1038d4c459cac6044d63944e3c4ddd` |
| `por_ventana.csv` | `d8deb7e07e58db5c80d566e0980616f6a92d925c37cf049ba153a8a2928140ab` |
| `corrida_log.txt` | `5342a6119d7b0bdd63ef1b82dd5ad4df0f9e0f40ed90c54614be2b1abfaa47cb` |

## 3. H-bt1 por dominio

| # | Dominio | Nodos con `d` / con dato | Mediana de `d` | % `d < 0` | p | α\* | ¿Pasa? | Mediana de `β` |
|---|---|---:|---:|---:|---:|---:|---|---:|
| 1 | Gripe A(H1N1) | 70 / 123 | −0.729 | 74.3 | < 0.0005 | 0.0130 | sí | −0.936 |
| 2 | Ébola | 18 / 60 | −0.688 | 77.8 | < 0.0005 | 0.0035 | sí | −0.680 |
| 3 | Cólera, Yemen | 20 / 22 | −0.499 | 100.0 | 0.0010 | 0.0040 | sí | −0.660 |
| 4 | Internet | 200 / 213 | −0.295 | 71.0 | < 0.0005 | 0.0015 | sí | +2.498 |
| 5 | Móvil | 202 / 214 | −0.642 | 95.5 | < 0.0005 | 0.0040 | sí | +2.839 |
| 6 | PIB EE.UU. | 51 / 51 | **+0.064** | 11.8 | 1.0000 | 0.0010 | **no** | +0.178 |
| 7 | PIB Brasil | 27 / 27 | −0.059 | 70.4 | 0.0010 | 0.0015 | sí | +0.213 |

`d` es el cambio de `b` por ventana (4 semanas o 5 años). «< 0.0005» significa que ninguna de las 2000 réplicas quedó por debajo.

- **PIB de EE.UU. va al revés:** `b` sube en 45 de 51 estados. No es falta de potencia ni `b` constante.
- **PIB de Brasil pasa por poco:** 2 de 2000 réplicas, y el umbral admite como mucho 2. Sin Brasil quedarían 5 de 7 y la regla se cumpliría igual.
- **Nodos fuera:**
  - Gripe: 33 sin nacimiento y 20 con menos de 3 ventanas.
  - Ébola: 30 y 13.
  - Cólera: 1 y 1.
  - Internet: 8 y 9.
  - Móvil: 3 y 12.
  - Los que quita el lector (agregados, subnacionales) están en la Adenda 1. La lista completa está en `por_nodo.csv`.
- **Valores ≤ 0 tratados como faltantes desde el nacimiento:** 1690 semanas en gripe, 36 en ébola y 40 en cólera. Ninguna celda fue no numérica.

**Ruido de los residuos** (lo pide la Adenda 1c §5). Es la mediana por dominio de la desviación y la autocorrelación de los residuos del ajuste de potencia, en log. Incluye el desajuste de la curva, no solo ruido.

| Dominio | Puntos por nodo | Desviación | Autocorrelación a 1 paso | Desviación de la innovación |
|---|---:|---:|---:|---:|
| Gripe | 43 | 1.46 | 0.64 | 1.03 |
| Ébola | 22 | 1.01 | 0.09 | 0.96 |
| Cólera | 33 | 0.87 | 0.54 | 0.63 |
| Internet | 30 | 0.43 | 0.70 | 0.28 |
| Móvil | 32 | 0.64 | 0.77 | 0.39 |
| PIB EE.UU. | 29 | 0.05 | 0.69 | 0.04 |
| PIB Brasil | 22 | 0.06 | 0.56 | 0.05 |

Como H-bt1 quedó respaldada, la cláusula de baja potencia de la Adenda 1c no aplica al veredicto. Los dominios ruidosos pasaron porque su caída de `b` es mucho mayor que la de 1.0 a 0.5 que se simuló.

## 4. H-bt2

Recall por dominio (% de nodos bien clasificados, leave-one-out):

| Rasgo | Gripe | Ébola | Cólera | Internet | Móvil | PIB EE.UU. | PIB Brasil | **Balanceada** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `d` | 4.3 | 22.2 | 0.0 | 19.5 | 19.3 | 86.3 | 37.0 | **26.9** |
| `β` | 57.1 | 22.2 | 10.0 | 49.0 | 55.9 | 64.7 | 51.9 | **44.4** |

Casi todo lo que `d` gana al azar viene de los dos PIB. Entre epidemias, internet y móvil apenas separa. La matriz de confusión está en `resultado.json`.

## 5. Exploratorio (no confirmatorio, no cambia los veredictos)

Es posterior a la corrida y se diseñó con el resultado a la vista, salvo §5.1 y §5.2, que el preregistro ya anunciaba.

- Script: `reconstruction_real/code/bt_exploratorio.py`, SHA-256 `6cd17f9dfea2c23b5c7a0db01cbdae86ed37b732e5088ea545baaa14ad74ec83`, 9 455 bytes. Importa el script sellado sin modificarlo.
- Salidas: `reconstruction_real/data/bt/exploratorio/`.

### 5.1 Entrenamiento (preregistro §5.3; datos ya vistos)

| Dominio | Nodos con `d` | Mediana de `d` | % `d < 0` | Mediana de `β` | % prefiere logística |
|---|---:|---:|---:|---:|---:|
| E3 (COVID, incidencia semanal) | 222 | −0.236 | 87.4 | −0.389 | 48.2 |
| E4 (mpox, incidencia semanal) | 43 | −0.325 | 74.4 | −0.498 | 23.3 |
| B (PIB per cápita) | 89 | **+0.159** | 6.7 | +0.438 | 91.0 |
| A2 (población de ciudades) | 1704 | **+0.101** | 13.0 | +0.730 | 98.7 |
| Energía (generación) | 192 | **+0.086** | 28.6 | +0.226 | 82.3 |
| EFIPEM (ingresos deflactados) | 31 | −0.127 | 96.8 | +0.265 | 96.8 |
| Finanzas-mundo | 0 de 143 | — | — | — | — |

- **En niveles económicos y de población, `b` suele subir:** B, A2 y Energía en el entrenamiento y PIB de EE.UU. en la prueba. Baja en EFIPEM y, poco, en PIB de Brasil.
- **El decaimiento fuerte aparece en epidemias y en adopción** (internet, móvil): series que suben y bajan, o que se acercan a un techo.
- En las series económicas `t = 1` es el primer año con dato, no un nacimiento. Con ese origen, un crecimiento exponencial da `d > 0` por aritmética.
- Finanzas-mundo tiene 15 años de calendario: como mucho 2 ventanas, ningún nodo entra.
- B usa los 89 países nodo, desde 1950 o desde el inicio de su par si es posterior. Estos dominios no tienen α\*, así que no se da veredicto; las `p` sin calibrar están en el CSV.

### 5.2 Ley de potencia contra logística (preregistro §5.1) y cociente hub/nodo (§5.2)

| Dominio | % prefiere logística (AIC) | Mediana de `d` si la prefiere | si no | Mediana de `d` del cociente hub/nodo |
|---|---:|---:|---:|---:|
| Gripe | 22.9 | −0.652 | −0.736 | +0.759 |
| Ébola | 50.0 | −0.835 | −0.424 | +0.854 |
| Cólera | 95.0 | −0.493 | −0.778 | +0.039 |
| Internet | 49.5 | −0.445 | −0.106 | −0.031 |
| Móvil | 82.2 | −0.643 | −0.563 | +0.202 |
| PIB EE.UU. | 94.1 | +0.068 | −0.005 | +0.123 |
| PIB Brasil | 100.0 | −0.059 | — | −0.074 |

- **En internet y móvil la saturación es una explicación suficiente de buena parte del decaimiento.** En internet, `d` es cuatro veces mayor en los países que prefieren la logística, y la variable tiene techo en 100 %.
- **Preferir la logística no equivale a saturar:** lejos del techo es casi una exponencial, y por eso también gana en PIB de EE.UU., donde `b` sube. Con parámetro `r` negativo describe una caída, como en las epidemias.
- El AIC supone errores independientes, y aquí no lo son.

### 5.3 ¿Aguanta la calibración con los nodos reales?

La Adenda 1c §6 avisó de que el nacimiento real podía acortar las series. Se repitió el nulo con los nodos, largos y huecos que entraron de verdad, y con φ de hasta 0.95. «p calibrada» es la fracción de dominios simulados sin decaimiento con una `p` igual o menor que la observada.

| Dominio | Rechazo a α\*, φ = 0.8 | p calibrada, φ = 0.5 | φ = 0.8 | φ = 0.9 | φ = 0.95 |
|---|---:|---:|---:|---:|---:|
| Gripe | 6.7 % | 0.0005 | 0.015 | 0.012 | 0.016 |
| Ébola | 5.5 % | 0.003 | 0.020 | 0.022 | 0.036 |
| Cólera | 5.8 % | 0.011 | 0.038 | 0.047 | 0.043 |
| Internet | 4.3 % | 0.006 | 0.027 | 0.047 | 0.048 |
| Móvil | 6.8 % | 0.008 | 0.027 | 0.049 | 0.048 |
| PIB EE.UU. | 4.0 % | 1.000 | 1.000 | 1.000 | 1.000 |
| PIB Brasil | 5.0 % | 0.025 | 0.050 | 0.056 | 0.077 |
| **Dominios con p calibrada < 0.05** | | **6** | **5** | **5** | **5** |

- **El control del 5 % no fue exacto:** con φ = 0.8 el rechazo a α\* llega a 6.8 %.
- **El conteo aguanta en ≥ 5 de 7, pero justo.** Con φ ≥ 0.9, cólera, internet y móvil quedan a menos de un punto de 0.05, y el error de simulación es ≈ 0.5 puntos. Brasil deja de pasar con φ ≥ 0.8.

## 6. Desviación del texto sellado

**Qué pasó.** El preregistro corta la serie y las ventanas en el último periodo del dominio **con dato** (§1.2–1.3). El script usa el final del calendario fijo. En ébola y cólera el calendario sigue después del último informe, así que una ventana podía terminar más allá si conservaba 7 de 9 puntos. La Adenda 1 §3.2 decía que esas ventanas no contaban, y no era exacto.

**Alcance.** 2 de las 75 ventanas de ébola, en 2 nodos. Ninguna en gripe ni cólera.

**Efecto.** Se repitió todo con el corte del texto (`exploratorio/corte_ultimo_dato/`):
- H-bt1 sale igual en los siete dominios, con la misma mediana y la misma `p`, y la prueba de signos no cambia.
- La exactitud balanceada con `d` baja de 26.9 % a 26.2 %.
- **Ningún veredicto cambia.** El resultado que vale es el de la corrida registrada (§1).

## 7. Salvedades

- **Los nodos no son independientes.** Una misma ola o una misma crisis afecta a muchos a la vez. La prueba de signos, el nulo y su calibración los tratan como independientes, así que la p conjunta de 8.1·10⁻³⁸ exagera la evidencia.
- **Epidemias:** la incidencia sube y baja. `b` pasa de ≈ 0 a muy negativo porque la ola termina; eso basta para dar `d < 0`.
- **Gripe** cuenta muestras de laboratorio y depende del esfuerzo de prueba de cada país (Adenda 0 §5).
- **Escalas distintas:** ébola y cólera son subnacionales, los PIB estatales y el resto nacional.
- **Brasil** usa un deflactor nacional para todos los estados.
- **No hay lectura causal** ni apoyo a `φ`: esta prueba no mide fricción.
