# Adenda 6 — Nota informativa: el caso «IC95 entero por debajo de la mejor línea base»

**Fecha:** 2026-12-14 · Append-only: no modifica el preregistro ni las adendas 1–5. **No cambia ningún veredicto, umbral ni script.** Motivo: decisión del Capitán del 2026-12-14 al sellar el preregistro del dominio Energía (`PREREGISTRO_ENERGIA_2026-12-14.md` §3), que cierra esta misma laguna en su propio texto.

## 1. La laguna

El criterio de H3-BIS (preregistro §3) tiene tres salidas: **sostiene** (límite inferior del IC95 > mejor línea base y p(AR1) < 0,05), **falsa** (el IC95 incluye la mejor línea base) y **no concluyente** (lo demás). La salida «no concluyente» junta dos situaciones distintas:

- el IC95 queda por encima de la mejor línea base pero p(AR1) ≥ 0,05 (el signo de b podría ganar, sin evidencia suficiente);
- el IC95 queda **entero por debajo** de la mejor línea base (el signo de b acierta menos que la base).

`estado_h3_prueba.veredicto`, que usa `bis_h3_prueba.py`, aplica la regla tal como está escrita y devuelve «no concluyente» en ambos casos.

## 2. El retro de H3-BIS ya cae en el segundo caso

Del resultado retro (adenda 3), sin recalcular nada. Cifras verificadas el 2026-12-14 contra `reconstruction_real/data/bis_finanzas/resultado_retro_2026-12-08_resultado.json` (SHA-256 `ba714d9c7e53cd3f92870504f2768fc3fe8e96d54d7eaa3f1ce9312800a9dcaa`), redondeadas a tres decimales; la mejor línea base es la mayor de (i) y (ii) en cada población:

| Población | IC95 exactitud | Mejor línea base | ¿IC95 entero por debajo? |
|---|---|---|---|
| Primaria | 0.374–0.510 | 0.665 (mayoría) | sí |
| Sin top5 | 0.373–0.512 | 0.677 (mayoría) | sí |
| Declarantes constantes | 0.395–0.532 | 0.678 (mayoría) | sí |
| Sin filas break | 0.374–0.510 | 0.694 (mayoría) | sí |

La adenda 3 (punto 2) ya lo explicó en prosa. Esta adenda solo le da nombre: el veredicto registrado sigue siendo **no concluyente**, y se lee como **«no concluyente — por debajo de la línea base»**.

## 3. Para H3-BIS-P

Cuando se reporte H3-BIS-P, si el límite superior del IC95 queda por debajo de la mejor línea base, el resumen y la adenda del resultado lo dirán con las palabras «no concluyente — por debajo de la línea base», junto al veredicto de la regla. Es una etiqueta de reporte: la regla, los umbrales y el script no cambian.
