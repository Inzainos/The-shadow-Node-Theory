# Preregistro — dominio Estado (Paraguay, DNCP + MEF) — BORRADOR

**Fecha del borrador:** 2026-12-05 · **Estado:** borrador para decisión del autor. **No está sellado**: no vale como preregistro hasta que el autor cierre los puntos de §0 y se haga el commit con el contenido final. Contenido sellable = el commit que lo fije; después, solo adendas (append-only, como las demás de esta carpeta).

## 0. Decisiones del autor antes de sellar

1. **Qué datos ya se vieron (resuelto con `docs/estado-snt.md`, que ya está en el repo).** El análisis previo usó DNCP bulk 2010–2022 (parcial) y los releases 2025 y 2026, con la serie por entidad 2012–2025 (R-análogo, b, R² por entidad, concentración por año), y MEF PGN 2023–2026 (2026 con corte 2026-11-05, parcial y no comparable). **Toda la historia 2012–2025 ya se miró**, incluido el top-3 por año y b por entidad. Consecuencia: con los datos actuales **no existe un confirmatorio retrospectivo**. Lo único que sigue sin mirar es (a) el resto de 2026 y 2027 en adelante (prospectivo) y (b) quizá los archivos `slim/dncp_2023` y `slim/dncp_2024`, si no entraron en ese análisis. **Pregunta abierta para Muse:** ¿se usaron esos archivos en `estado-snt.md`? Si no, son historia sin mirar; si sí, no hay nada retrospectivo sin ver.
2. **Umbrales de §4:** los fijé por lógica del contraste, no desde los datos (aún no los miré en esta sesión). El autor puede cambiarlos antes de sellar; después no.
3. Conceptos fuera de alcance por falta de operacionalización (glosario §4–§5, §8): luz del autor, puente, hub distribuidor, disonancia, fractura, breach, switchover, semáforo y la sombra por fórmula (retirada). **Ninguno entra como evidencia aquí.** D-03 y D-04 siguen pendientes y este preregistro no los resuelve.

## 1. Datos y procedencia

- Fuente: DNCP (contrataciones abiertas, CC BY 4.0) y MEF (API de PGN y deuda; licencia con conflicto sin resolver, ver `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`). Uso actual: interno, sin redistribución.
- Años disponibles según el manifiesto: DNCP 2022, 2023, 2024, 2025, 2026 (2026 incompleto: año en curso); MEF 2023–2026.
- Verificación de entrada: cada script comprueba el SHA-256 de cada archivo contra el manifiesto antes de leerlo y **aborta** si no coincide. Cada resultado guarda los hashes de los archivos con que se calculó.
- Todo script escribe log (hora, archivo, filas leídas, filas descartadas y por qué).

## 2. Unidad de análisis

Entidad contratante (comprador público) y agregados. **Cero personas**, como en `estado-snt.md` §1. El valor es el monto **licitado** (primario) y, de contraste, el **adjudicado**.

## 3. Reparto de datos

| Rol | Datos |
|---|---|
| Ya vistos (solo exploratorio) | DNCP 2012–2025 y MEF 2023–2025, según `docs/estado-snt.md` |
| Confirmatorio **prospectivo** | 2026 completo (los releases cierran después del 31 dic; hoy hay corte 2026-11-05) y 2027 en adelante |
| Por aclarar | `slim/dncp_2023` y `slim/dncp_2024` (§0.1) |

Regla: nada de lo calculado sobre datos vistos se presenta como contraste. Un «hindcast» (entrenar con años tempranos y probar en años posteriores de la misma serie 2012–2025) se hace como exploratorio y se declara como tal, porque b ya se ajustó viendo la serie completa.

## 4. Hipótesis (confirmatorias solo sobre datos no vistos: §3)

Solo conceptos con estatus A en el glosario (hub como concentrador medido, R(t), b, bandas Roche como métrica).

**H1 — Estabilidad del núcleo.** *Estado: la concentración por año ya está descrita en `estado-snt.md`; sobre 2012–2025 es exploratoria. Confirmatoria solo con 2026 completo y 2027.* El orden de entidades por valor licitado se conserva entre años.
- Estadístico: τ de Kendall entre los rankings de entidades de años consecutivos, sobre las entidades presentes en ambos.
- Se **sostiene** si τ ≥ 0.70 en todos los pares de años confirmatorios y MSPBS, MOPC e IPS son las tres primeras en todos ellos. Se **falsa** si τ < 0.50 en cualquier par o si el top-3 cambia de composición en algún año completo.
- Intermedio (0.50 ≤ τ < 0.70): no concluyente, se reporta tal cual.

**H2 — Dilución municipal.** *Mismo estado que H1: vista en 2025; confirmatoria solo con 2026 completo y 2027.* El conjunto de municipalidades con serie suma una porción menor al 15 % del valor licitado anual (2025 midió 5.35 %).
- Se sostiene si la porción es < 15 % en cada año confirmatorio completo; se falsa si ≥ 15 % en alguno. Umbral amplio a propósito: busca descartar un cambio de régimen, no afinar la cifra.

**H3 — Prueba central de la teoría: el signo de b predice la dirección de R.** *Confirmatoria solo prospectiva.* Para cada entidad con serie suficiente, se **congela** el b estimado con 2012–2025 (los valores ya publicados en `estado-snt-valores.csv`, sellados con su SHA-256 antes de ver 2026 completo) y se contrasta con la dirección real de R en 2026 completo (y en 2027 cuando exista). El mismo contraste sobre 2012–2025 (entrenar temprano, probar tarde) es exploratorio.
- Estadístico: proporción de entidades en que el signo de b (entrenamiento) coincide con el signo del cambio de R (prueba); n y exclusiones declarados.
- **Línea base obligatoria** (lección del LOO: 50.7 % contra una base de 60.5 %): el predictor ingenuo «la dirección del último cambio se repite». La teoría solo aporta algo si supera a esa base **y** a los nulos AR(1) y de permutación de `PREREGISTRO_NULOS_AR1_ACO_2026-10-26.md`, con IC95 por bootstrap sobre entidades (no sobre observaciones).
- Se **sostiene** si el límite inferior del IC95 de la tasa de acierto de b supera la tasa de la base ingenua y el p contra el nulo AR(1) es < 0.05. Se **falsa** si el IC95 incluye la tasa de la base. No se corrige a favor de la teoría ningún umbral después de ver los datos.
- Salvedad que debe viajar con el resultado: R(t) está autocorrelacionada; el ajuste de b sobre series con tendencia puede acertar el signo por inercia. Por eso el nulo AR(1) es el criterio y no el 50 %.

## 5. Exploratorio (declarado, sin valor de contraste)

Concentración por niveles N0–N3, MEF contra DNCP, bandas Roche por entidad, proveedores. Se reportan como descripción. Cualquier hallazgo nuevo aquí es una hipótesis para un preregistro posterior, no un resultado.

## 6. Lo que se reporta pase lo que pase

Resultados de H1–H3 con n, exclusiones, IC y la base de comparación; los fallos con la misma prominencia que los aciertos; los hashes de entrada; el log. Si H3 no supera la base, el estudio lo dice en el resumen.

## 7. Qué cambia después de sellar

Nada de §4 (hipótesis, estadísticos, umbrales). Todo cambio = adenda con fecha, motivo y la hora, sin tocar el texto original.
