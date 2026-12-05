# Preregistro — dominio Estado (Paraguay, DNCP + MEF) — BORRADOR

**Fecha del borrador:** 2026-12-05 · **Estado:** borrador para decisión del autor. **No está sellado**: no vale como preregistro hasta que el autor cierre los puntos de §0 y se haga el commit con el contenido final. Contenido sellable = el commit que lo fije; después, solo adendas (append-only, como las demás de esta carpeta).

## 0. Decisiones del autor antes de sellar

1. **¿Qué años y qué análisis ya se vieron?** El análisis previo de Estado (R-análogo por entidad, 242 ajustadas, hubs N0–N3 con el licitado 2025, bandas Roche; documento `estado-snt.md`, que está en Drive y no en este repo) ya miró datos. Un preregistro solo es ciego sobre lo que **no** se miró. Hace falta que Muse diga por escrito qué años de DNCP y de MEF entraron en ese análisis. Mientras no se sepa, §3 usa un reparto provisional (marcado) y todo lo que toque datos ya vistos se declara **exploratorio**, no confirmatorio.
2. **Umbrales de §4:** los fijé por lógica del contraste, no desde los datos (aún no los miré en esta sesión). El autor puede cambiarlos antes de sellar; después no.
3. Conceptos fuera de alcance por falta de operacionalización (glosario §4–§5, §8): luz del autor, puente, hub distribuidor, disonancia, fractura, breach, switchover, semáforo y la sombra por fórmula (retirada). **Ninguno entra como evidencia aquí.** D-03 y D-04 siguen pendientes y este preregistro no los resuelve.

## 1. Datos y procedencia

- Fuente: DNCP (contrataciones abiertas, CC BY 4.0) y MEF (API de PGN y deuda; licencia con conflicto sin resolver, ver `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`). Uso actual: interno, sin redistribución.
- Años disponibles según el manifiesto: DNCP 2022, 2023, 2024, 2025, 2026 (2026 incompleto: año en curso); MEF 2023–2026.
- Verificación de entrada: cada script comprueba el SHA-256 de cada archivo contra el manifiesto antes de leerlo y **aborta** si no coincide. Cada resultado guarda los hashes de los archivos con que se calculó.
- Todo script escribe log (hora, archivo, filas leídas, filas descartadas y por qué).

## 2. Unidad de análisis

Entidad contratante (comprador público) y agregados. **Cero personas**, como en `estado-snt.md` §1. El valor es el monto **licitado** (primario) y, de contraste, el **adjudicado**.

## 3. Reparto de datos (PROVISIONAL, ver §0.1)

| Rol | Datos |
|---|---|
| Ya vistos (exploratorio) | Los años que Muse declare en §0.1 (se presume 2025 y la serie larga usada para R-análogo) |
| Confirmatorio | Los años **no vistos**; si 2022–2024 no se miraron, son el confirmatorio hacia atrás; 2026 parcial solo para comparar porciones, nunca para totales anuales |

Regla: nada de lo calculado sobre datos vistos se presenta como contraste.

## 4. Hipótesis confirmatorias

Solo conceptos con estatus A en el glosario (hub como concentrador medido, R(t), b, bandas Roche como métrica).

**H1 — Estabilidad del núcleo (replicación de lo medido).** El orden de entidades por valor licitado se conserva entre años.
- Estadístico: τ de Kendall entre los rankings de entidades de años consecutivos, sobre las entidades presentes en ambos.
- Se **sostiene** si τ ≥ 0.70 en todos los pares de años confirmatorios y MSPBS, MOPC e IPS son las tres primeras en todos ellos. Se **falsa** si τ < 0.50 en cualquier par o si el top-3 cambia de composición en algún año completo.
- Intermedio (0.50 ≤ τ < 0.70): no concluyente, se reporta tal cual.

**H2 — Dilución municipal (replicación).** El conjunto de municipalidades con serie suma una porción menor al 15 % del valor licitado anual (2025 midió 5.35 %).
- Se sostiene si la porción es < 15 % en cada año confirmatorio completo; se falsa si ≥ 15 % en alguno. Umbral amplio a propósito: busca descartar un cambio de régimen, no afinar la cifra.

**H3 — Prueba central de la teoría: el signo de b predice la dirección de R.** Para cada entidad con serie suficiente, se estima b de R(t) = a·t^b con la **ventana de entrenamiento** (años hasta el corte T) y se contrasta con la dirección real de R en la **ventana de prueba** (años posteriores a T).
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
