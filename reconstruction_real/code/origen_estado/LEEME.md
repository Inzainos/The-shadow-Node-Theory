# Scripts de origen del análisis de Estado (Paraguay)

Scripts de Muse tal como se usaron, **sin modificar** (su SHA-256 forma parte de la trazabilidad del preregistro de Estado; por eso están fuera del lint, ver `.flake8`).

| Archivo | Bytes | SHA-256 | Qué produjo |
|---|---|---|---|
| `aplicar_snt_estado.py` | 25598 | `5ec1184169f73c89b2c44ebe1ef4c0520f48260f65d85f6b43516a51a0b5287b` | `docs/estado-snt-valores.csv` (los b congelados del preregistro) y `estado-snt-verificacion.json`. SHA-256 verificado aquí contra el que Muse había reportado el 2026-11-07. |
| `construir_tablas.py` | — | `94b81f2526aa1ed393473b619ddda9210a37dd959790d214687a65eb9bd49fe7` | Las dos tablas de `reconstruction_real/data/estado_paraguay/` y su verificación. Replica §1 de `aplicar_snt_estado.py`. |

Verificación de la construcción de tablas: `reconstruction_real/data/estado_paraguay/verificacion_tablas_2026-12-05.json` (SHA-256 `30cb5a02bfd6548ca045b8f0830d69750a350453fe20eb504496cfb5f641a546`): totales anuales de licitado y conteos de procesos de 2012 a 2026 coinciden con `docs/estado-snt.md`, y no hay diferencias contra los valores congelados.

## Cómo leerlos

- **No corren en este repo tal cual.** Tienen rutas absolutas de la máquina de Muse (`/home/hatch/workspace/snt-taxonomia/...`) y leen los CSV slim de DNCP (`dncp_2022/records.csv`, `dncp_2025/main.csv`, `dncp_2026/main.csv`, más `awards.csv` y la API del MEF), que no están en el repo (SHA-256 en `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`). Para reproducir: ajustar las rutas en una copia, no en estos archivos.
- **Vocabulario retirado.** El docstring y algunas columnas de `aplicar_snt_estado.py` usan términos que el glosario (`docs/GLOSARIO_SNT.md`) clasifica como B o retira: «luz» (renombrada a «costo de visibilidad» cuando es de dominio), «sombra» por señales (fórmula retirada), «puente», «hub» de Elán. Las columnas `senales_sombra_*` de `estado-snt-valores.csv` salen de esa fórmula retirada. **El preregistro de Estado no usa nada de eso**: H3 solo usa el signo de `b_R_licitado`, `b_R_n`, `R_ultimo_anio` y `R_ultimo`.
- El script reporta ventana de ajuste 2012–2025 con origen t = año − 2011, y 2026 como observación parcial fuera del ajuste.
