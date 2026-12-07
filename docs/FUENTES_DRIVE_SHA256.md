# Fuentes de Drive que sostienen términos B/C — manifiesto SHA-256

**Fecha:** 2026-12-04
**Para qué:** `docs/GLOSARIO_SNT.md` y las taxonomías citan documentos que viven en el Drive del autor y **no están en este repo**. Este manifiesto fija cuáles son, su tamaño y su SHA-256, para que una cita sea verificable sin publicar el contenido (regla de procedencia de `AGENTS.md`). El contenido de esos archivos **no se sube**: contiene citas de mensajes privados, rutas locales y trabajo interno.

## Cómo se completa

El hash solo vale si se calcula sobre la **copia original**, no sobre una redactada. Quien tenga las copias (el espacio de trabajo local, `~/workspace/snt-taxonomia/`) corre:

```
python reconstruction_real/code/sha256_fuentes_drive.py ~/workspace/snt-taxonomia --salida filas_sha256.md
```

y pega cada SHA-256 en la fila que corresponda. La columna **Bytes** es el tamaño que reporta Drive: si la copia local no pesa lo mismo, no es el mismo archivo y no se debe hashear como si lo fuera. El script deja su log en `reconstruction_real/logs/sha256_fuentes_drive_log.txt`.

## Fuentes

Los archivos de Drive se subieron el 2026-11-22 (carpeta de respaldo del espacio de trabajo); esa fecha es la de la copia, no la de autoría.

| Fuente | Sostiene (en el glosario) | Bytes | SHA-256 |
|---|---|---|---|
| `TEORIA_ATRAS_ADELANTE.md` | luz (autor), disonancia, puente, hub distribuidor, breach, fractura, switchover, semáforo, fórmula de sombra retirada | 54687 | `bd617eb07eab0251a266c7087da33739d04ebcac1c3d1db6f3205537730f8e14` |
| `propuesta-D01-D02-2026-11-12.md` | breach (nota de voz del 12 nov), disonancia por nodo, D-01 / D-02 | 74380 | `dd31f2b4ef14d003bf1ba2f9233e1e4429b20cea7feeca360a0f08248f7c8d43` |
| `NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md` (original; el repo tiene la versión redactada) | procedencia de cada nombre y definición | 40239 | `d235ce4f92f49b1e74d10d4728234dd40e7778ce3a4219c7506ea7ce05ee33ac` |
| `INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md` | D-01 a D-08, C-01 | 53419 | `57e756e2182182a83d5d2152f838110fc71456284a3e656f7bb8cbe9b99ac985` |
| `AUDITORIA_TAXONOMIA_CHECKLIST_2026-11-10.md` | correcciones C-01 a C-18 | 18349 | `422bd646b022504853dcd9ac73b6c2b6f410b86450d00518b89dee7468a06a0a` |
| `REPORTE_ESTADO_SNT_2026-11-09.md` | estado del 9 nov | 44232 | `ad5e5a90846d23e718ac8aca20300c966c2d1b0fa1bd60918d58f8b52bf621ed` |
| `taxonomia-por-dominio.md` (esqueleto original) | taxonomías por dominio | 11989 | `74ac55f46c6e99c90774957b5e89b2916a373f108f87fb8c561f7268733e29c7` |
| `taxonomia-por-dominio-llenada-2026-11-10.md` | taxonomías por dominio (llenado) | 23046 | `971209d82efb369773c19d151ad51b495ab327b3e5c3a698f727e923d50683b5` (confirmado: descargado de Drive, 23046 B, idéntico a la copia local) |
| `taxonomia-721-casos.md` | taxonomía del corpus | 59159 | `a99cdaea5dee51e97a28324897bc3cade0d7ebdfab45b71449874149704bf5bb` |
| `muro-5-eventos.md` | medición honesta del Muro (97.4 % / 86.2 %, base 92.7 %) | 4465 | `84269e5293eb8f0335911a42f9fb25511ffef2356f5a31780cdb985c4e7136b0` |
| `backcast-roche-notas.md` | bandas Roche | 9756 | `1ebb32f159bc1ff94ac5659c80def050b96e7e4aff9223ad8f7dba183ad82bdc` |
| `Definiciones_SNT_en_Drive_vs_repo___2026-12-03_corregido.md` (reporte de la auditoría de definiciones) | origen del glosario y de la auditoría | 97114 | `735ac988ec5be57102b5b3a1e88a2d601c5f3226ec272b3d816802b38b2f6a26` |
| `snt_english_v22.docx` (interna v2.2, 57 casos) | fórmula de ASI y su historial | 22012 | `0085a02cfb99fa73b1f8976ea07471c80c64bcd46cf16dd36f129b7137d46f9f` |
| `snt_english_v23.docx` (interna v2.2, 502 casos) | fórmula de ASI y su historial | 22204 | `1fe45686a765142b160fbf9f061be967d65c05c6966bc90a523d6a1a2887619c` |
| `snt_plos_submission.pdf` (interna v2.3.1) | fórmula de ASI explícita (PLOS §4) | 115394 | `9c989437326bb4f104bc7f55c7756b4aacd433f91d4310f5359e47cc9bbb9dc3` |
| `PCSY-D-26-00059_R1.pdf` (interna v2.5.0) | retiro de «precision = 1.0», ROC-AUC 0.715 | 2812530 | `5562b389b3903973d50ce66783e6bc3f7dbc83d36bf8765c2be6316f23dabc1a` |

Los hashes los calculó Muse con `sha256_fuentes_drive.py` (2026-12-04) sobre archivos cuyo tamaño coincide exactamente con la columna Bytes; los 8 que solo estaban en Drive se bajaron de ahí (alt=media). El hash de la copia local de TEORIA_ATRAS_ADELANTE (54704 B) no se usa. Los cuatro manuscritos (PLOS §4, PCSY R1, v22, v23) los identificó y hasheó Muse el 2026-12-07 (bajados de Drive, tamaños idénticos a lo reportado por Drive; contenido verificado por extracción de texto). Las copias duplicadas de v22/v23 en otras carpetas son byte-idénticas a estas; las copias numeradas de PCSY R1 y el PCSY original son otros archivos y no se usaron.
