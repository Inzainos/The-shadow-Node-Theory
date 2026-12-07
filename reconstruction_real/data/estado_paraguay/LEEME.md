# Tablas derivadas de Estado (Paraguay)

Tablas de 2026-12-05, construidas por Muse con la regla de `docs/estado-snt.md` a partir de DNCP (contrataciones abiertas; licencia CC BY 4.0, Resolución Administrativa 3549/2015). **Fuente: Dirección Nacional de Contrataciones Públicas (DNCP), Paraguay.** Son tablas derivadas (agregados por entidad y año), no los datos crudos.

| Archivo | Columnas | Filas | SHA-256 |
|---|---|---|---|
| `estado_series_R_2012_2026.csv` | `entidad_id,anio,R` | 3513 | `0ef1384206c272c6ff096c23fbfe67e044ea5c572d11be4186ae77951c7ee0c2` |
| `estado_licitado_por_entidad_anio.csv` | `entidad_id,entidad_nombre,tipo_entidad,anio,licitado_Gs` | 3513 | `49d26f031ff11eec0c1be978878a19bf7ede0470d80d1b8badd53ad32f779bff` |

- Unidad: entidad contratante (instituciones públicas); no hay personas.
- **2026 es un corte parcial** (ene–ago; corte 2026-11-05). No es comparable con años completos y **no se usa como contraste de H3** (adenda 2 del preregistro). Al llegar el release de 2026 completo (después del 31 de enero de 2027), las tablas se reconstruyen con el mismo método y este archivo se actualiza por adenda, sin sobrescribir las versiones selladas.
- Entradas de estos scripts: `reconstruction_real/code/estado_h3_prueba.py` (`--series`) y `reconstruction_real/code/estado_exploratorio_h1_h2.py` (`--licitado`).
- Reconstrucción de la fuente: ver `NOTA_TABLAS_ESTADO_2026-12-05.md` de Muse (fuentes y SHA-256 de los CSV slim en `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`).
