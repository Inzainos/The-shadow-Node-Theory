# Finanzas-mundo: productos de origen recuperados y verificados (2026-12-07)

**Qué cierra:** `docs/ueno-2026-11-07/finanzas-mundo-snt.md` cita cuatro productos que no estaban en el espacio de trabajo local. Muse los encontró en Drive (carpeta SNT, subidos el 2026-11-22), los bajó y corrió el script. Claude recalculó aquí los SHA-256 de los archivos recibidos y coinciden con los reportados.

## Los cuatro archivos

| Archivo | Bytes | SHA-256 | Estado |
|---|---|---|---|
| `aplicar_snt_finanzas_mundo.py` | 10527 | `d63c5ea52a81d5d862e86ac3a6f16995559b9bf441ead7c82fcd4665a46db417` | Byte a byte con Drive. En el repo: `reconstruction_real/code/origen_finanzas/` (sin modificar; rutas fijas a `/home/hatch/...`). |
| `finanzas-mundo-snt-valores.csv` | 23409 | `7b8d843d0ba96b215b1f0e626cb81f66f9b516428bbb8fdf4eb26879f897e18b` | Byte a byte con Drive; **regenerado por el script, idéntico (`cmp`)**. En el repo: `reconstruction_real/data/finanzas_mundo/`. |
| `banco-mundial-decaimiento-paises.md` | 25576 | `67844a086d14887ec1eca2f74751c6fb53085e2d507bdc8448f82ce8ca75210d` | Byte a byte con Drive. Solo se registra el hash (no se sube al repo). |
| `finanzas-mundo-snt-verificacion.json` | 24996 | `45fee9bc89e498560fe280f42184ee10e7b573493ac0268f79c4bcf009512f97` | Copia recibida el 2026-12-08 (24 996 B, el tamaño que daba Drive); SHA-256 recalculado aquí y coincide con el que Muse reportó. Copiada sin edición a `reconstruction_real/data/finanzas_mundo/`. Declara b_deriva 42/42 y `b_R_recomputado` 143/143; este registro no re-corrió esa recomputación, solo fija los bytes. Usa vocabulario retirado (luz, hub): es un artefacto de verificación, no evidencia con esas lecturas. |

Entradas de la corrida (coinciden con `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`): `banco-mundial-finanzas-limpio.csv` (2800477 B, `6d7e350c…dd6720`) y `banco-mundial-decaimiento-metricas.csv` (101133 B, `cb870ebf…3feb9`).

## Reproducibilidad

Muse corrió una copia del script con solo las rutas de salida redirigidas: **b_deriva 42 OK / 0 fallas; CSV de valores idéntico byte a byte; 143 países; clasificación 81 / 58 / 4; cruces de alerta 66 y de crisis 25**, como declara el documento. El JSON de Drive tiene dos bloques (`b_R_recomputado`, `niveles_hub_criterio`) que el script no produce: vienen de la verificación independiente del 2026-11-10 (C-02, C-03).

## Discrepancia sin resolver: el original del documento

`finanzas-mundo-snt.md` existe en **tres** versiones y ninguna es el original declarado (`b10a8989…56a978`, no encontrado):

| Versión | Bytes | SHA-256 |
|---|---|---|
| Copia de registro (este repo, `docs/ueno-2026-11-07/`) | 35430 | `168e504801f4116817a99b6666460cc4ee129a5c13d01badc60e0932a7dc27cb` |
| Drive, carpeta SNT | 37516 | `a4b9b158b18cf32a65d0fae76ab4969437200570832af632df241ca069ab984e` |
| Original declarado 2026-11-07 | — | `b10a89897c1f09b1f1b97c203f9bc49d27c2d4c817569d8dbd8f758dab56a978` (no encontrado) |

La copia de registro y la de Drive difieren en contenido, no solo en espacios. **No se puede afirmar que la copia de registro conserve el cuerpo del original.** Las cifras del documento sí son reproducibles desde el script y los CSV (arriba); lo que no es verificable es qué texto escribió el autor el 2026-11-07. Para un preregistro, lo que cuenta es la reproducibilidad de las cifras.

## Reglas de uso

- Todo Finanzas-mundo es **visto** (análisis descriptivo, Banco Mundial 1960–2024, R-análogo con ventana 2010–2024). Un contraste nuevo sobre esos datos debe declararlo.
- El script usa el vocabulario retirado (luz, sombra, puente, hub): no entra como evidencia con esas lecturas. Las cifras no cambian.
- BIS (para el siguiente preregistro): visto solo `bis-resumen.md` (claims totales 2000-Q1 9,99 → 2024-Q4 40,79 → 2026-Q2 49,47 billones USD; top acreedores 2024-Q4 GBR 5,60, FRA 5,04, JPN 4,67, DEU 3,85, USA 3,58; top deudores USA 7,65, GBR 6,26, FRA 2,31, CYM 2,01, DEU 1,92; ratio mediana 0,987 sobre n=2841 pares) y la ausencia de detalle bilateral en 17 declarantes. El contenido valor por valor de las matrices LBS/CBS está **sin ver**.

## Nota 2026-12-10

El autor indica que el original declarado no está en Drive. Una búsqueda por título en Drive devuelve una sola copia de `finanzas-mundo-snt.md` (37 516 B), que es la versión «Drive» de la tabla de arriba. **Actualización posterior, mismo día:** la discrepancia sí se resolvió. El cuerpo de las copias de registro del 2026-11-09, sin su cabecera de 8 líneas, produce exactamente el SHA-256 (`b10a8989…6a978`) y el MD5 (`f26ef328…f24b`) declarados; la reconstrucción verificada está en [`cierre-huecos-2026-12-10/finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md`](cierre-huecos-2026-12-10/finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md) (detalle en [`item1-finanzas-mundo-original.md`](cierre-huecos-2026-12-10/item1-finanzas-mundo-original.md)). La fila «Original declarado» de la tabla de arriba y la afirmación «no se puede afirmar que la copia de registro conserve el cuerpo del original» describen el estado del 2026-12-07 y se conservan como registro histórico. Ningún archivo íntegro con ese hash existe: lo que existe es la reconstrucción. Las cifras se siguen reproduciendo desde el script y los CSV.
