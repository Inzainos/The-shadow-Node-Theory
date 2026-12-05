# Adenda 1 al preregistro de Estado — congelamiento de los b y alcance de lo visto

**Fecha:** 2026-12-05 · **Responde a:** §3 («Congelamiento») y §1 («pregunta abierta») de `PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md`. El texto original no se toca (append-only).

## 1. Archivo congelado

- Archivo: `docs/estado-snt-valores.csv` (de Muse; sale de `aplicar_snt_estado.py`).
- SHA-256 (versión del repo, saltos de línea LF): `cdb17b393e3a2c87b6c5206a7a5875a6eba764e25033058efea77ab2aa633f90`. La copia original de Drive (CRLF) tiene `eb5dbe2fb1ce7664dbf5bff78dcfdd5476d182eeb6e5dde0a05c5278032b7a6c`; según Muse los valores son idénticos y solo cambia el salto de línea (el SHA de Drive es dato de Muse, no lo recalculé).
- 372 entidades; 317 con `b_R_licitado`; de esas, 244 tienen b < 0 y 73 tienen b > 0. **Clase mayoritaria: 244/317 = 77.0 %** (la base (i) de H3 vale, para esa población, 77 %).
- **Discrepancia por aclarar:** `docs/taxonomia-llenada.md` y `estado-snt.md` hablan de 242 entidades ajustadas; el CSV trae 317 con b. Muse debe decir qué filtro separa a las 242 (probablemente n mínimo o ajuste válido). Hasta entonces la población de H3 se define como se indica en §2, sin ese filtro.

## 2. Población y resultado de H3 (precisión)

- **Entran** las entidades con `b_R_licitado` no vacío, con `R_ultimo_anio = 2025` (299 de las 317 con b) y con R de 2026 calculable con el release de 2026 completo. Las demás se listan con su motivo.
- Dirección observada = signo de (R₂₀₂₆ − R₂₀₂₅). El valor R₂₀₂₅ es `R_ultimo`; el de 2026 se recalcula con la misma construcción.
- La base (ii) de persistencia necesita R₂₀₂₄; se calcula con el mismo script desde los datos ya vistos y se guarda su salida con hash antes de abrir 2026.

## 3. Lo ya visto en 2026

El CSV trae `R_2026_parcial` (corte 2026-11-05, 302 entidades). **Está visto y no se usa como contraste.** Tampoco se corre ningún acierto de b contra ese parcial antes de tener 2026 completo.

## 4. Respuesta a la pregunta de §1 (según Muse)

`aplicar_snt_estado.py` lee tenders solo de `dncp_2022/records.csv`, `dncp_2025/main.csv` y `dncp_2026/main.csv`; `slim/dncp_2023` y `slim/dncp_2024` no tienen esos archivos. Aun así, el licitado de 2023 (Gs 10.74 billones) y 2024 (Gs 17.04 billones) sale de los releases 2025/2026 agrupados por año de publicación, y el CSV incluye `b_R_sin_2023_2024`. Los `awards.csv` de 2023 y 2024 se leyeron solo para el total del sistema. **Conclusión: 2023 y 2024 ya están vistos para H1 y H3; no hay contraste retrospectivo sin ver.** Lo único nunca calculado es la cuota municipal por año (solo 2025: 5.35 %); H2 sigue siendo exploratoria sobre datos ya vistos.

## 5. Sellado

Este texto, con los hashes de §1, queda fechado por su commit. H3 es confirmatoria desde este commit, siempre que ese commit sea anterior a descargar 2026 completo (hoy solo hay el corte parcial).
