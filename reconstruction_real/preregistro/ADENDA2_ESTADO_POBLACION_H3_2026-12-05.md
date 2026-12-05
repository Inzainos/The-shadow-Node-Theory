# Adenda 2 al preregistro de Estado — población y manejo de ausentes en H3

**Fecha:** 2026-12-05 · **Precisa:** adenda 1 §1–§2. No toca el texto anterior (append-only). Se fija antes de descargar 2026 completo y sin usar `R_2026_parcial` para nada.

## 1. El filtro de las 242 (según Muse, que lo recomputó)

Las 242 entidades «ajustadas» de `estado-snt.md` son las que tienen `b_R_licitado` y `b_R_n ≥ 8`; reproducen b mediana −1.052, b media −0.686, R² mediana 0.416 y la clasificación 205 con b < 0, 16 en deriva y 21 con b ≥ 1. Las 317 con b incluyen 75 con n de 5 a 7 años; 55 entidades no tienen ajuste. Yo comprobé sobre el CSV que 242 entidades cumplen `b_R_n ≥ 8` y que 205 de ellas tienen b < 0.

## 2. Población primaria de H3

Entidades con `b_R_licitado`, `b_R_n ≥ 8` y `R_ultimo_anio = 2025`: **232** (195 con b < 0, 84.1 %). **La línea base de clase mayoritaria (i) de H3 pasa a ser 84.1 %** para esta población (con la población de la adenda 1 era 77.0 %). Se elige `n ≥ 8` porque es el conjunto con el que se documentó el análisis previo y porque los ajustes con 5–7 puntos son débiles; la elección está hecha sin ningún dato de 2026 completo.

**Sensibilidad (no cuenta para el criterio):** las 299 de la adenda 1 (con b y `R_ultimo_anio = 2025`).

## 3. Qué entra con R de 2026 «calculable»

No depende del parcial. Una entidad entra si aparece como comprador (buyer) en el release de 2026 completo con al menos un tender, y su R₂₀₂₆ se calcula con la misma regla de `estado-snt.md` (licitado complete/active en PYG; si todos sus tenders quedan fuera por estado o moneda, R₂₀₂₆ = 0 y la entidad entra).

**Ausentes del release 2026.** Muse observa que, en el corte parcial del 2026-11-05, 29 de las 299 (todas municipalidades chicas) no traen licitado y su campo `R_2026_parcial` viene vacío; eso no equivale a cero. Regla: una entidad sin ningún tender en el release 2026 completo **se excluye** del análisis primario y se lista; en la sensibilidad se cuenta con R₂₀₂₆ = 0 (dirección: baja). Se reporta cuántas se excluyeron en cada caso, porque excluirlas favorece o perjudica según la clase.

## 4. Lo que no cambia

Estadístico, líneas base (i)–(iii), criterio, IC95 por bootstrap sobre entidades, prohibición de usar `R_2026_parcial` como contraste, y el requisito de que esta adenda sea anterior a bajar 2026 completo.
