# Resultados de la prueba de conmensurabilidad del polo (exploratoria) — 2026-12-14

**Estado: EXPLORATORIO.** Protocolo:
[`docs/PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md`](../../docs/PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md)
(commit `cbe8c0a`, anterior a cualquier cálculo). Script:
`reconstruction_real/code/conmensurabilidad_polo.py`. Salidas y log en
`reconstruction_real/data/conmensurabilidad_polo/`. Cuatro corridas en total;
las dos últimas (después de agregar la tabla `arranque_vs_resto.csv` y de
etiquetar las ventanas de las epidemias como `k0`, `k1`…) dieron salidas
idénticas byte a byte, y el resumen y el veredicto no cambiaron desde la
primera.

## Veredicto de la regla: **MIXTO**

Firma del polo: mediana de b ≥ 0.25 y % b < 0 ≤ 10 %, sobre todos los ajustes
de las ventanas móviles (60 días con paso de 30 en las epidemias; ventanas en
años en los institucionales).

| Condición | Dominio | Construcción | Ajustes | Mediana de b | % b < 0 | Firma |
|---|---|---|---|---|---|---|
| 1 | E3 (COVID) | C3 | 8 640 (228 nodos) | −0.037 | 52.7 | no |
| 1 | E4 (mpox) | C3 | 606 (51 nodos) | −0.087 | 61.4 | no |
| 2 | Energía | C2 | 768 | +0.105 | 16.9 | no |
| 2 | EFIPEM (deflactado) | C2 | 93 | +0.142 | 8.6 | no |
| 2 | Finanzas-mundo | C2 | 396 | −0.069 | 59.3 | no |
| 2 | B | C2 | 2 874 | +0.134 | 14.5 | no |
| 2 | A2 | C2 | 8 520 | +0.240 | 3.0 | no |

- **Condición 1 falla:** con el nivel de incidencia (C3) medido en toda la
  serie, ninguna epidemia conserva la firma; más de la mitad de las ventanas
  tienen b < 0.
- **Condición 2 se cumple:** ningún dominio institucional tiene la firma con
  C2 en ventanas. El más cercano es A2 (mediana 0.240, 3.0 % b < 0), que queda
  debajo del umbral de la mediana por 0.010.
- **Falla exactamente una → mixto.** La lectura: las epidemias no tienen,
  medidas en toda su serie, una firma propia que las separe; y los dominios
  institucionales, medidos con la misma escala de ventanas, tampoco la tienen.

## ¿El polo es solo la fase de arranque?

Ventanas móviles de las epidemias, arranque (k0) frente al resto (k ≥ 1):

| Dominio | Construcción | k0: mediana, % b < 0 | k ≥ 1: mediana, % b < 0 |
|---|---|---|---|
| E3 | R original (acumulado) | +0.820, 0.0 % | +0.006, 0.1 % |
| E3 | C3 (incidencia) | +0.281, 36.3 % | −0.042, 53.1 % |
| E3 | C1 (hub/nodo) | −0.785, 97.8 % | +0.000, 49.3 % |
| E4 | R original (acumulado) | +0.292, 0.0 % | +0.003, 0.0 % |
| E4 | C3 (incidencia) | +0.083, 40.8 % | −0.102, 63.2 % |
| E4 | C1 (hub/nodo) | −0.200, 94.7 % | +0.002, 37.6 % |

**Sí.** El b alto del polo aparece solo con el acumulado y solo en la ventana
de arranque: fuera de ella el acumulado da b ≈ 0 (sin caer nunca por debajo,
por construcción) y la incidencia da b negativo en la mayoría de las ventanas.
Incluso en el arranque, la incidencia (C3) tiene más de un tercio de b < 0.

## Descriptivos con sesgo declarado (no entran en la regla)

**Ventana de arranque, umbrales 100 y 1000:**

| | E3, umbral 100 (228 nodos) | E3, umbral 1000 (228) | E4, umbral 100 (57) | E4, umbral 1000 (26 de 57) |
|---|---|---|---|---|
| R original | +0.820, 0.0 % | +0.474, 0.0 % | +0.292, 0.0 % | +0.142, 0.0 % |
| C3 | +0.281, 36.3 % | +0.081, 43.1 % | +0.083, 40.8 % | −0.221, 78.3 % |
| C1 (hub fijo) | −0.785, 97.8 % | −0.453, 96.5 % | −0.200, 94.7 % | −0.041, 76.9 % |

