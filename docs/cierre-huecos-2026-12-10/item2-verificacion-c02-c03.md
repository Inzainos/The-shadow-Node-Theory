# Ítem 2 — Verificación independiente 2026-11-10 (C-02, C-03): scripts y salidas

**Orden:** Cierre de huecos del Capitán, 2026-12-10. Tarea 2 de 5.
**Reglas aplicadas:** solo recuperación e inventario. No se corrió ningún análisis SNT nuevo. No se re-ejecutó la verificación ni se regeneró ningún JSON. No se sustituyeron datos faltantes.
**Fecha del reporte:** 2026-12-10 ~04:00 CST (America/Mexico_City).
**Ejecutor:** subagente (tarea 2 de 5).

## Resumen

Los scripts y salidas de la verificación independiente del 2026-11-10 (C-02, C-03) **sí existen** y fueron **recuperados completos desde Google Drive** (carpeta `auditoria-terminos`), donde se subieron el 2026-11-22. **No existe copia local** en el espacio de trabajo: la carpeta local `~/workspace/snt-taxonomia/auditoria-terminos/` está vacía (su fecha de modificación, 2026-11-22 02:47 UTC, coincide con el traslado a Drive). Tampoco están en el PR #118 ni en el historial git del repo.

**Hallazgo principal:** el script es `verif-c02-c03-c10-c11-2026-11-10.py` (102 líneas, 6,831 B). Cubre C-02a, C-02b (b_R recomputado, 143 países), C-03 (Hong Kong y niveles), C-10 y C-11. Sus salidas son los bloques `b_R_recomputado` (143/143, 0 fallas) y `niveles_hub_criterio` del JSON válido, el log unificado `LOG-CORRECCIONES-2026-11-10.md` (493 líneas) y el informe del Auditor Interno `AUDITORIA_CORRECCIONES_NUMERICAS_2026-11-10.md` (14/14 verificadas).

## 1. Archivos recuperados (descargados de Drive, bytes verificados por MD5)

Ubicación local de las copias descargadas: `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/recuperados/`
Origen en Drive: carpeta `auditoria-terminos` (id `1ncXQV_ArfDstEmk43UEbl_uCBz9ycPIO`).
Fecha de descarga: 2026-12-10 ~03:58–03:59 CST (09:58–09:59 UTC). Método: `drive files get` con `alt=media` (bytes exactos almacenados, sin re-serialización). En los 5 casos el MD5 local coincide con el `md5Checksum` de Drive.

### 1.1 Script de verificación (pieza central)

| Campo | Valor |
|---|---|
| Nombre | `verif-c02-c03-c10-c11-2026-11-10.py` |
| Ruta local (descargado) | `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/recuperados/verif-c02-c03-c10-c11-2026-11-10.py` |
| Bytes | 6,831 |
| Líneas | 102 |
| SHA-256 | `f7d372c06142bd46bf5fa16e1f87ae7a7a583b826aa4eea2e0f13776dd770e90` |
| MD5 (coincide con Drive) | `180e9acdc18a980ce6d0183cc6f7b0e4` |
| ID en Drive | `1IHhpauwxh8JM2zX7zjAqmsHSqRZdcRuT` |
| Fecha de modificación en Drive | 2026-11-22T01:40:03.870Z (2026-11-21 19:40:03 CST) |
| Fecha de hallazgo/descarga | 2026-12-10 ~03:58 CST |

Contenido (leído, no ejecutado): importa `csv, json, math, numpy`; lee `datasets-nuevos-dominios/finanzas/banco-mundial-finanzas-limpio.csv`, `banco-mundial-decaimiento-metricas.csv`, `finanzas-mundo-snt-valores.csv` y `finanzas-mundo-snt-verificacion.json` (rutas fijas a `/home/hatch/workspace/snt-taxonomia`). Secciones: `C-02a` (b_deriva del JSON vs recomputación propia, log-log NPL crudo, t=anio-2009, 14 valores COG/GNQ/TCD/NPL/MOZ/BGD/KEN/UKR/DZA); `C-02b` (b_R recomputado desde R_NPL = NPL%/(100−NPL%), 143 países, comparación contra `b_R_analogo` del CSV con tolerancia 0.002, grupo b_R≥1, contrafactual b_deriva); `C-03` (Hong Kong y niveles: 164 países con reservas 2024, HKG 2024, suma de niveles, 18 fuera de niveles con último año y cuota); `C-10` (Chad provisiones y crédito/depósitos, serie 2010–último); `C-11` (superávit comercial 2015–2024, 12 países + top 14).

