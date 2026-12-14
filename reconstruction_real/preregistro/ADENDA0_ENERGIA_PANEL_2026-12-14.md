# Adenda 0 al preregistro del dominio Energía — panel y ventana de ajuste

**Fecha:** 2026-12-14 · **Corrige:** §3 («Construcción de R», «Congelamiento») de `PREREGISTRO_ENERGIA_2026-12-14.md` (sellado en el commit `17eec4b`). Append-only: el texto sellado no se toca. Se escribe **antes de la adenda 1** y antes de leer cualquier valor de `electricity_generation_twh`. Decisión del Capitán del 2026-12-14 (opción B).

## 1. Motivo

El panel constante sellado (países con celda no vacía de `electricity_generation_twh` en **todos** los años 1980–2024) tiene **1 país** (GBR). El análisis principal no se puede evaluar así.

Disponibilidad de la variable en `owid_energy.csv` (SHA-256 `9d8efc4a…6de`), países con código ISO 3166-1 alfa-3:

| Años | Países con celda no vacía |
|---|---|
| 1980–1984 | 1 |
| 1985–1989 | 76 |
| 1990–1999 | 81 |
| 2000–2023 | 211 a 213 |
| 2024 | 196 |

Panel completo hasta 2024: desde 1980, 1 país; desde 1985, 75; desde 2000, 193. Paraguay tiene dato desde 2000.

## 2. Con qué se decidió

**Solo con la disponibilidad de celdas (vacía o no), como permite el §1(a)** del preregistro: el script `energia_h3e_prueba.py` en modo `estructura` y un conteo de disponibilidad por año, sin convertir ninguna celda a número. No se ha leído ningún valor de generación eléctrica de ningún año (fuera de la fila Paraguay 2025, ya declarada en §1).

## 3. Qué cambia

- **Análisis PRINCIPAL — panel constante 2000–2024.** P = países con celda no vacía en todos los años 2000–2024 (**193 países, Paraguay incluido**; la lista exacta la fija la adenda 1). T_P(t) = Σ_{c∈P} X_c(t); R_c(t) = X_c(t) / (T_P(t) − X_c(t)), solo para t ≥ 2000. Ajuste log-log con **2000–2019**, **t = año − 1999** (2000 → t = 1), n ≥ 10.
- **Sensibilidad — panel constante 1985–2024.** P₈₅ = países con celda no vacía en todos los años 1985–2024 (**75 países**). Mismo R con T_P₈₅, solo para t ≥ 1985. Ajuste con 1985–2019, **t = año − 1984**, n ≥ 10. **Salvedad declarada:** OWID compila esta variable de varias fuentes (Energy Institute y Ember, entre otras); puede haber una unión de fuentes en el año 2000, dentro de esta ventana de ajuste, que afecte a cada país de forma distinta. No se ha verificado (exige leer valores).
- **Sensibilidad — total con entradas: misma ventana que el principal.** T(t) = suma de X_c sobre todos los países con dato en t, para t ≥ 2000; ajuste 2000–2019, t = año − 1999.
- **Sin cambios:** variable, ventana de prueba 2019→2024, dirección observada, población (b congelado y R > 0 en 2019 y 2024), estadístico, líneas base (la persistencia sigue siendo la dirección de R₂₀₁₉ − R₂₀₁₄; el nulo AR(1) sigue con cinco pasos y sus parámetros salen de la serie de la ventana de ajuste de cada análisis), IC95, semilla 20261210, criterio con la etiqueta «no concluyente — por debajo de la línea base», sensibilidades «sin top-5 de 2019» y «ponderada por X_c(2019)» (ambas sobre el análisis principal) y el orden de trabajo (adenda 1 → adenda 2 → una corrida → resultado).
- **Consecuencia para H3-E-P (§4), que dice «mismo panel y misma regla»:** su ajuste pasa a ser 2000–2025 sobre el panel principal, con t = año − 1999. Nada más de §4 cambia.
- **Consecuencia para §1(b):** la adenda 2 lee valores de 1985–2019 (no 1980–2019); 1980–1984 solo tienen dato de GBR y no entran en ningún análisis.

## 4. Corrección del sesgo declarado en §3

El §3 sellado dice que el panel constante «excluye los nacidos o reconfigurados después de 1991 (ex URSS, ex Yugoslavia, ex Checoslovaquia y otros)». **Es incorrecto para estos datos:** el panel 1985–2024 sí incluye RUS, KAZ, BLR, UZB, AZE, TKM, EST, LTU, LVA, CZE y SVK, con datos desde 1985 (series retroproyectadas por la fuente para años anteriores a su independencia). El panel principal 2000–2024 incluye a casi todos los países con dato en 2000–2023; quedan fuera los que no tienen dato en algún año de 2000–2024, en particular los 17 sin dato en 2024 (entre ellos Ucrania). El resultado principal se refiere a esa población.

Otros hechos de estructura, para que viajen con el resultado: las 40 etiquetas sin `iso_code` (agregados regionales, de ingreso, de organizaciones y de fuente, y entidades históricas: URSS, Yugoslavia, Checoslovaquia, Serbia y Montenegro, Alemania Oriental y Occidental) se excluyen por la regla de códigos; **Kosovo** viene sin `iso_code` y queda excluido por la misma regla.