Mediana de b, % b < 0. Hubs: China (COVID, los dos umbrales), Canadá (mpox,
100), Estados Unidos (mpox, 1000), confirmados por el script contra los datos.
Con umbral 1000 quedan 228 nodos en E3 y 26 de 57 en E4. C3 en el arranque se
estima en 223 (E3) y 49 (E4) nodos con ≥ 30 días positivos.

- La R original reproduce el polo (b ≥ 0 en el 100 % de los nodos), y su
  mediana baja al subir el umbral: el arranque más tardío capta menos
  crecimiento.
- C1 tiene el sesgo al revés declarado: con el hub ya aplanado, hub/nodo cae
  en casi todos los nodos.

**C2 en el período completo de cada dominio** (sin ventanas):

| Dominio | Mediana de b | % b < 0 | Firma |
|---|---|---|---|
| Energía (2000–2024) | +0.226 | 12.5 | no |
| EFIPEM deflactado (2003–2023) | +0.265 | 0.0 | **sí** |
| EFIPEM nominal (1989–2025) | +1.735 | 0.0 | sí (100 % b ≥ 1) |
| Finanzas-mundo (2010–2024) | −0.102 | 56.6 | no |
| B (años del par) | +0.449 | 4.5 | **sí** |
| A2 (1950–2018) | +0.730 | 1.0 | **sí** |

Medidos sobre todo su período, los niveles de tres dominios institucionales
(ingresos estatales reales, PIB per cápita, población urbana) **tienen la
firma del polo**: la firma es la de una cantidad que crece durante el tramo
medido, no algo propio de las epidemias. En ventanas, esos mismos niveles la
pierden (A2 baja de 0.271 en 1950–69 a 0.184 en 1990–2009; EFIPEM de 0.266 en
2003–12 a 0.018 en 2013–22).

**La R original de Energía, Finanzas-mundo y B en ventanas:** mediana −0.010
(52.5 % b < 0), −0.074 (59.3 %) y +0.011 (45.9 %).

**Autocorrelación:** alta en todas las construcciones diarias (ρ mediano 0.78
a 0.91); con C3 en ventanas, E3 queda con 1 466 a 3 462 significativos de 4 838
estimables con las cotas AR(1). Tablas completas en `resumen.csv`.

## Lectura

El polo E3/E4 del corpus v7 es, en lo que esta prueba puede medir, **un efecto
de la medición** (acumulado más ventana de arranque) y no un régimen propio de
las epidemias: con la incidencia y sobre toda la serie, las epidemias tienen
mayoría de b < 0, y cualquier nivel que crece (población, PIB per cápita,
ingresos reales) muestra la misma firma si se mide en su tramo de crecimiento.
El veredicto formal es «mixto» porque la segunda condición se cumple; pero la
condición que falla es la que sostenía la idea de un polo epidémico.

Implicación para un preregistro de «dos regímenes»: no debe basarse en el b de
E3/E4 con acumulados en el arranque. Si se intenta, tiene que usar una
medición conmensurable (incidencia o nivel, en ventanas sobre toda la serie) y
fijar antes cómo tratar el sesgo de fase.

## Limitaciones

- Exploratorio: las series ya se habían visto; los umbrales de la firma (0.25,
  10 %) son los del autor, fijados antes de calcular.
- La unidad de la regla es el par nodo-ventana: las ventanas de un mismo nodo
  se solapan a la mitad y no son independientes; no se calcula p.
- **Fechas:** en el archivo de COVID, East Timor y Faroe Islands (nodos de E3)
  tienen filas duplicadas por fecha (2 688 y 2 068 filas para 1 674 fechas) y
  Burundi (E4) tiene un salto de 2 días. Como en la receta de E3, las ventanas
  cuentan filas, así que en esos tres nodos no equivalen a 60 días de
  calendario.
- EFIPEM se deflacta solo en 2003–2023 (el INPC de datos abiertos del INEGI
  empieza en 2003-01); 1989–2002 y 2024–2025 quedan fuera de C2.
- Finanzas-mundo: NPL % es una tasa, no un nivel.
- C3 descarta los días sin casos nuevos positivos; en las fases tardías de
  E4 muchas ventanas no llegan a 30 días positivos (606 ajustes de C3 frente a
  1 800 de C1).
