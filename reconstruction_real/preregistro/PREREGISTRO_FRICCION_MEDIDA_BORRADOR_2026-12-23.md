# Preregistro (BORRADOR) — fricción medida y divergencia respecto al hub (H-φm)

**Fecha:** 2026-12-23 · **Estado: BORRADOR, SIN SELLAR.** No autoriza ninguna descarga ni cálculo. Se sella con DOI cuando el autor apruebe §9.

## 1. Pregunta

La fricción `φ` siempre fue un número postulado por dominio, y así quedó sin soporte. Aquí se mide: **¿los nodos con menos fricción frente a su hub se rezagan más respecto a él?**

**H-φm:** entre nodos del **mismo hub**, más fricción con el hub se asocia con un `b` menor (el hub se separa menos). Signo predicho: **ρ < 0**.

## 2. Por qué este diseño

- `b` de un par es la pendiente del hub menos la del nodo. Con muchos pares por país, la fricción del par no puede explicar nada que no sea ya un rasgo de cada país. Por eso se usa **un solo hub por nodo** y se compara **dentro de cada hub**: ahí la parte del hub es común y lo que varía es el nodo.
- Un país con mucha fricción suele tenerla con todos, y ser más pobre: los costos de comercio [bajan mucho con el ingreso](https://documents1.worldbank.org/curated/en/816351468338515230/pdf/wps6309.pdf). Por eso se controla la **fricción general** del nodo y su **brecha inicial**. Si solo pesa la fricción general, no hay evidencia de relación con el hub.

## 3. Datos

| Variable | Fuente | Ventana | ¿Visto? |
|---|---|---|---|
| Hub del nodo | COW Trade v4.0 (versionado) | Exportaciones 1995–2004 | Sí, solo la estructura (§6) |
| Fricción `t_ij` | [Base ESCAP–Banco Mundial](https://www.unescap.org/resources/escap-world-bank-trade-cost-database) | 1995–2004 | **No** |
| PIB per cápita PPA constante y población | Banco Mundial, WDI | 2000–2025 | **No**, pero ver abajo |

- **`t_ij`** resume todo lo que encarece comerciar con otro país frente a comerciar en casa. Sale de los flujos y la producción, así que es una medida indirecta. Promedia las dos direcciones: no dice de qué lado está la fricción.
- **No es una prueba ciega.** El proyecto ya usó Maddison hasta 2018, así que el crecimiento de muchos países es conocido a grandes rasgos. Lo nuevo es la fricción y su cruce con `b`.
- La fricción se mide **antes** de la ventana de `b`, para que el crecimiento posterior no la contamine.

## 4. Definiciones

- **Hub:** el mayor destino de las exportaciones del nodo, sumadas en 1995–2004.
- **Población:** nodos cuyo hub lo sea de **al menos 5 nodos**, con datos completos. Se excluye Bélgica como hub si el autor lo confirma (§9): reexporta mucho.
- **`F_hub`:** promedio de `ln t_ij` (total) entre nodo y hub, 1995–2004, con al menos 5 años de dato.
- **`F_general`:** promedio de lo mismo con los otros socios del nodo, sin el hub, con al menos 10 socios.
- **`b`:** pendiente MCO de `log(PIBpc_hub / PIBpc_nodo)` contra `log t`, 2005–2025, `t = año − 2004`, serie completa.
- **Controles:** brecha inicial (media de `log R` en 2000–2004), log de la población media 2000–2004 y `F_general`.

## 5. Análisis

- **Estadístico principal:** Spearman parcial entre `F_hub` y `b`. Rangos de todas las variables, residuos contra los controles y una indicadora por hub.
- **IC95:** bootstrap de nodos dentro de cada hub, 10 000 réplicas, semilla 20261223.
- **p:** permutación de los residuos de `F_hub` dentro de cada hub, 10 000 réplicas.

**Regla, en este orden:**

1. **Contraria:** todo el IC95 por encima de 0.
2. **Respaldada:** todo el IC95 por debajo de 0. Si además cabe en ±0.3, se reporta «respaldada, efecto pequeño».
3. **No respaldada (equivalencia):** el IC95 incluye el 0 y cabe entero en [−0.3, +0.3].
4. **No concluyente:** cualquier otro caso. **No permite retirar la hipótesis.**

El margen ±0.3 es el mismo que ya se usó en `b ⊥ Δ`.

**Control negativo:** repetir con la fricción frente a un socio que **no** es el hub, el de brecha inicial más parecida a la del hub. Si da lo mismo que el hub, «respaldada» se rebaja a «no específica del hub».

**Sensibilidades (no deciden):** sin Estados Unidos como hub; con bootstrap por región; con la distancia en lugar de `t_ij`; con pendiente contra el tiempo lineal; sin 2020–2021.

## 6. Potencia

Contado en COW, sin mirar `b`: 159 nodos con serie en Maddison y 30 hubs. Con el mínimo de 5 nodos quedan **130 nodos en 9 hubs** (Estados Unidos 45, Alemania 23, Francia 11, Italia 11, Japón 11, Bélgica 9, Reino Unido 8, Rusia 7, Brasil 5).

| Nodos efectivos | \|ρ\| detectable (80 %) | Probabilidad de concluir equivalencia si ρ = 0 |
|---|---|---|
| 118 (todos, menos controles) | 0.26 | 83 % |
| 83 (70 %) | 0.30 | 58 % |
| 59 (50 %) | 0.36 | 28 % |

Los países vecinos se parecen, así que el número efectivo será menor que 118. **La prueba solo ve efectos medianos o grandes**, y «no concluyente» es un resultado probable. Los datos faltantes de ESCAP pueden bajar más la muestra: si quedan menos de 80 nodos, no se corre.

## 7. Qué se concluiría

- **Respaldada y específica del hub:** primera evidencia de una relación hub–nodo en la SNT. Es asociación, no causa.
- **No respaldada:** la fricción medida se retira como explicación de `b` entre países. No dice nada de otros dominios.
- **No concluyente:** sigue abierta.

## 8. Orden de trabajo

1. El autor decide §9 y se cierra este texto.
2. Script con modos `estructura`, `congelar` y `probar`, y pruebas.
3. Descarga en la Kali. Antes de leer valores se registran SHA-256, licencia y cobertura.
4. Adenda con la población final, contando solo celdas.
5. Release en Zenodo con el preregistro y la adenda.
6. Una sola corrida, publicada salga lo que salga.

## 9. Decisiones del autor

1. **¿Se acepta que «no concluyente» no retira la hipótesis?** Propuesta: sí.
2. **¿Bélgica fuera como hub?** Propuesta: sí, por las reexportaciones. Quedarían 121 nodos en 8 hubs.
3. **¿Banco Mundial para el PIB?** Propuesta: sí, porque llega a 2025. Maddison 2020 termina en 2018 y ya está visto.
4. **Licencia de ESCAP:** su página no la indica. Hay que confirmarla antes de versionar el archivo. Si no permite redistribuir, solo se guardan el SHA-256 y los resultados.
