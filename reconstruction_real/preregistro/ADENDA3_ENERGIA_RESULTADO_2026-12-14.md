# Adenda 3 al preregistro del dominio Energía — resultado de H3-E (corrida única) y hindcast

**Fecha:** 2026-12-14 · **Responde a:** §2.1 (pasos 4 y 5), §3 y §9 de `PREREGISTRO_ENERGIA_2026-12-14.md`, con las adendas 0–2. Append-only. Resultado tal como salió.

## 1. Veredicto

**H3-E, análisis principal: no concluyente — por debajo de la línea base.** El signo de b congelado con 2000–2019 acierta la dirección de R entre 2019 y 2024 en 113 de 192 países (0.589). La clase mayoritaria («R baja», 128 de 192) acierta 0.667, y el límite superior del IC95 del acierto de b (0.656) queda por debajo de ella. b no supera a ninguna de las dos líneas base. Sí supera al nulo AR(1) (p < 0.0005), pero ese nulo revierte a la media y acierta en promedio solo 0.33, así que no es la comparación exigente aquí.

| Análisis | n | Sube / baja | Acierto de b | Balanceado | Ponderado X(2019) | Base (i) mayoría | Base (ii) persistencia | IC95 acierto de b | IC95 b − (i) | p AR(1) | Veredicto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Principal (panel 2000–2024)** | 192 | 64 / 128 | **0.589** | 0.609 | 0.900 | 0.667 | 0.609 | 0.521–0.656 | −0.182 a +0.021 | 0.000 | **no concluyente — por debajo de la línea base** |
| Panel 1985–2024 | 75 | 24 / 51 | 0.627 | 0.637 | 0.887 | 0.680 | 0.653 | 0.520–0.733 | −0.213 a +0.107 | 0.000 | falsa |
| Total con entradas | 194 | 66 / 128 | 0.598 | 0.618 | 0.901 | 0.660 | 0.603 | 0.531–0.670 | −0.160 a +0.041 | 0.000 | falsa |
| Sin top-5 de 2019 | 187 | 62 / 125 | 0.578 | 0.599 | 0.763 | 0.668 | 0.599 | 0.508–0.647 | −0.198 a +0.011 | 0.000 | no concluyente — por debajo de la línea base |

p AR(1) = 0.000 quiere decir que ninguna de las 2 000 réplicas del nulo igualó el acierto observado. «Falsa» es la salida de la regla cuando el IC95 incluye la mejor línea base: el signo de b no se distingue de ella.

**Exclusiones:**
- **Principal:** 1, Lesoto (LSO), sin R > 0 en 2019 o 2024. La población del nulo es la misma (n_pob = n_nulo en los cuatro análisis).
- **Total con entradas:** 18. Son 15 países sin dato en 2024 (el 16.º, Niue, ya no tenía b) y Ucrania, que no tienen R en 2024, más Sahara Occidental y Lesoto.
- **Sin top-5:** se quitan CHN, USA, IND, RUS y JPN de la población; el denominador no cambia.

## 2. Lectura

- **Fallo frente a las líneas base:** en el principal, b pierde contra «R baja para todos» por 7.8 puntos y empata con la persistencia (0.609 frente a 0.609). Las dos sensibilidades que salen «falsa» dan lo mismo con IC95 más anchos: tampoco superan la mejor línea base.
- **El acierto ponderado por generación de 2019 es alto (0.90 en el principal).** El signo de b acierta en los grandes generadores y falla sobre todo en los pequeños. No decide nada (el preregistro lo declara como sensibilidad que no decide). Sin el top-5 baja a 0.76.
- **R-análogo:** R es la cuota de cada país frente al resto del panel. Que la mayoría «baje» es en buena parte el reflejo de que unos pocos países crecen mucho (el total crece). Por eso la mayoría es una línea base fuerte. No se lee como «el nodo gana o pierde terreno» en sentido SNT.
- **Salvedades que viajan con el resultado (preregistro §3 y adendas 0–1):**
  - Entre ventanas cambia el régimen: la pandemia y el choque de precios en 2020–2024.
  - Puede haber una unión de fuentes en 2000 dentro de la ventana del panel 1985.
  - La serie de SRB de 2000–2004 podría incluir a Montenegro.
  - Los territorios con código propio cuentan como unidades.

## 3. Incidente de la corrida: el JSON perdió un bloque, los cálculos no