### 1.2 Informe de auditoría de las 14 correcciones (salida de verificación)

| Campo | Valor |
|---|---|
| Nombre | `AUDITORIA_CORRECCIONES_NUMERICAS_2026-11-10.md` |
| Ruta local (descargado) | `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/recuperados/AUDITORIA_CORRECCIONES_NUMERICAS_2026-11-10.md` |
| Bytes | 13,088 |
| Líneas | 74 |
| SHA-256 | `0ac7a5a9eae8db51e3d40435ef0b788686976806676eb9a4e541dc582258dea7` |
| MD5 (coincide con Drive) | `b187f2a59e89e984a466e75622b92508` |
| ID en Drive | `1Sa5uSpdFC0gqOQt3cZpcSHvOef0GRjyZ` |
| Fecha de modificación en Drive | 2026-11-22T01:39:23.425Z (2026-11-21 19:39:23 CST) |
| Fecha de hallazgo/descarga | 2026-12-10 ~03:58 CST |

Contenido: fecha 2026-11-10 ~20:45 CST, Auditor Interno (chat 7c9689e5). Método: re-ejecución del script `verif-c02-c03-c10-c11-2026-11-10.py` + recomputaciones propias independientes desde los CSV crudos y limpios + lectura directa de los md/JSON editados. Veredicto: **14/14 APLICADAS Y VERIFICADAS** (C-02–C-13, C-18, C-17 local, investigación C-16). C-02 CERRADA con reconciliación: b_deriva (NPL crudo, grupo b≥1 = 3) y b_R (sobre R_NPL, grupo b≥1 = 4) son cantidades distintas, ambas ciertas; artefacto `b_R_recomputado` en el JSON (143 entradas, 0 fallas; COG y MOZ verificados entrada por entrada; `grep -c "b_R="` = 143). C-03: 164 con reservas 2024; HKG 2024 = None (último 2023, USD 425,6 mil M); 182 con dato; 18 fuera. Incluye adenda §7: recomputación propia del auditor con n≥5 da 150 países; los 7 que el JSON no trae (BRB, COD, CUW, ETH, LIE, SOM, SXM) tienen n=5–7 y quedan fuera por la convención "n ≥ 8 para reportar" (150−7 = 143).

### 1.3 Log unificado de correcciones (salida de ejecución)

| Campo | Valor |
|---|---|
| Nombre | `LOG-CORRECCIONES-2026-11-10.md` |
| Ruta local (descargado) | `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/recuperados/LOG-CORRECCIONES-2026-11-10.md` |
| Bytes | 58,460 |
| Líneas | 493 |
| SHA-256 | `b1e6dc1bf2c43ce71eb59da5d77f68ddbc73d6f6a32709e6b7d84709aa4bd4d3` |
| MD5 (coincide con Drive) | `e22b1c30072a1940dea67a5f254b6deb` |
| ID en Drive | `11lp_etJcjhHmtztarh9TMrJ7ZkCRSgz2` |
| Fecha de modificación en Drive | 2026-11-22T01:39:40.706Z (2026-11-21 19:39:40 CST) |
| Fecha de hallazgo/descarga | 2026-12-10 ~03:58 CST |

Contenido: fecha 2026-11-10. Alcance: correcciones C-02–C-13, C-18, C-08, C-17 local e investigación C-16, del inventario `INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` §5.1. Solo archivos locales en `~/workspace/snt-taxonomia/`. Nada en `~/workspace/snt-repo/`, nada en el espacio SNT, nada commiteado ni subido a GitHub. Antes/después + comando/salida por corrección. Excluidas: C-01, C-14, C-15.

