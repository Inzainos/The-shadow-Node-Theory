# Adenda 3 al preregistro del dominio Energía — resultado de H3-E (corrida única) y hindcast

**Fecha:** 2026-12-14 · **Responde a:** §2.1 (pasos 4 y 5), §3 y §9 de `PREREGISTRO_ENERGIA_2026-12-14.md`, con las adendas 0–2. Append-only. Resultado tal como salió.

## 1. Veredicto

**Veredicto de la regla (análisis principal): no concluyente — por debajo de la línea base. Lectura pública: H3-E no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6).** El signo de b congelado con 2000–2019 acierta la dirección de R entre 2019 y 2024 en 113 de 192 países. La clase mayoritaria («R baja», 128 de 192) acierta el 66.7 %, por encima del límite superior del IC95 del acierto de b. b tampoco supera a la persistencia (60.9 %). Sí supera al nulo AR(1) (p < 0.0005), pero ese nulo revierte a la media y acierta en promedio solo 0.33, así que no es la comparación exigente aquí.

**Fuente del veredicto: la corrida 1** (script SHA-256 `af2bbb973ed0342d9f604cb3ef04f29b9dde5459e39d142795d4af81eb27c318`, el registrado en la adenda 1). Todas las cifras de la tabla salen de su log (`resultado_2026-12-14_log.txt`, una línea por análisis con n, exclusiones, sube/baja, aciertos, líneas base, IC95, p y veredicto) y de sus cuatro CSV de detalle (§3). La columna «IC95 b − (i)» sale del JSON de la corrida 1 (`resultado_2026-12-14_resultado.json`), salvo la fila del panel 1985 (*), que solo está en el JSON de la corrida 2. La corrida 2 no aporta ninguna otra cifra: solo recupera ese bloque del JSON.

| Análisis | n | Sube / baja | Acierto de b | Balanceado | Base (i) mayoría | Base (ii) persistencia | IC95 acierto de b | IC95 b − (i) | p AR(1) | Veredicto de la regla |
|---|---|---|---|---|---|---|---|---|---|---|
| **Principal (panel 2000–2024)** | 192 | 64 / 128 | **0.589** | 0.609 | 0.667 | 0.609 | 0.521–0.656 | −0.182 a +0.021 | 0.000 | **no concluyente — por debajo de la línea base** |
| Panel 1985–2024 | 75 | 24 / 51 | 0.627 | 0.637 | 0.680 | 0.653 | 0.520–0.733 | −0.213 a +0.107 (*) | 0.000 | falsa |
| Total con entradas | 194 | 66 / 128 | 0.598 | 0.618 | 0.660 | 0.603 | 0.531–0.670 | −0.160 a +0.041 | 0.000 | falsa |
| Sin top-5 de 2019 | 187 | 62 / 125 | 0.578 | 0.599 | 0.668 | 0.599 | 0.508–0.647 | −0.198 a +0.011 | 0.000 | no concluyente — por debajo de la línea base |

p AR(1) = 0.000 quiere decir que ninguna de las 2 000 réplicas del nulo igualó el acierto observado. «Falsa» es la salida de la regla cuando el IC95 incluye la mejor línea base: el signo de b no se distingue de ella.

**Sensibilidad ponderada por X_c(2019)** (declarada en §3 como sensibilidad que no decide; no entra en el resumen): 0.900 en el principal, 0.887 en el panel 1985, 0.901 en total con entradas y 0.763 sin el top-5.

**Exclusiones:**
- **Principal:** 1, Lesoto (LSO), sin R > 0 en 2019 o 2024. La población del nulo es la misma (n_pob = n_nulo en los cuatro análisis).
- **Total con entradas:** 18. Son 15 países sin dato en 2024 (el 16.º, Niue, ya no tenía b) y Ucrania, que no tienen R en 2024, más Sahara Occidental y Lesoto.
- **Sin top-5:** se quitan CHN, USA, IND, RUS y JPN de la población; el denominador no cambia.

## 2. Lectura

- **Fallo frente a las líneas base:** en el principal, b pierde contra «R baja para todos» por 7.8 puntos y empata con la persistencia (0.609 frente a 0.609). Las dos sensibilidades que salen «falsa» dan lo mismo con IC95 más anchos: tampoco superan la mejor línea base.
- La sensibilidad ponderada (arriba) indica que el signo de b acierta más en los grandes generadores; no decide y no cambia la lectura.
- **R-análogo:** R es la cuota de cada país frente al resto del panel. Que la mayoría «baje» es en buena parte el reflejo de que unos pocos países crecen mucho (el total crece). Por eso la mayoría es una línea base fuerte. No se lee como «el nodo gana o pierde terreno» en sentido SNT.
- **Salvedades que viajan con el resultado (preregistro §3 y adendas 0–1):**
  - Entre ventanas cambia el régimen: la pandemia y el choque de precios en 2020–2024.
  - Puede haber una unión de fuentes en 2000 dentro de la ventana del panel 1985.
  - La serie de SRB de 2000–2004 podría incluir a Montenegro.
  - Los territorios con código propio cuentan como unidades.

## 3. Incidente de la corrida: el JSON perdió un bloque, los cálculos no

