# Reorganización de la SNT — mapa de estatus (borrador 2)

**Fecha:** 2026-12-23 · **Base:** `main` en `5c042a9` · **Estado:** clasificación de §2 a §4 aceptada por el autor el 2026-12-23. La sección 2.1 es posterior a esa aceptación y está por revisar.

**Qué es:** el inventario de qué se sostiene, qué sigue abierto y qué ya no se afirma, con la prueba detrás de cada pieza. Sirve de base para reescribir la teoría empírica con los dominios nuevos.

**Qué no es:** no sustituye al [marco v34](../papers/marco_teorico.md) ni cambia ninguna etiqueta de sus axiomas. Las cláusulas 4 y 9 del marco lo piden así: el marco y la SNT empírica son documentos distintos, y una versión nueva no puede reducir el marco a la SNT. Tampoco es un manuscrito, y no toca los de PLOS ni MIT.

## 1. La SNT en un párrafo

La SNT describe cómo cambia en el tiempo la razón entre un hub y un nodo, `R(t) = métrica_hub / métrica_nodo`, resumida por `R(t) = a·t^b` cuando los datos lo permiten, y por separado cómo cae un sistema después de su máximo (`Δ`, capa ACO-A). Es un marco descriptivo con reglas de medición y de reporte. No es una ley universal, no identifica mecanismos por la forma de la curva y no ha mostrado capacidad de pronóstico.

## 2. Núcleo: lo que se sostiene

| Pieza | Evidencia | Hasta dónde llega |
|---|---|---|
| **`b` es un descriptor reproducible** | B: 446 pendientes reconstruidas desde Maddison. E3: 233 de 234 | Describe la ventana y nada más (§2.1). Los 446 pares no son 446 observaciones. En B la inferencia es indecidible: 290 de 446 series no son estimables y solo 12.3 % muestra cointegración |
| **La subida casi no informa la caída (`b ⊥ Δ`)** | Dos cohortes preregistradas, equivalencia con margen ±0.3. Cripto: 242 pares, ρ = −0.119, IC95 [−0.241, +0.007]. npm: 450 paquetes, ρ = +0.114, IC95 [+0.016, +0.209] | Es equivalencia práctica, no independencia. Los signos son opuestos y en npm el IC95 excluye el cero. 153 de los 242 máximos de cripto son de 2021 |
| **Una ciudad favorecida por decreto gana terreno más rápido que sus controles** | 8 de 8 casos con `d > 0`; Wilcoxon de una cola p = 0.0039 | Es el p mínimo posible con n = 8. La fuente deja fuera traslados que crecieron poco (sesgo de supervivencia) |
| **Reglas de medición y reporte** | Preregistros sellados con DOI, claims verificados contra CSV, series y sombras separadas, negativos publicados | Es método, no evidencia |

**Resultado respaldado, pero no general: `b` decae con la madurez (H-bt1).** Pasó en 6 de 7 dominios de prueba, con 446 de 588 nodos con `d < 0`. Dos precisiones obligatorias:

- Se midió sobre el **nivel del nodo**, no sobre `R(t)`. No es una afirmación sobre la razón hub/nodo.
- En dominios ya vistos ocurre lo contrario: `b` sube en B (+0.159), A2 (+0.101) y Energía (+0.086). Donde el decaimiento es fuerte bastan el fin de la ola o la saturación (82.2 % de los países prefiere la logística en telefonía móvil).

### 2.1 Lo que el núcleo todavía no muestra: la relación

La SNT habla de un hub y su nodo, pero ningún resultado del núcleo prueba una **relación** entre ellos:

- **En B, `b` es una resta.** La pendiente de `log(hub/nodo)` es exactamente la del hub menos la del nodo. Los 446 pares salen de 103 países, y un número por país reproduce el 98.0 % de su variación ([detalle](../reconstruction_real/audits/ADITIVIDAD_DOMINIO_B_2026-12-23.md)). `b` dice quién creció más rápido, no que uno influya en el otro.
- **`b ⊥ Δ` se midió en la serie propia** de cada moneda (precio contra USDT) y de cada paquete (descargas), no en una razón hub/nodo.
- **H-bt1** usa el nivel del nodo, y la prueba de ciudades compara a las favorecidas con controles.
- **La prueba directa de relación comercial no la encontró:** el hub comercial no se distingue de un país con la misma brecha (p = 0.78).

Lo que hoy se sostiene es una teoría de **trayectorias**. Que exista satelización, en el sentido de que el hub afecte al nodo, es la hipótesis central y sigue **abierta**.