### 1.4 Doble verificación del llenado (relacionado, mismo paquete 2026-11-10)

| Campo | Valor |
|---|---|
| Nombre | `VERIFICACION-DOBLE-LLENADO-2026-11-10.md` |
| Ruta local (descargado) | `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/recuperados/VERIFICACION-DOBLE-LLENADO-2026-11-10.md` |
| Bytes | 45,826 |
| Líneas | 158 |
| SHA-256 | `068d9202e3bfbbec0dc281c6ce7f7a8662679062115001f6b34b5c78025f42b4` |
| MD5 (coincide con Drive) | `b3b322294fbbd110cf2274f76b156f9f` |
| ID en Drive | `1fZoRvmgeagsqftG6kIZHK34co7JdhEyI` |
| Fecha de modificación en Drive | 2026-11-22T01:40:01.829Z (2026-11-21 19:40:01 CST) |
| Fecha de hallazgo/descarga | 2026-12-10 ~03:59 CST |

Contenido: 71 elementos verificados con grep directo contra el repo HEAD `5262487`: **65 PASA / 6 FALLA, todas menores, solo citas archivo:línea desactualizadas, ninguna de sustancia**. Converge con el cierre del Auditor Interno. No es salida directa de C-02/C-03 (verifica el llenado C-01/C-14/C-15), se incluye por ser del mismo paquete de verificación del 2026-11-10 y citar el cierre de C-02.

### 1.5 Doble verificación, segunda variante (relacionado, mismo paquete)

| Campo | Valor |
|---|---|
| Nombre | `VERIFICACION-DOBLE-2026-11-10.md` |
| Ruta local (descargado) | `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/recuperados/VERIFICACION-DOBLE-2026-11-10.md` |
| Bytes | 34,915 |
| Líneas | 251 |
| SHA-256 | `af5f666aace1796c7d88a97ffcadffda7fdd1966dba573fa83eaecf29ae2e0be` |
| MD5 (coincide con Drive) | `7bba024f4a8563be34b93834d0fdcf55` |
| ID en Drive | `1iTT-1juZ91Lriob7HNSYhU2zXQxYY7ZH` |
| Fecha de modificación en Drive | 2026-11-22T01:39:59.581Z (2026-11-21 19:39:59 CST) |
| Fecha de hallazgo/descarga | 2026-12-10 ~03:59 CST |

## 2. Las salidas en el JSON válido (bloques producidos por esta verificación)

JSON válido del paquete: `~/workspace/snt-taxonomia/bis-congelar/finanzas-mundo-snt-verificacion.json`

| Campo | Valor |
|---|---|
| Bytes | 24,996 |
| SHA-256 | `45fee9bc89e498560fe280f42184ee10e7b573493ac0268f79c4bcf009512f97` |
| MD5 | `c68ca41d050cd6808eccc961645de876` |
| Fecha de modificación local | 2026-12-08 14:56:39 UTC |
| Claves de nivel superior | 24 (incluye `b_R_recomputado` y `niveles_hub_criterio`) |

**Nota sobre el SHA-256 del JSON de Drive (reportado como está, sin reconstruir ni regenerar):** el SHA-256 de arriba se calculó sobre la copia local de `bis-congelar`. Esa copia es **byte-idéntica a la de Drive, verificada por MD5**: el MD5 local (`c68ca41d050cd6808eccc961645de876`) coincide exactamente con el `md5Checksum` que Drive reporta para su archivo (id `1rDoeE5K8n5979j5CE_IA0BIUgalpYz6Z`, carpeta `SNT` id `1jf1SvgNZ_Wym7QSEJHSFTnXvS5es1bnp`, modificado 2026-11-22T01:40:37.949Z). Mismos bytes implican mismo SHA-256; no se re-serializó ni se regeneró nada. El problema previo era del CLI (devolvía el JSON re-serializado, 17,571 B), no del archivo.

### 2.1 Bloque `b_R_recomputado`

