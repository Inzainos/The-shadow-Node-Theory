# Preregistro — dominio Estado (Paraguay, DNCP + MEF)

**Fecha:** 2026-12-05 · **Autor de la decisión:** el autor (H1/H2 exploratorias; H3 única confirmatoria, congelada 2012–2025, contraste con 2026) · **Sellado:** el commit git que fija este texto (fecha verificable por terceros). Después, solo adendas (append-only, como las demás de esta carpeta). El sellado externo (Zenodo) queda pendiente.

## 1. Qué datos ya se vieron

`docs/estado-snt.md` documenta el análisis previo: DNCP bulk 2010–2022 (parcial) y releases 2025 y 2026, con la serie por entidad 2012–2025 (R-análogo, b, R² por entidad, concentración por año); MEF PGN 2023–2026 (2026 con corte 2026-11-05, parcial y no comparable). **Toda la historia 2012–2025 está vista.** Por eso ninguna prueba sobre esos años cuenta como contraste.

Pregunta abierta, que no cambia este preregistro: si `slim/dncp_2023` y `slim/dncp_2024` no entraron en ese análisis, son historia sin mirar y se podrá hacer con ellas un contraste retrospectivo adicional, **solo por adenda y antes de calcularlo**.

## 2. Datos y verificación

- Fuente: DNCP (CC BY 4.0) y MEF (licencia con conflicto sin resolver; uso interno, sin redistribución; ver `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`).
- Cada script comprueba el SHA-256 de cada archivo de entrada contra el manifiesto y aborta si no coincide; guarda esos hashes junto a cada resultado y escribe log (hora, archivo, filas leídas, filas descartadas y por qué).
- Unidad: entidad contratante (comprador público); cero personas. Valor: licitado (primario), adjudicado de contraste; solo PYG.

## 3. Hipótesis confirmatoria única — H3

**Enunciado.** El signo de b del ajuste R(t) = a·t^b, congelado con la serie 2012–2025, predice la dirección del cambio de R en 2026.

**Congelamiento (antes de ver 2026 completo).** Los b por entidad son los de `estado-snt-valores.csv` tal como salieron del análisis previo. Una **adenda 1** registra el SHA-256 de ese archivo y su número de entidades y se fecha antes de descargar nada de 2026 completo. Si el archivo no se registra antes, H3 no es confirmatoria.

**Datos de prueba.** DNCP 2026 completo. Hoy hay corte 2026-11-05 (parcial, no comparable). Se toma el release de 2026 después del 2027-01-31 y se registra la fecha de corte. Si no está disponible el 2027-03-31, adenda. El mismo contraste se repite con 2027 cuando exista, como réplica.

**Resultado por entidad.** Dirección observada = signo de (R₂₀₂₆ − R₂₀₂₅), con la misma construcción de R (licitado de la entidad / licitado del resto) que `estado-snt.md`. Entran las entidades con b congelado y valor de R en ambos años; las excluidas se listan con el motivo.

**Estadístico.** Tasa de acierto del signo de b y también la acierto balanceado (promedio de aciertos por clase), porque en 2012–2025 la mayoría de las entidades ajustadas tuvo b < 0 (205 de 242) y un predictor de clase mayoritaria ya acierta mucho.

**Líneas base obligatorias (lección del LOO: 50.7 % contra base 60.5 %).**
- (i) Clase mayoritaria (todas las entidades «R baja»).
- (ii) Persistencia: la dirección del último cambio (R₂₀₂₅ − R₂₀₂₄) se repite.
- (iii) Nulos AR(1) y de permutación de `PREREGISTRO_NULOS_AR1_ACO_2026-10-26.md`.
- IC95 por bootstrap sobre entidades, no sobre observaciones.

**Criterio.** Se **sostiene** si el límite inferior del IC95 de la tasa de acierto de b supera la mejor de las líneas base (i) y (ii) y el p contra el nulo AR(1) es < 0.05. Se **falsa** si el IC95 incluye la mejor línea base. Un acierto por encima del 50 % que no supere las bases no cuenta a favor de la teoría. No se ajusta ningún umbral después de ver los datos.

**Salvedad que viaja con el resultado.** R(t) está autocorrelacionada: un b con tendencia puede acertar el signo por inercia. Por eso el criterio son las líneas base y el nulo, no el 50 %.

## 4. Exploratorio (declarado, sin valor de contraste)

- **H1 — Estabilidad del núcleo.** Orden de entidades por valor licitado entre años (τ de Kendall; top-3 MSPBS, MOPC, IPS). Ya descrita en `estado-snt.md`.
- **H2 — Dilución municipal.** Porción del licitado de las municipalidades con serie (2025: 5.35 %). Ya vista en 2025.
- Hindcast de H3 sobre 2012–2025 (entrenar con los primeros años y probar en los últimos), niveles N0–N3, MEF contra DNCP, bandas Roche por entidad, proveedores.

Cualquier hallazgo nuevo aquí es una hipótesis para un preregistro posterior, no un resultado. H1 y H2 pasarían a confirmatorias solo con una adenda que fije criterios antes de mirar 2026.

## 5. Fuera de alcance

Luz del autor, puente, hub distribuidor, disonancia, fractura, breach, switchover, semáforo y la sombra por fórmula (retirada): sin operacionalización (glosario §4–§5, §8; D-03 y D-04 pendientes). No entran como evidencia.

## 6. Lo que se reporta pase lo que pase

Resultado de H3 con n, exclusiones, IC y las tres líneas base; los fallos con la misma prominencia que los aciertos; los hashes de entrada; el log. Si H3 no supera las bases, el estudio lo dice en el resumen.

## 7. Qué cambia después de sellar

Nada de §3 (hipótesis, estadístico, líneas base, criterio). Todo cambio = adenda con fecha y motivo, sin tocar el texto original.