- **Corrida 1** (la única corrida de la prueba; script SHA-256 `af2bbb97…c27c318`, el de la adenda 1). El script calculó y registró en el log los cuatro análisis y escribió sus cuatro CSV de detalle. Al armar el JSON, la clave `panel_1985` se reutilizó para la lista de miembros del panel y **pisó el bloque de resultados de ese análisis**; después, el `print` final falló (`TypeError`, código de salida 1). La salida de consola se conserva completa en `resultado_2026-12-14_stdout_corrida1.txt`.
- **Corrección:** solo el nombre de las claves de la lista de miembros (`miembros_panel_principal`, `miembros_panel_1985`). Script corregido: SHA-256 `5d8a04e676861c794bd3abea9bb1a14373902f8e662dcf2a86250ca54434050a`. No cambia ningún cálculo.
- **Corrida 2** (solo para regenerar el JSON completo; semilla fija). Comprobaciones:
  - Los cuatro CSV de detalle salieron **idénticos byte a byte** a los de la corrida 1, así que se borraron las copias.
  - Las líneas de resultado del log coinciden cifra a cifra.
  - Los bloques `principal`, `total_con_entradas` y `sin_top5_2019` del JSON son iguales en las dos corridas.
  - El resultado de arriba sale del JSON de la corrida 2, con el bloque `panel_1985` comprobado contra el log y el detalle de la corrida 1.

| Archivo (en `reconstruction_real/data/energia/h3e/`) | Bytes | SHA-256 |
|---|---|---|
| `resultado_2026-12-14_detalle_principal.csv` | 18 057 | `cf55a8841bd870e95178b53fb36bd65cda86fcf771099abd347e6ad00f081338` |
| `resultado_2026-12-14_detalle_panel_1985.csv` | 6 917 | `83afd2bc0480d06c281d052b20b0fdc5f18de88da2b6065d3b9c1434d19ec39d` |
| `resultado_2026-12-14_detalle_total_con_entradas.csv` | 19 030 | `d78db71033fa742bab5ccb6f5eb6ca0cb3c9d3f7af41ee17075466beaaec69d9` |
| `resultado_2026-12-14_detalle_sin_top5_2019.csv` | 17 619 | `73982e23a73de72166fbe4f3fb3dba23ad841d424d0ada0ff9ae7f78ef944634` |
| `resultado_2026-12-14_resultado.json` (corrida 1, sin el bloque `panel_1985`) | 8 002 | `a51de11bd168b15562f8499eca5699432759384e6fab4715146863d8f1196502` |
| `resultado_2026-12-14_corrida2_resultado.json` (completo) | 8 819 | `b9b05dd82f20f29c168279486cee5faf59712cd28d703a6173fb692548c9ff2c` |

Logs: `resultado_2026-12-14_log.txt` (corrida 1), `resultado_2026-12-14_corrida2_log.txt` y `_corrida2_stdout.txt`.

## 4. Hindcast (exploratorio, sin valor de contraste)

Se corrió después de la corrida única, con el script corregido, tal como fija la adenda 1 §5. Los b se ajustan con datos hasta 2014. Archivos: `hindcast_2026-12-14_resultado.json` (SHA-256 `766be3cd…de81`) y su log.

| Ventana | Panel | n | Acierto de b | Base (i) | Base (ii) persistencia | IC95 | Regla |
|---|---|---|---|---|---|---|---|
| 2014→2019 | 2000–2024 | 193 | 0.684 | 0.503 | 0.725 | 0.617–0.746 | falsa |
| 2014→2019 | 1985–2024 | 75 | 0.733 | 0.547 | 0.720 | 0.627–0.827 | falsa |
| 2014→2024 | 2000–2024 | 192 | 0.693 | 0.594 | 0.708 | 0.625–0.755 | falsa |
| 2014→2024 | 1985–2024 | 75 | 0.720 | 0.640 | 0.787 | 0.613–0.813 | falsa |

En el hindcast, b acierta entre 0.68 y 0.73, pero la persistencia acierta lo mismo o más. El patrón es el de H3-E: b no se separa de la mejor línea base. Es exploratorio y no cambia el veredicto.

## 5. Qué queda

- **H3-E-P (§4, con la adenda 0):** se congelan los b de 2000–2025 sobre el panel principal y se registran por adenda **antes** de descargar los datos de 2026 de OWID. Fecha límite: **2027-06-30**. Mismas líneas base y criterio. Se reporta también sin Paraguay.
- La parte subnacional (§5) sigue exploratoria y PENDIENTE DEL DATO.