- `n_verificados`: 143; `n_fallas`: 0; `fallas`: [].
- `ok_detalle`: 143 entradas `[ISO3, "b_R=… b_rec=… R2=… R2_rec=… n=…/…"]` (ej. AFG `b_R=-0.513 b_rec=-0.513 R2=0.159 R2_rec=0.159 n=9/9`; COG `b_R=1.597 b_rec=1.597 R2=0.808 n=14/14`).
- `nota`: "Recomputación independiente 2026-11-10 (corrección C-02)".

### 2.2 Bloque `niveles_hub_criterio`

- `criterio`: "Niveles por cuota de reservas con valor en 2024 en la tabla limpia banco-mundial-finanzas-limpio.csv. Solo entran los 164 países con valor 2024."
- `fuera_de_niveles_sin_valor_2024`: 18 países (AFG, BDI, COD, CUB, ERI, FSM, HKG, IRN, MMR, MRT, MWI, SDN, SOM, SYR, TKM, TZA, VEN, YEM); `fuera_de_niveles_n`: 18.
- `nota_hong_kong`: "HKG no entra en N1 porque no tiene valor de reservas en 2024 (ni en la tabla limpia ni en el CSV crudo FI.RES.TOTL.CD). Último valor 2023: USD 425.554 mil M, cuota 2,86% frente al total mundial 2024 (comparación de años mixtos, bajo el corte N1 del 3%). El valor USD 496,9 mil M / 3,34% es de 2021, no de 2024. Corrección C-02/C-03, 2026-11-10."
- `nota_conteo_183`: "La tabla de cobertura (§2 de banco-mundial-decaimiento-paises.md) cuenta 183 países con dato de reservas FI.RES.TOTL.CD porque el CSV crudo incluye XC = Euro area, un agregado, no un país. Países con dato en la tabla limpia: 182. 182 - 164 = 18 fuera de niveles, no 19."

## 3. Otras copias del JSON (para no confundirlas)

| Copia | Bytes | SHA-256 | Fecha | Contenido |
|---|---|---|---|---|
| `finanzas-mundo-descargado-2026-12-07/repro/finanzas-mundo-snt-verificacion.json` | 9,468 | `6822afe7dfe1fec490c537f79daf26dc49031b6186edf6d9e1b233b8493b49c9` | 2026-12-07 23:43:12 UTC | 22 claves; **no** contiene `b_R_recomputado` ni `niveles_hub_criterio` (es la regeneración del script `aplicar_snt_finanzas_mundo.py`, que no produce esos bloques) |
| `trabajo-tablas/verificacion.json` (Estado, no Finanzas-mundo) | 3,653 | `30cb5a02bfd6548ca045b8f0830d69750a350453fe20eb504496cfb5f641a546` | — | JSON de Estado, otro paquete |
| Drive `SNT/finanzas-mundo-snt-verificacion.json` | 24,996 | sin SHA-256 directo por CLI (ver §2, MD5 `c68ca41d050cd6808eccc961645de876`) | modificado 2026-11-22T01:40:37.949Z | Mismos bytes que la copia local de `bis-congelar` (MD5 coincidente) |

## 4. No encontrado (con dónde se buscó)

### 4.1 Copia local del script y de los reportes — no encontrado