## 3. Abierto: lo que falta decidir con datos

| Pieza | Qué se sabe | Qué la decide |
|---|---|---|
| **Hazard del colapso** | Positivo en todas las edades en cripto y en bancos (cualquier fin). **No respaldado en npm** (8 de 11 bandas) ni en quiebras bancarias solas. La forma cambia: crece en cripto (confundida con el calendario), es bañera en bancos y decrece en npm (ρ = −0.716) | Modelo edad-periodo-cohorte con censura |
| **Convergencia ACO-A hacia `m ≈ 1`** | La mediana de `\|log₁₀ m\|` cae de 0.292 a 0.071 en 18 casos; más cerrada que el nulo AR(1) (p = 0.013), pero ligada a ventanas que acaban en evento | Cohorte prospectiva cripto, ventana 2026-09-30 → 2027-09-30 |
| **El signo de `b` anticipa la dirección** | Dos pruebas retrospectivas por debajo de la clase mayoritaria: BIS 44.2 % contra 66.5 %; Energía 58.9 % contra 66.7 % | Tres pruebas prospectivas: Estado H3, H3-BIS-P y H3-E-P. Hasta entonces no se afirma, pero tampoco se cierra |
| **La forma distingue dominios** | Supera el azar en exactitud balanceada (55.6 % contra 11.1 %), no la base mayoritaria (50.7 % contra 60.5 %; en v7, 36.2 % contra 57.4 %) | Una sola métrica, fijada antes de una corrida nueva |
| **Fricción medida** | Nunca se ha medido; `φ` es un ordinal postulado | Hipótesis H-φm (§5) |
| **`b ⊥ Δ` según el disparador** | No concluyente en ACO (p = 0.101; dentro de dominio, p = 0.938); en npm la regla dejó un solo caso abrupto | Una regla de codificación con casos suficientes (§5) |

## 4. Retirado: lo que ya no se afirma

| Pieza | Motivo |
|---|---|
| **Fricción postulada `φ` → `b`** | Por caso ρ = −0.678, pero sin E3 cae a −0.116. Por dominio, −0.555 (p = 0.25). Con dominios nuevos preregistrados, −0.131 (p = 0.39). En v7, −0.275 (p = 0.16) |
| **Polo epidémico sin fricción** | Efecto de medir casos acumulados en el arranque: E3 pasa de +0.820 a +0.006 después |
| **`b ≥ 1` como régimen superlineal** | Error de selección por AIC de 22.6 % a 96.8 % |
| **El hub comercial vigente explica la divergencia** | A 20 años, p = 0.95; a 30 años, el resultado es contrario |
| **El hazard crece con la edad** | Solo aparece en cripto, confundido con el calendario |
| **El ritmo `d` identifica el dominio (H-bt2)** | 26.9 % contra 44.4 % con `b` |
| **ASI como predictor en cripto** | Paso 0 (2026-12-22): no supera a `1 − R²` |
| **Atracción de `b` hacia la razón áurea (H-φ)** | Refutada en cuatro rondas. Ojo con el símbolo: esta φ no es la fricción `φ` |

## 5. Hipótesis candidatas a preregistro

Ninguna está sellada. Son diseños por discutir.

**H-φm — la fricción medida se asocia con `b`.** Primera en la fila, por decisión del autor (2026-12-23). El borrador de preregistro va en un PR aparte.

- La identidad de §2.1 descarta el diseño obvio: con muchos pares por país, la fricción de un par no puede explicar `b` una vez descontado cuánto creció cada uno.
- El diseño viable usa **un hub por nodo** y compara nodos **del mismo hub**. BIS y Finanzas-mundo no sirven, porque ahí `R` es la cuota de una unidad contra el resto y no hay par.
- Para que cuente como relación, debe pesar la fricción **con el hub**, no la fricción general del país.

**`b ⊥ Δ` por tipo de disparador.** La literatura de choques endógenos y exógenos sugiere que la subida informaría la caída solo cuando el choque es endógeno. Esa traducción a la SNT es una inferencia nuestra. El obstáculo es la codificación: los dos intentos anteriores se quedaron sin casos o sin potencia.

**Por qué decae `b(t)`.** Comparar logística, reversión a la media y crecimiento subexponencial fuera de muestra. No usar «los nodos con `b` inicial más alto decaen más» como prueba: el puro ruido produce ese patrón por regresión a la media.

## 6. Lo que ya estaba dicho

