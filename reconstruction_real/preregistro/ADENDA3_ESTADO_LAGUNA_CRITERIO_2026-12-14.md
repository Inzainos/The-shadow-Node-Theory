# Adenda 3 al preregistro de Estado — Nota informativa: el caso «IC95 entero por debajo de la mejor línea base»

**Fecha:** 2026-12-14 · Append-only: no toca el preregistro ni las adendas 1–2. **No cambia ningún veredicto, umbral ni script.** Se escribe antes de que exista el resultado de H3 (datos de 2026 completos sin descargar). Motivo: decisión del Capitán del 2026-12-14 al sellar el preregistro del dominio Energía (`PREREGISTRO_ENERGIA_2026-12-14.md` §3), que cierra esta misma laguna en su propio texto.

## 1. La laguna

El criterio de H3 (preregistro §3) define **sostiene** (límite inferior del IC95 > mejor línea base y p(AR1) < 0.05) y **falsa** (el IC95 incluye la mejor línea base). Lo demás lo resuelve `estado_h3_prueba.veredicto` como **no concluyente**, que junta dos situaciones distintas:

- el IC95 queda por encima de la mejor línea base pero p(AR1) ≥ 0.05;
- el IC95 queda **entero por debajo** de la mejor línea base (el signo de b acierta menos que la base).

H3-BIS ya cayó en el segundo caso en su retro (adenda 6 del BIS: IC95 0.374–0.510 frente a 0.665).

## 2. Cómo se reportará

Si en H3 el límite superior del IC95 queda por debajo de la mejor línea base, el resumen y la adenda del resultado lo dirán con las palabras **«no concluyente — por debajo de la línea base»**, junto al veredicto de la regla. Es una etiqueta de reporte: la regla, los umbrales y el script no cambian.