- **Buscado:** `verif-c02-c03-c10-c11-2026-11-10.py`, `AUDITORIA_CORRECCIONES_NUMERICAS_2026-11-10.md`, `LOG-CORRECCIONES-2026-11-10.md`, `VERIFICACION-DOBLE-LLENADO-2026-11-10.md`, `VERIFICACION-DOBLE-2026-11-10.md`.
- **Dónde se buscó:**
  - `find` por nombre en todo `~/workspace` (varias pasadas, incluye `*verif-c02*`, `*AUDITORIA_CORRECCIONES*`, `*LOG-CORRECCIONES*`, `*VERIFICACION-DOBLE*`, `*2026-11-10.py`): sin resultados salvo las copias recién descargadas a `cierre-huecos-2026-12-10/recuperados/`.
  - `grep -rIl "verif-c02-c03"` en todo `~/workspace` (md/txt/json/py): solo menciones en `drive/HALLAZGOS_A_TAXONOMIA.md`, `DEFINICIONES_SNT_DRIVE_VS_REPO_2026-12-03.md`, `snt-push-staging/docs/HALLAZGOS_A_TAXONOMIA.md`, `enveda-casmi-2026/verificacion/snt_bulk_progreso.json` (referencias, no copias) y en los dos reportes recién descargados.
  - `~/workspace/snt-taxonomia/auditoria-terminos/`: **directorio vacío** (mtime 2026-11-22 02:47 UTC). Los archivos estaban ahí el 2026-11-10 según `~/memory/2026-11-10.md` y la memoria del cierre (log de 493 líneas verificado en disco por Mole ese día); el vaciado coincide con la subida a Drive del 2026-11-22.
  - `~/workspace/auditoria/`: sin estos reportes (solo revisiones del Auditor de otros frentes).
  - Papelera local (`~/.local/share/Trash/files/`, `~/workspace/.trash`): no existe / vacía.
  - Archivos comprimidos de `snt-taxonomia`: `comprimidos-dominios/snt-datasets-finanzas-2026-12-04.zip` listado completo — solo archivos de datos (finanzas/, banco-mundial/), ninguna entrada `verif*`, `*correccion*` ni `*auditoria*`. Los demás zips del árbol son datos (GDELT medios, DNCP estado, BIS finanzas) por nombre y fecha.
- **Conclusión:** no queda copia local anterior a esta recuperación. La única fuente es Drive (carpeta `auditoria-terminos`), de donde se descargaron los 5 archivos de §1.

### 4.2 En el historial git de `snt-repo` — no encontrado

- `git log --all` (nombres): ningún commit contiene `AUDITORIA_CORRECCIONES*`, `verif-c02*`, `LOG-CORRECCIONES*` ni rutas `auditoria-terminos/`.
- `git log --all --diff-filter=D` (borrados): ningún borrado con esos nombres.
- Coherente con el log: "Nada commiteado ni subido a GitHub" (2026-11-10). Los archivos nunca entraron al repo.

### 4.3 En el PR #118 de GitHub — no encontrado

- PR #118, `Inzainos/The-shadow-Node-Theory`, "data: origen de Finanzas-mundo y manifiesto de productos recuperados", rama `data/origen-finanzas-mundo`, estado closed/merged 2026-12-08T05:14:02Z, 1 commit, 4 archivos, +383/−1.
- Archivos del PR: `.flake8` (modificado), `docs/FINANZAS_MUNDO_ORIGEN_2026-12-07.md` (añadido), `reconstruction_real/code/origen_finanzas/aplicar_snt_finanzas_mundo.py` (añadido, SHA `d63c5ea5…`), `finanzas-mundo-snt-valores.csv` (añadido, SHA `7b8d843d…`).
- **No contiene** el script `verif-c02-c03-c10-c11-2026-11-10.py` ni los reportes de la verificación. El propio documento del PR lo dice: "El JSON de Drive tiene dos bloques (`b_R_recomputado`, `niveles_hub_criterio`) que el script no produce: vienen de la verificación independiente del 2026-11-10 (C-02, C-03)."

## 5. Inventario completo de la carpeta `auditoria-terminos` en Drive (contexto)

Carpeta id `1ncXQV_ArfDstEmk43UEbl_uCBz9ycPIO`, 19 archivos, todos subidos 2026-11-22 ~01:39–01:40 UTC. Los 5 de §1 están descargados; el resto se lista con sus metadatos de Drive (no descargados, fuera del alcance C-02/C-03):