| Idea | Referencia | Qué implica para la SNT |
|---|---|---|
| Crecimiento proporcional (Gibrat) | Sutton, 1997, *J. Economic Literature* 35(1):40–59 | Con tasas iguales, `log R` es una caminata aleatoria. Debe ser un modelo nulo explícito |
| Convergencia y clubes | Quah, 1996, *Economic Journal* 106:1045–1055 | Un solo coeficiente por par oculta la forma de la distribución |
| Ventaja acumulativa | Perc, 2014, [*J. R. Soc. Interface*](https://royalsocietypublishing.org/doi/10.1098/rsif.2014.0378) | «El rico se hace más rico» no es aporte propio |
| Zipf y ciudades | Gabaix, 1999, *Quarterly J. Economics* 114(3):739–767 | Explica el corte transversal, no el efecto de un decreto |
| Ciudad primada | Jefferson, 1939, *Geographical Review* 29:226–232 | Antecedente directo del dominio A |
| Centro y periferia | Prebisch, 1950, [CEPAL, E/CN.12/89/Rev.1](https://repositorio.cepal.org/items/9a00fa5b-ad04-4520-ae4c-e3adba791790) | Antecedente directo del par hub/nodo entre países |
| Crecimiento subexponencial | Viboud, Simonsen y Chowell, 2016, [*Epidemics*](https://arxiv.org/abs/1512.01389) | Describe acumulados epidémicos sin necesidad de fricción |
| Leyes de potencia | Clauset, Shalizi y Newman, 2009, *SIAM Review* 51(4):661–703 | Siempre comparar contra alternativas |
| Sesgo al log-linealizar | Santos Silva y Tenreyro, 2006, *Rev. Economics and Statistics* 88(4):641–658 | Reportar `b` también en niveles |
| Datos de composición | Aitchison, 1982, [*J. R. Stat. Soc. B* 44:139–160](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x) | Marco natural para los R-análogos (cuotas) |
| Choques endógenos y exógenos | Helmstetter y Sornette, 2003, *Physica A* 318:577 | Da una predicción para `b ⊥ Δ` |

**Sin fuente primaria verificada todavía:** Wallerstein, concentración de mercado y *winner-take-all*.

**Candidatos a aporte propio:** el mismo protocolo de medición aplicado a dominios muy distintos, la equivalencia `b ⊥ Δ` en dos cohortes independientes y el registro público de lo que falló.

## 7. Dominios nuevos

| Dominio | Qué aporta hoy | Qué falta |
|---|---|---|
| Energía (193 países) | Resultado negativo preregistrado | H3-E-P |
| Finanzas-BIS (206 contrapartes) | Resultado negativo retrospectivo | H3-BIS-P |
| Estado, Paraguay (372 entidades) | H1 y H2 exploratorias | H3, con el año 2026 completo |
| EFIPEM, México (31 estados) | 23 con convergencia leve, 8 con satelización leve | Sin hipótesis confirmatoria |
| Finanzas-mundo (143 países) | Descriptivo | Sin preregistro |
| Ueno (n = 1) | Ilustración | No generaliza |
| Medios y Salud | Sin análisis | Datos |

En Energía, BIS, Estado y Finanzas-mundo, `R` es un R-análogo: ahí `b < 0` puede salir por construcción y no se lee como «el nodo gana terreno».

## 8. Decisiones del autor

1. **Clasificación de §2 a §4:** aceptada el 2026-12-23.
2. **H3-E-P:** adendas 4 y 5 en un PR aparte, con 89 países y la definición de «datos de 2026».
3. **Primera hipótesis:** H-φm.
4. **Pendiente: ¿se acepta §2.1?** Cambia cómo se presenta la teoría: de «ley de la relación hub/nodo» a «marco de trayectorias con la relación como hipótesis abierta».

## 9. Fuentes internas

`reconstruction_real/claims.yaml` · [DOMINIOS](DOMINIOS.md) · [preregistro 2026-09-27](../reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md) · [npm](../reconstruction_real/audits/RESULTADOS_NPM_2026-10-02.md) · [conmensurabilidad](../reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md) · [b(t)](../reconstruction_real/preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md) · [Energía](../reconstruction_real/preregistro/ADENDA3_ENERGIA_RESULTADO_2026-12-14.md) · [ASI, Paso 0](../reconstruction_real/audits/RESULTADOS_ASI_PASO0_2026-12-22.md) · [H-φ](../reconstruction_real/snt_phi_hypothesis.md) · [aditividad en B](../reconstruction_real/audits/ADITIVIDAD_DOMINIO_B_2026-12-23.md) · [hub comercial](../reconstruction_real/audits/RECONSTRUCCION_DOMINIO_B_HUB_COMERCIO.md)