- **Corrida 1 — la única corrida de la prueba.** 2026-12-14 10:30:49 (hora local, log), 4 segundos después del commit de la adenda 2 (`08d15e7`, 10:30:45). Script SHA-256 `af2bbb973ed0342d9f604cb3ef04f29b9dde5459e39d142795d4af81eb27c318` (blob de `d399a91`, el de la adenda 1). El script calculó y registró en el log los cuatro análisis y escribió sus cuatro CSV de detalle. Al armar el JSON, la clave `panel_1985` se reutilizó para la lista de miembros del panel y **pisó el bloque de resultados de ese análisis**; después, el `print` final falló (`TypeError`, código de salida 1). La salida de consola se conserva completa en `resultado_2026-12-14_stdout_corrida1.txt`.
- **Corrección.** Script corregido: SHA-256 `5d8a04e676861c794bd3abea9bb1a14373902f8e662dcf2a86250ca54434050a` (blob de `f8142fa`). Diff completo entre ambos (`git diff d399a91 f8142fa -- reconstruction_real/code/energia_h3e_prueba.py`):

```diff
@@ -363,8 +363,9 @@ def modo_probar(args):
         res["miembros_denominador"] = len(m)
         salida[etiqueta] = res
         bis.escribir_detalle("%s_detalle_%s.csv" % (args.salida, etiqueta), filas, ex)
-    salida["panel_principal"] = miembros("principal", disponible, lista)
-    salida["panel_1985"] = miembros("panel_1985", disponible, lista)
+    # Claves distintas de las de los análisis (en la corrida 1 «panel_1985» pisó su resultado; adenda 3).
+    salida["miembros_panel_principal"] = miembros("principal", disponible, lista)
+    salida["miembros_panel_1985"] = miembros("panel_1985", disponible, lista)
     with open(args.salida + "_resultado.json", "w", encoding="utf-8") as fh:
         json.dump(salida, fh, indent=2, ensure_ascii=False)
     log.info("veredicto de H3-E (análisis principal): %s", salida["principal"]["veredicto"])
```

  Cambian solo los nombres de las dos claves de la lista de miembros, más una línea de comentario que no se ejecuta. Ningún cálculo cambia.
- **Corrida 2 — solo para recuperar el JSON** (semilla fija). Comprobaciones:
  - Los cuatro CSV de detalle salieron **idénticos byte a byte** a los de la corrida 1, así que se borraron las copias.
  - Las líneas de resultado del log coinciden cifra a cifra.
  - Los bloques `principal`, `total_con_entradas` y `sin_top5_2019` del JSON son iguales en las dos corridas.
  - El veredicto no se toma de la corrida 2 (§1).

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

Se corrió después de la corrida única, con el script corregido (el modo `hindcast` es idéntico en ambas versiones: el diff de §3 solo toca `modo_probar`), tal como fija la adenda 1 §5. Los b se ajustan con datos hasta 2014. Archivos: `hindcast_2026-12-14_resultado.json` (SHA-256 `766be3cd…de81`) y su log.

| Ventana | Panel | n | Acierto de b | Base (i) | Base (ii) persistencia | IC95 | Regla |
|---|---|---|---|---|---|---|---|
| 2014→2019 | 2000–2024 | 193 | 0.684 | 0.503 | 0.725 | 0.617–0.746 | falsa |
| 2014→2019 | 1985–2024 | 75 | 0.733 | 0.547 | 0.720 | 0.627–0.827 | falsa |
| 2014→2024 | 2000–2024 | 192 | 0.693 | 0.594 | 0.708 | 0.625–0.755 | falsa |
| 2014→2024 | 1985–2024 | 75 | 0.720 | 0.640 | 0.787 | 0.613–0.813 | falsa |

En el hindcast, b acierta entre 0.68 y 0.73, pero la persistencia acierta lo mismo o más. El patrón es el de H3-E: b no se separa de la mejor línea base. Es exploratorio y no cambia el veredicto.

## 5. Procedencia temporal (declaración)

El sellado (`17eec4b`, 10:12:41), las adendas 0–2 (`2a2d8c0` 10:27:21, `d399a91` 10:30:12, `08d15e7` 10:30:45) y la corrida 1 (10:30:49) ocurrieron **el mismo día, 2026-12-14, en commits locales** (horas UTC−6). **El orden sello → adendas → corrida se acredita solo con la historia de git;** no hubo un sello externo previo (ni push ni registro en Zenodo) antes de la corrida. Además, los datos de OWID de 2019–2024 eran públicos antes del sellado. Lo que el orden de commits muestra es que los b se congelaron y registraron antes de que el script convirtiera ningún valor de 2020–2024 (adenda 2 §3 y la prueba `test_energia_h3e_prueba.py`). No muestra que nadie hubiera visto esos datos públicos por otra vía; el preregistro declara en §1 lo único visto (la fila Paraguay 2025). Para conservar este orden en `main`, la rama se fusiona con merge commit, no con squash (`RELEASING.md`).

## 6. Qué queda

- **H3-E-P (§4, con la adenda 0), aprobado por el Capitán el 2026-12-14:** se congelan los b de 2000–2025 sobre el panel principal (t = año − 1999), con su SHA-256 registrado por adenda. **Ese CSV se archiva en Zenodo (un release que lo contenga) antes de que OWID o Ember publiquen los datos de 2026**, para que esta vez el orden tenga un sello externo y no solo la historia de git. Fecha límite del contraste: **2027-06-30**. Mismas líneas base y criterio; se reporta también sin Paraguay.
- La parte subnacional (§5) sigue exploratoria y PENDIENTE DEL DATO.