| Archivo | Bytes | MD5 de Drive | Modificado (UTC) |
|---|---|---|---|
| verif-c02-c03-c10-c11-2026-11-10.py | 6,831 | `180e9acdc18a980ce6d0183cc6f7b0e4` | 2026-11-22T01:40:03.870Z |
| VERIFICACION-DOBLE-LLENADO-2026-11-10.md | 45,826 | `b3b322294fbbd110cf2274f76b156f9f` | 2026-11-22T01:40:01.829Z |
| VERIFICACION-DOBLE-2026-11-10.md | 34,915 | `7bba024f4a8563be34b93834d0fdcf55` | 2026-11-22T01:39:59.581Z |
| TEORIA_ATRAS_ADELANTE.md | 54,687 | `aae4a76c22255b0a4f5788cb9293c7cb` | 2026-11-22T01:39:57.265Z |
| REVISION_DOCUMENTOS_UENO.md | 113,134 | `36b8cac1ed2916d7a6ad7561fa1f18fe` | 2026-11-22T01:39:55.026Z |
| QUE_DICEN_LOS_PAPERS_SNT.md | 77,115 | `4e1ab4238b899ae692914b3e8a2ee0aa` | 2026-11-22T01:39:52.477Z |
| NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md | 40,239 | `04b35bc6cbbe9434f415490f06ec2899` | 2026-11-22T01:39:50.177Z |
| LOG-FRAG-FINANZAS-2026-11-10.md | 19,188 | `48348f617570b3e566684b7ad0fce233` | 2026-11-22T01:39:47.691Z |
| LOG-FRAG-ESTADO-2026-11-10.md | 17,644 | `7a52d06d18af39d8097601d90361d62f` | 2026-11-22T01:39:45.350Z |
| LOG-FRAG-C16-C17-2026-11-10.md | 20,772 | `bfad98c4661172f1bd554b60b8ffd48a` | 2026-11-22T01:39:43.212Z |
| LOG-CORRECCIONES-2026-11-10.md | 58,460 | `e22b1c30072a1940dea67a5f254b6deb` | 2026-11-22T01:39:40.706Z |
| INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md | 53,419 | `7558b8600daae8f438b73004e9e81726` | 2026-11-22T01:39:38.284Z |
| GLOSARIO-TERMINOS-SNT-2026-11-10.md | 24,057 | `4edfefbb99de1efff69500d4a322d35b` | 2026-11-22T01:39:35.874Z |
| EVIDENCIA_TERMINOS.md | 44,694 | `69173adee5586c1ed8e44c97e29d090e` | 2026-11-22T01:39:33.384Z |
| AUDITORIA_VEREDICTOS.md | 13,097 | `ac9ee9d0d796686b55f76ed33d64b3ce` | 2026-11-22T01:39:30.907Z |
| AUDITORIA_UENO_V3.md | 42,504 | `93759ec2b95a48dde9cbbb04fed84ee1` | 2026-11-22T01:39:28.273Z |
| AUDITORIA_TAXONOMIA_CHECKLIST_2026-11-10.md | 18,349 | `79c13391e6756359de971c06f13d6a05` | 2026-11-22T01:39:25.646Z |
| AUDITORIA_CORRECCIONES_NUMERICAS_2026-11-10.md | 13,088 | `b187f2a59e89e984a466e75622b92508` | 2026-11-22T01:39:23.425Z |
| AUDITORIA_C01_C14_C15_2026-11-10.md | 17,805 | `67880231d93f449658228e1d83549f23` | 2026-11-22T01:39:21.124Z |

## 6. Método y límites

- Búsquedas: `find`/`grep` por nombre y contenido en todo `~/workspace` (excluye `.git` salvo consulta expresa del log); `git log --all` en `snt-repo` (nombres y borrados); PR #118 por conector GitHub (métodos `get` y `get_files`); Drive por conector (búsquedas por nombre y listado de la carpeta `auditoria-terminos`).
- Descargas: `drive files get` con `alt=media` (bytes exactos). Verificación: MD5 local = `md5Checksum` de Drive en los 5 archivos; bytes descargados = `size` de Drive en los 5.
- No se ejecutó `verif-c02-c03-c10-c11-2026-11-10.py` (solo lectura de sus 102 líneas). No se regeneró `finanzas-mundo-snt-verificacion.json`. No se tocó el repo ni Drive (solo lecturas y descargas).
- El SHA-256 del JSON de Drive se reporta desde la copia local byte-idéntica (MD5 coincidente), como se explica en §2. No se afirma un SHA-256 calculado sobre bytes re-serializados por el CLI.
- Queda pendiente (fuera de esta tarea): la validación de que el script, re-ejecutado, reproduce hoy los bloques — eso sería análisis nuevo y no se hizo por orden expresa.
