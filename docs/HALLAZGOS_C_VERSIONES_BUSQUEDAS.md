# Hallazgos C — Manuscritos de versiones y búsquedas en todo Drive (SNT)

**Fecha de la búsqueda:** 2026-12-03 ~23:14–23:30 CST
**Método:** solo lectura. Búsquedas `name contains` y `fullText contains` con `/opt/hatch/bin/hatch_gws_cli drive files list` (pageSize 20), descargas con `drive files get … alt=media` a `/tmp/snt-drive/` y lectura con herramientas de documentos / `pdftotext` / extracción de `word/document.xml`.
**Regla aplicada:** no se inventa nada; lo que no está en los documentos se marca "no está". Las citas son literales, con archivo + ID + sección/página donde fue posible.

---

## 1. Búsquedas por nombre (todo Drive)

| Término buscado | Hallazgo(s) | ID | Carpeta padre (nombre) | Tamaño | Modificado |
|---|---|---|---|---|---|
| TEORIA_ATRAS_ADELANTE.md | TEORIA_ATRAS_ADELANTE.md | `1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg` | auditoria-terminos (`1ncXQV_ArfDstEmk43UEbl_uCBz9ycPIO`) | 54,687 B | 2026-11-22 |
| informe-finanzas_mundo.md | informe-finanzas_mundo.md | `1IAWj0Jh02IaN9rp4ClX9C1UTflQTgwxk` | salida-snt (`1tx3d_iNF7S4WGbt_yjh-ngTOk9penKSm`) | 7,692 B | 2026-11-22 |
| informe-genomico.md | informe-genomico.md | `1GuVYopNq9tWbRczPvPdLUoEXoS5qQkp8` | salida-genomico (`1ecGNmB_CwGKXfo7_lKlmo_5DihzpzkW4`) | 3,624 B | 2026-11-22 |
| informe-genomico.md (extra) | kaggle-genomico-informe.md | `1lPc2t92VLjlwmIzU4O1m7Tz63wPWKK7J` | kaggle-genomico (`1BknaU5hjzTRbqDGgGvWkq5KyfiT3MM7y`) | 6,474 B | 2026-11-22 |
| snt_english_v22 | snt_english_v22.docx | `1inw09YqYD0-UQ2Q9m3IwwGSYkpqLWY32` | Snt (`1u1lnL0A2o4q2CdizE6b6bi2k5trUcJg-`) | 22,012 B | 2026-03-26 |
| snt_english_v22 | snt_english_v22 (Google Doc nativo) | `1C01Pak040xgJP3TSs8-NaT_ChUTdkaja94GDstRgyps` | Mi unidad (`0AFxheCyNoIw3Uk9PVA`) | 19,785 B | 2026-03-20 |
| snt_english_v22 | snt_english_v22.pdf | `13j1Sq5rgaetUEC3xRBK8mBkRAc9IIn91` | Downloads (`1k3qkcz9a0c2eLceE5RIfR-R_PZ2NF4dq`) | 368,590 B | 2026-03-20 |
| snt_english_v22 | snt_english_v22.docx (copia) | `1s2q1D1Po_7OcG3Wklm9-PhaqYYht1J2J` | Downloads (`1k3qkcz9a0c2eLceE5RIfR-R_PZ2NF4dq`) | 22,012 B | 2026-03-20 |
| snt_english_v23 | snt_english_v23 (Google Doc nativo) | `19QzFWV5nDpiTQj_MdArdDDipl-IVdGLT_YmqSYZnP84` | Mi unidad (`0AFxheCyNoIw3Uk9PVA`) | 19,880 B | 2026-04-07 |
| snt_english_v23 | snt_english_v23.docx | `1AL62YSMKzGMLp8M8pxb2h2vvWsWEGwRH` | Snt (`1u1lnL0A2o4q2CdizE6b6bi2k5trUcJg-`) | 22,204 B | 2026-03-26 |
| snt_english_v23 | snt_english_v23.docx (copia) | `1IZ2m4GMEVy80X1X67Xflg99ks8VyTgai` | files (1) (`1PB-_I4JkeLaXVuI-XFLKXBEHEprboYBf`) | 22,204 B | 2026-03-26 |
| snt_plos_submission | snt_plos_submission.pdf | `1xmkT127GRXHjDaobiK-VLjyQF7n6ktQN` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 115,394 B | 2026-09-03 |
| PCSY-D-26-00059 | PCSY-D-26-00059.pdf | `1xxAK4lAiluOQ97XhlAWyT6UBZXBMzfb5` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 1,103,724 B | 2026-08-09 |
| PCSY-D-26-00059 | PCSY-D-26-00059_R1.pdf | `1B0V29W70_ogv4mBzkA6Q37qPQNs_rMja` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 2,812,530 B | 2026-09-02 |
| PCSY-D-26-00059 | PCSY-D-26-00059_R1 (1).pdf | `1s7BPzquYauhNJCj1PIobLigdClaNi53Y` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 3,638,359 B | 2026-09-02 |
| PCSY-D-26-00059 | PCSY-D-26-00059_R1 (2).pdf | `1kmGXlVUe-iVybaaO9eihFiDfwwO6MLLu` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 3,128,548 B | 2026-09-02 |
| PCSY-D-26-00059 | PCSY-D-26-00059_R1 (2) (1).pdf | `12uEk5l_2QSDxYukHBU3mq4XCitMELcgS` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 3,128,548 B | 2026-09-02 |
| PCSY-D-26-00059 | PCSY-D-26-00059R1_changes_highlighted.docx | `17IMxy3GRqYbuDufA6i1_r4NQDYvSYK7F` | Downloads (`1HHn3p__4NNbfnZ-ElJHP98pcozhzlNFR`) | 64,967 B | 2026-09-02 |
| snt_paper_regional_economics_en | snt_paper_regional_economics_en (Google Doc nativo) | `1x_FeXpCdyMufnBYK6NRUAbK47rPwe5kxn2WlfkxmOVo` | Mi unidad (`0AFxheCyNoIw3Uk9PVA`) | 11,969 B | 2026-04-07 |
| NOMBRES-ACORDADOS | NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md | `1BaSm-cajRy1vn6JT_dZS60T2fb1hsuO-` | auditoria-terminos (`1ncXQV_ArfDstEmk43UEbl_uCBz9ycPIO`) | 40,239 B | 2026-11-22 |
| AUDITORIA_TAXONOMIA | AUDITORIA_TAXONOMIA_CHECKLIST_2026-11-10.md | `1up-9YYohrc9kMi28ioBZMD7poQ2qzRnV` | auditoria-terminos (`1ncXQV_ArfDstEmk43UEbl_uCBz9ycPIO`) | 18,349 B | 2026-11-22 |
| INVENTARIO-DOMINIOS | INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md | `1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB` | auditoria-terminos (`1ncXQV_ArfDstEmk43UEbl_uCBz9ycPIO`) | 53,419 B | 2026-11-22 |

**Observaciones de la búsqueda por nombre:**
- Ningún término dio 0 resultados.
- `snt_english_v22` y `snt_english_v23` tienen copias duplicadas en varias carpetas (mismo tamaño, distinta fecha de modificación). El `.docx` de v22 en `Snt` y en `Downloads` tienen el mismo tamaño (22,012 B); no se verificó byte a byte si son idénticos.
- No existe `snt_english_v23.pdf` en Drive (solo `.docx` y Google Doc nativo).
- Los 5 archivos PCSY son variantes de la misma sumisión (original + R1 + copias numeradas + docx con cambios resaltados). El R1 es el único que contiene la capa ACO-A.
- **No se encontró ningún manuscrito v27, v30–v34 en Drive por estos nombres** (el marco v34 aparece solo como `marco_teorico_v34.md` / `.pdf` en las búsquedas fullText, fuera de la lista de nombres pedida).

---

## 2. Búsquedas por fullText (todo Drive, pageSize 20)

Nota: el tope de 20 resultados por búsqueda se alcanzó en casi todos los términos; las listas son los primeros 20, no el total del Drive.

### 2.1 "disonancia" — 20 resultados (tope alcanzado)

TEORIA_ATRAS_ADELANTE.md (`1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg`); GLOSARIO-TERMINOS-SNT-2026-11-10.md (`1T8D0RHRq3Qa9cXsU21Il6LBFuQK9uDgr`); AUDITORIA_TAXONOMIA_CHECKLIST_2026-11-10.md (`1up-9YYohrc9kMi28ioBZMD7poQ2qzRnV`); AUDITORIA_VEREDICTOS.md (`1gPn1_8ZgAONOhdvNH1rcGFoYtnZFwpTZ`); Autorregulación de Nodos Críticos en Red (`1lWoMktnz1qnYZaAeqTVfYWcO-_-AQ2UDgs2B7Xx5z0k`, Google Doc); NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md (`1BaSm-cajRy1vn6JT_dZS60T2fb1hsuO-`); INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md (`1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB`); VERIFICACION-DOBLE-LLENADO-2026-11-10.md (`1fZoRvmgeagsqftG6kIZHK34co7JdhEyI`); REPORTE_ESTADO_SNT_2026-11-09.md (`1JTUfM1Wm6nyLfHbFy7WorSOYgy8gj2uN`); AUDITORIA_C01_C14_C15_2026-11-10.md (`1BZXGRYnJBPFn87soYRqVxrf3ioEcEiC2`); propuesta-D01-D02-2026-11-12.md (`1jploTQNJpYkRTGCEEkCMpHfkc1-OALu5`); QUE_DICEN_LOS_PAPERS_SNT.md (`1SMKllAtEc1d_RY8GLmtbt0Es5Eo5JSzS`); WHITE PAPER.docx (`1V7xc2KDBl8KHJ0buXSB0qpides5EISSZ`); WHITE PAPER.docx (`1p1EmA8cnLauVBqHEcjrwo2rWRIZfS7Sn`); ===================================.txt (`1LqoJBVTCnR9y92hbhaPZ7Ah71dOw5zQv`); WHITE PAPER.pdf (`1aV58rgmoLJNJQVAWrgubYWnOGBzSi9eP`); Gemini_Generated_Image_ecfi5cecfi5cecfi.png (`1uU-DdiGcNbx3JKMrBWUmMZsd_fTFhuOU`); nuevo12.txt (`1fFCHvQuynXTctgUWsHm6tnGpAfUIthf7`); nuevo12.txt (`1HHj7jNslGnB0SCmY3rr8jsj1KvgE9bGa`); Untitled document (`1gAUub3-qIM-KM30OloVV9IYODnmFXwKna33EdFhgoAg`, Google Doc).

### 2.2 "colapso" — 20 resultados (tope alcanzado)

El_Colapso_Universal.mp4 (`1Gw4bVMgAmohVviLIgrkRmqvr-bG6WBsD`); Documento sin título (`1gdbrt14-ZKO1j19-c7Xvd0ZStTgVqFCRh7DRYNUVZms`, Google Doc); Documento de Elán Zainos Corona (`1bTLDA5tlTwFyY1ivA7C1fEZN9Pmvg4zx`, .md); SNT_Colapso_Acoplado_SPEC.md (`1-oy4lFRyXr6aq5n6u6pD__7KvIjqXdgX`); Documento de Elán Zainos Corona (`1I0OfkbXZc2K1tt5bNeGTZIRygS0ndKMe`, .epub); SUDO UNIVERSE v6.0 GOLD MASTER — Libro Completo (SNT v30 + ACO-A + Ley Matroska + Manifiesto 4D) (`1xhRvVdZIJupln8UU1GQc46wH8SfQ4haECxpAD2TEFuU`, Google Doc); marco_teorico_v34.md.pdf (`1hoxQjmXvh0T78cuKttzsW79CmIaldfgi`); files (5).zip (`1nwDJ5myrURYmFs2yaKwFSdUmjIxda3XE`); marco_teorico_v34.md (`1HALGX_VmZYI99CsfQmBYgM2zQvX4HdET`); sudo_universe_v6_0_interactive_book.html (`1zXt0eQftpCE6eE5r8W2MnXzW9jl_0HXh`); Srdo_universe.html (`1Sw9-g95ivZ5QToz0lA_zAqEGazgSwfaW`); gemini-code-1792511279312.txt (`18eOM7Q-R2VqorHm_bKOgFVHD09xhv0xE`); gemini-code-1792511285614.html (`1gUYY2DqPILeTZp4wLHl2Q-Bban5OUjEz`); sudo_universe_v6_0_gold_master.html (`1pzH0rQxluEquVk6arDOt5bhqhDAE1ysa`); snt_ssrn_v33.md (`1FX8sv4U9066Xo2zq2nBqOTf4cxw5uC3L`); Documento de Elán Zainos Corona (`1IeJYL22u83HQx15Oiitbe8S_RjrzqS03`, .md); No, primero formalizamos la fórmula acá..docx (`1_C1wrJsekuoK-IKdO0mhtqF0k61gXda0`); gemini-code-1792493270043.html (`1XC8wWsWJmhagd50q4da82swn2jpfOklB`); No, primero formalizamos la fórmula acá. (`1Q0tdKfR8cBwPwvqhx-utp8qIkBA7FoSFVLtRDic5MIU`, Google Doc); marco_teorico_v34_patch_capa_proyeccion.md (`13b79x4J3PX5X26TkMsXifrLUH13lFNkr`).

### 2.3 "leapfrog" — 20 resultados (tope alcanzado)

versiones-iniciales-leapfrog-dominios.md (`1nzK6XBVmtD81EQxy53trtLL1V5wQXvO5`); finanzas-mundo-snt-valores.csv (`1Io1B4yfG2NBvwF8eEhA1cyYe00iTJJow`); files.zip (`1CAwTi-keitXQgB3jsFDN4NiK0YBxwJvK`); snt-part2-slim.zip (`18PnLD_86gHW9WLQIQPGbM9lxX3U3v3XB`); estado-snt-valores.csv (`1RqCbrrkNVVgi8XTlaS1rOqCLkaqqht1X`); snt_corpus_50_resultados.csv (`1u2qX8hCf-fJxwPZYPXPB5d6S2WA0jRuG`); snt_corpus_50_resultados_v2.csv (`1syofTNpKXDvdlVB4aoABn-r2Y-VyvjN5`); files (1).zip (`1EtOOfMxsSKYQuR2tHPeCZwmHD_0kHFxV`); informe-genomico.md (`1GuVYopNq9tWbRczPvPdLUoEXoS5qQkp8`); real_validation_summary.json (`1gt6ii_XlwFPkm389QT7DhI6Jd4nXrYGv`); snt_english_v22.pdf (`13j1Sq5rgaetUEC3xRBK8mBkRAc9IIn91`); snt_english_v22.docx (`1s2q1D1Po_7OcG3Wklm9-PhaqYYht1J2J`); snt_english_v22.docx (`1inw09YqYD0-UQ2Q9m3IwwGSYkpqLWY32`); snt_paper_regional_economics_en (`1x_FeXpCdyMufnBYK6NRUAbK47rPwe5kxn2WlfkxmOVo`, Google Doc); snt_plos_submission.pdf (`1xmkT127GRXHjDaobiK-VLjyQF7n6ktQN`); PCSY-D-26-00059.pdf (`1xxAK4lAiluOQ97XhlAWyT6UBZXBMzfb5`); snt_english_v23.docx (`1IZ2m4GMEVy80X1X67Xflg99ks8VyTgai`); snt_english_v23.docx (`1AL62YSMKzGMLp8M8pxb2h2vvWsWEGwRH`).

### 2.4 "breach" — 20 resultados (tope alcanzado; ninguno es SNT por contenido)

repository.py (`1PEb366jWnNaSYsv-1EWRf1TwFdAG3hbU`); mantenimiento.py (`156-X_8_MOqV_-CKgdF2ez5jGh0jD0Gdc`); Archivo_000 (`1kKA1zyX098JsxDzo874XbiYVBQjahTEa`, zip); app.py (`1RRHIG20bkNSAo3iACXJWCUWwdF2NL5oY`); diagnostico_v2.py (`1pqjyGoNpmeXLMFSYy4F4YqoQvq4rDvxU`); diagnostico_v3.py (`1wnp_Kxxpc2IuMMu4e9zhEPqwiJHC_Hqw`); launcher.py (`1Oao3NvMrc5HzkogkxZZiADatTeVdiouf`); REPORTE_SEMANAL.md (`1SANC7lYxIHXDA_9ge3I67KdcDLzJt9Yp`); semanal.pdf (`1sjzVTs3LQX7VyzkUZzIq6rr0eSvKz2IB`); implementation_plan.md (`1oIGp1_eXWqqTkokUScLqeONrdSRwduV_`) — estos son archivos del proyecto Sentinel/DeamonX, donde "breach" es brecha de seguridad, no término SNT; Oye, no le puedes poner un menú así de opciones, a... (`1SOueSDmKAf099s6h6IXzOGfR5yWfcQgHx-b-6L7C85s`, Google Doc); files (3).zip (`1uz_OlgkysKpOlMLGCGS6hcEfygUgAWOP`); schema_v11_RESTORE.py (`14vDhP65aFIzKdG9BMjvHhPPr32ncHc0k`); 5617C2BB77122AC13DC0FB65336A8386EC872F9E (`1QXBJPml31IRh2MT6nnzkxcIjfPJ-UYTV`); AUDITORIA_VEREDICTOS.md (`1gPn1_8ZgAONOhdvNH1rcGFoYtnZFwpTZ`); REPORTE.md (`1I8eg7aw9ipJGrlKfE9OAP3vp2mlyiDEZ`); REPORTE_EJECUTIVO.md (`1hYolP-7e29GCB5mn0a4G_olWWuRtnM0F`); reporte.pdf (`1iA5mFXj6qtw0_tflGAwN_vPuwA6gj2nz`); Ejecutivo.pdf (`1LXxSiIQQXTVp92_aVtSIL_6sdWMa47wH`); TEORIA_ATRAS_ADELANTE.md (`1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg`).

**Conclusión "breach":** el único archivo SNT que lo contiene es TEORIA_ATRAS_ADELANTE.md (y AUDITORIA_VEREDICTOS.md, del mismo frente de auditoría de noviembre 2026). En los manuscritos v22/v23/PLOS/PCSY hay **0 ocurrencias** de "breach" (verificado por grep en el texto extraído, §3.5).

### 2.5 "switchover" — 20 resultados (tope alcanzado; ninguno es SNT por contenido salvo la auditoría)

overlapping_marker_spiderfier.py (`1So0odedRJrQHsvFwbklejOpz0p2xG4ob`); data-guard-concepts-and-administration.pdf (`1a9DVsCDeJC7pFMWlV-m8G88JNkWDZTaT`, manual Oracle Data Guard); E48552-08.pdf (`1C24mSJikDucfFsJ0MXRC0ybzGIxSu-2t`, manual Oracle); TEORIA_ATRAS_ADELANTE.md (`1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg`); AUDITORIA_VEREDICTOS.md (`1gPn1_8ZgAONOhdvNH1rcGFoYtnZFwpTZ`); VERIFICACION-DOBLE-LLENADO-2026-11-10.md (`1fZoRvmgeagsqftG6kIZHK34co7JdhEyI`); GLOSARIO-TERMINOS-SNT-2026-11-10.md (`1T8D0RHRq3Qa9cXsU21Il6LBFuQK9uDgr`); NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md (`1BaSm-cajRy1vn6JT_dZS60T2fb1hsuO-`); QUE_DICEN_LOS_PAPERS_SNT.md (`1SMKllAtEc1d_RY8GLmtbt0Es5Eo5JSzS`); REPORTE_ESTADO_SNT_2026-11-09.md (`1JTUfM1Wm6nyLfHbFy7WorSOYgy8gj2uN`); VariableType.cpp (`11s5wyOAIGdVCepRAkr9LRT935D6PlVtl`); INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md (`1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB`); taxonomia-por-dominio-llenada-2026-11-10.md (`1ni8bqgJiBnuCdYpwEaNgax5XDiKwbftA`); AUDITORIA_C01_C14_C15_2026-11-10.md (`1BZXGRYnJBPFn87soYRqVxrf3ioEcEiC2`); ebs-122-maa-whitepaper-4258573.pdf (`1Hys2usVJ_cv_vxsWkeBRnutqjrMAZVr7`, Oracle MAA); alloydb.v1.json (`1n0eKHHVQhOCMVAgaFVsVGNgX4P4jRBwX`); alloydb.v1beta.json (`1a7EXflEZy-zpenYdHDn9sb3pmrGKkXFL`); alloydb.v1alpha.json (`1ZdguNzpbx8quYnF6JAG1k94kVz1Lz2R3`); oracledatabase.v1.json (`1oh0nec5FenuN3s44e_3bC-61D8oDMb4B`); _histograms_impl.py (`1GEjGvQdf7qCEB8HOQPMVQQV9ObFbby9n`).

**Conclusión "switchover":** fuera de la auditoría de noviembre 2026, los únicos hits son manuales de Oracle Data Guard — coherente con el origen de la analogía (campo DBA de Elán), no con un término presente en los manuscritos SNT. En v22/v23/PLOS/PCSY: **0 ocurrencias**.

### 2.6 "muro" — 20 resultados (tope alcanzado)

Archivo_000 (`1kKA1zyX098JsxDzo874XbiYVBQjahTEa`, zip); repository.py (`1PEb366jWnNaSYsv-1EWRf1TwFdAG3hbU`); launcher.py (`1Oao3NvMrc5HzkogkxZZiADatTeVdiouf`); REPORTE.md (`1I8eg7aw9ipJGrlKfE9OAP3vp2mlyiDEZ`); diagnostico_v2.py (`1pqjyGoNpmeXLMFSYy4F4YqoQvq4rDvxU`); reporte.pdf (`1iA5mFXj6qtw0_tflGAwN_vPuwA6gj2nz`); Oye, no le puedes poner un menú así de opciones, a... (`1SOueSDmKAf099s6h6IXzOGfR5yWfcQgHx-b-6L7C85s`, Google Doc); diagnostico_v3.py (`1wnp_Kxxpc2IuMMu4e9zhEPqwiJHC_Hqw`); **muro-5-eventos.md (`1K8Zj_ajCNG2Ae1aHJAZcxF4o_IWSLm9d`)**; muro_curva.py (`1qIm83kmNev_DYyXuCdU2G5JOmhFZJg7Z`); fig5_muro_5_eventos_honesto.png (`1ejR7N066RAzQy8XwXCD0t9VJK80WsQZS`); muro_tabla.csv (`1SE8nBNlujXM8UE2DENIeA37SaN3yP2qw`); **muro-5-eventos (carpeta, `1-PsZGPE-eDIitGFWUSOFsDF3Ghs-bK5g`)**; REPORTE_EJECUTIVO.md (`1hYolP-7e29GCB5mn0a4G_olWWuRtnM0F`); Ejecutivo.pdf (`1LXxSiIQQXTVp92_aVtSIL_6sdWMa47wH`); mantenimiento.py (`156-X_8_MOqV_-CKgdF2ez5jGh0jD0Gdc`); diagnostico_apis.py (`1uuB6tp3tJnz9rH732CgzdoE5WomjL6Dw`); implementation_plan.md (`1oIGp1_eXWqqTkokUScLqeONrdSRwduV_`); app.py (`1RRHIG20bkNSAo3iACXJWCUWwdF2NL5oY`); files (3).zip (`1uz_OlgkysKpOlMLGCGS6hcEfygUgAWOP`).

**Conclusión "muro":** los hits SNT son `muro-5-eventos.md` + carpeta `muro-5-eventos` + sus artefactos (curva, tabla, figura). El resto son archivos Sentinel/DeamonX ("muro" como firewall). No se descargó `muro-5-eventos.md` en esta tarea (fuera de la lista de nombres pedida; se anota como hallazgo para el siguiente paso).

### 2.7 "UNO" — 20 resultados (tope alcanzado; término demasiado genérico, sin valor discriminante)

FB_IMG_1486836133686.jpg (`1GGJwzhZAZvSPW2wLDSfWDOJDvjIZM-6VYg`); guion-video-largo.txt (`1paELmEXE0Tp4yuSK7kW1FMUfQ9u6v5le`); guion-video.txt (`1XntlzFnx4e-d5cS_XPw-wrljuINyDDcU`); puntos_vistos_hoy.md (`1fi7heEY-pRyLr9BHiPin__HKcvVGjfHg`); Gleick-Caos_LaCreacionDeUnaCcia.pdf (`1Ih01I31rRMX9wCQg-cn_XlfhfRV9hcvU`); Descifrando_el_código.mp4 (`1MSRYLHk4ZgKTt7UGgynR6dtYtqIzicnj`); files (5).zip (`1nwDJ5myrURYmFs2yaKwFSdUmjIxda3XE`); seg-c9a.txt (`1B5fzZqdhQWYB65xFt9ppQFJx9NQbynl2`); FB_IMG_1485058618181.jpg (`1CK1otGw-uZMpbUNkWjrOY2UfOQ-8xUlbzg`); script-v2.txt (`1a2INTNlLM-pmdvmQ7EXhhouCwEy_3011`); bluesnarfer.7z (`1H6SbGdZYBlXfM-5EMLNC5LRbca80dU6T`); Sincronicidad-PDFDrive.com-.pdf (`1-9pF3VXsVmVbRBlZ8MgGAzZfFhd39pK4`); BITACORA 1RA REUNIÓN_recuperado_.docx (`14a0Ouvab3eSaAxSRux6w91MsAKpB1LIt`); Tlaxcala__La_ciudad_programada.mp4 (`1tZziDMlYBc1kU610Tp48XVEA9vrsuTh0`); seg-c5c.txt (`1zWPQl6jfwid2YksWDXdwaTxNmCuadEq3`); seg-c4.txt (`10SaH3II-a74RJ1e3-C5w_kP2S-422TBH`); marco_teorico_v34.md.pdf (`1hoxQjmXvh0T78cuKttzsW79CmIaldfgi`); sudo_universe.mp4 (`16f95ghstbFX0ZavvBaA7-pL_lA7XOYYj`); marco_teorico_v34.md (`1HALGX_VmZYI99CsfQmBYgM2zQvX4HdET`); FB_IMG_1485756942782.jpg (`1EaC3VyR6gDjZvACG6wkHsjEz5MVPaNK3dQ`).

**Conclusión "UNO":** búsqueda no discriminante (coincide con la palabra común "uno" en cualquier texto). Ningún resultado de los 20 es identificable como el "UNO" de la adenda de TEORIA_ATRAS_ADELANTE.md ("¿modo uno, primer evento, o lado bueno? — POR CONFIRMAR"). El término "UNO" como concepto SNT **no está** definido en ningún manuscrito leído.

### 2.8 "cinético" — 13 resultados (NO se alcanzó el tope de 20)

back.py (`1pLcqiDPeuqk3Jdr8E5E_zDC5Pygzy6OQ`); back.py (`1hMqBXS7XXBrIW_7qCpK5l9XLAaxdCIJo`); multi3.py (`1XaeuH3tTH8GZe1oGzNlnICdpMiVtp6zR`); multi3.py (`1a7iYvg_dWs5by93YPh0G4EZNWY_dYiTd`); main.py (`1TBp49j_dQtCEk4g3z84mn2Ep5xjKGtr1`); VERIFICACION-DOBLE-LLENADO-2026-11-10.md (`1fZoRvmgeagsqftG6kIZHK34co7JdhEyI`); AUDITORIA_TAXONOMIA_CHECKLIST_2026-11-10.md (`1up-9YYohrc9kMi28ioBZMD7poQ2qzRnV`); TEORIA_ATRAS_ADELANTE.md (`1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg`); base geo.docx (`1tv9p_ILvtVnRjfkhHbfHXHnzFGStHXEF`); INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md (`1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB`); GLOSARIO-TERMINOS-SNT-2026-11-10.md (`1T8D0RHRq3Qa9cXsU21Il6LBFuQK9uDgr`); propuesta-D01-D02-2026-11-12.md (`1jploTQNJpYkRTGCEEkCMpHfkc1-OALu5`); NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md (`1BaSm-cajRy1vn6JT_dZS60T2fb1hsuO-`).

**Conclusión "cinético":** solo 13 hits en todo Drive, y todos los SNT son documentos de la auditoría de noviembre 2026. "Cinético" **no está** en ningún manuscrito v22/v23/PLOS/PCSY (0 ocurrencias verificadas por grep). Coherente con TEORIA_ATRAS_ADELANTE.md §(c): "«Energía cinética» tiene 0 ocurrencias en el repo".

### 2.9 "tela de incertidumbre" — 20 resultados (tope alcanzado)

documento_tela_incertidumbre_y_checkpoint.md (`1rcU46GMjzHKSWeJ9yGnkSalrKsiqGDsw`); documento_tela_incertidumbre_y_checkpoint 1.md (`1MINxHNZsogE-RlIAlspb-Lwu-tVTnhyA`); prueba-tela-incertidumbre.md (`1-znB-XelOa7y_OilzpPcbrkpSyjxhPjt`); ueno-tela-incertidumbre-tendencia.png (`1XUB26Pr7cZEmotQgmf0X1SpSGBevcI7a`); prueba-tela-incertidumbre (carpeta, `1G3sOt0FBr7A176IWxRrfRvjzL7e1aAf9`); ueno-acoa-tela-cimatica-incertidumbre.md (`1bCtwlfTLMkJec2-IshLasqso_S_kRySI`); tela_de_incertidumbre.py (`14cecwpc4rodXDVHdZW_eW3ER1iHAEPOO`); TELA_DE_INCERTIDUMBRE_2026-10-21.md (`1UToaf4_uKD-wPmjqKPp7YLSaNqeuv667`); tela_de_incertidumbre.log (`1uH9iI6S1hSwsk8hpIk4efn4CnOgW5VI1`); tela_de_incertidumbre.csv (`1QZN7piXvMI_yrm54S8o4skVl9iCmn2Yx`); marco_teorico_v34_patch_capa_proyeccion.md (`13b79x4J3PX5X26TkMsXifrLUH13lFNkr`); marco_teorico_v34.md.pdf (`1hoxQjmXvh0T78cuKttzsW79CmIaldfgi`); files (5).zip (`1nwDJ5myrURYmFs2yaKwFSdUmjIxda3XE`); marco_teorico_v34.md (`1HALGX_VmZYI99CsfQmBYgM2zQvX4HdET`); SNT-v30-micro-patch.md (`1bySwgbHcdR0DVgAwAhC1ffRtF4rppuKG`); claims.yaml (`1m83oxNOkU0l8OelYQYKCPRqfbBba5Im9`); TELA_V2_INTEGRADA_2026-10-21.md (`1rXD5tXmwPh4MWbu2Bg72VnYl_glNofz5`); README.md (`1R-hU8ksMBO13P0LyoiVGoBrGKqDEvRX5`); readme_raw.json (`1gaLLYpju5wsssTbm2r1TwlL10gDyi7-x`); files (4).zip (`100jZG-fBVs88ygV_EX3z5uPahVUTAM2a`).

### 2.10 "cimática" — 20 resultados (tope alcanzado)

files (5).zip (`1nwDJ5myrURYmFs2yaKwFSdUmjIxda3XE`); marco_teorico_v34.md.pdf (`1hoxQjmXvh0T78cuKttzsW79CmIaldfgi`); marco_teorico_v34_patch_capa_proyeccion.md (`13b79x4J3PX5X26TkMsXifrLUH13lFNkr`); marco_teorico_v34.md (`1HALGX_VmZYI99CsfQmBYgM2zQvX4HdET`); mantenimiento.py (`156-X_8_MOqV_-CKgdF2ez5jGh0jD0Gdc`); TELA_CIMATICA_2026-10-21.md (`1gPFdz1OTLr8fRSCEIvlS4p2s4kARFD5C`); Archivo_000 (`1kKA1zyX098JsxDzo874XbiYVBQjahTEa`, zip); Documento sin título (`1pmDumj1HBLs-ZhuPuLQzRSwQbSD7QlFGWSjPqGANatg`, Google Doc); documento_tela_incertidumbre_y_checkpoint.md (`1rcU46GMjzHKSWeJ9yGnkSalrKsiqGDsw`); documento_tela_incertidumbre_y_checkpoint 1.md (`1MINxHNZsogE-RlIAlspb-Lwu-tVTnhyA`); Documento (6).docx (`1eoVXGHXcrOXpeJ7dX1QPnBmhlAayMPm1`); base geo.docx (`1tv9p_ILvtVnRjfkhHbfHXHnzFGStHXEF`); Sentinel_Orchestrator_Jobs.py (`1LTybyixN887GxompDcmYz_GtOvMly85D`); TEORIA_ATRAS_ADELANTE.md (`1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg`); MANIFIESTO.docx (`1rvBwkHSRCv-9JYKRv0fDo8Q2Uk1WEJow`); tela_cimatica.py (`1KQywK83xW-4IaUnaaFBEfqRtKMPdduc0`); 05_BOT_DEAMONX_V28.py (`1cHVvjZNzGn00n6hOCHKwY6x7MkX7bS2c`); files (4).zip (`100jZG-fBVs88ygV_EX3z5uPahVUTAM2a`); launcher.py (`1Oao3NvMrc5HzkogkxZZiADatTeVdiouf`); EVIDENCIA_TERMINOS.md (`1PDRr03qKOzdtuM9RvHRIU2ynaVamK5sp`).

### 2.11 "fricción" — 20 resultados (tope alcanzado)

PREREGISTRO_forma_friccion.md (`1zkfs8L8funeDShYXRJWPvT7hH8zVpcv5`); SNT-v30-micro-patch.md (`1bySwgbHcdR0DVgAwAhC1ffRtF4rppuKG`); files.zip (`1-W44kKnjtW0Mk9Q8_I9DIjBV-kFqgLDC`); marco_teorico_v34.md.pdf (`1hoxQjmXvh0T78cuKttzsW79CmIaldfgi`); files (5).zip (`1nwDJ5myrURYmFs2yaKwFSdUmjIxda3XE`); marco_teorico_v34.md (`1HALGX_VmZYI99CsfQmBYgM2zQvX4HdET`); snt_ssrn_v33.md (`1FX8sv4U9066Xo2zq2nBqOTf4cxw5uC3L`); REGISTRO_sesion_sandbox_2026-09-14.md (`12dBfnqn_Afhioo4wLwwM7a0tsGbKGB-o`); friccion_por_caso_npm.py (`12FAuU3l9WKGYhtlqKF24CiGMoD3mrnex`); PREREGISTRO_FRICCION_POR_CASO_NPM_2026-10-26.md (`1MK5LIew3jGSASqZ3JCBpn_kJ5jQdZ_zO`); FRICCION_POR_CASO_NPM_2026-10-26.md (`1jvYUgWwTCopHhLV79UjYdxJcWRdzxoqA`); npm_followup_cohorte_friccion.py (`1w9dvkGBDhzoMpa9Z7Zt-Z-31Xn1PB3oq`); prueba_friccion_dominios_nuevos.py (`185MZ7pGu1qqvT1AICIw0vsxIP-ql_ZNA`); deriva_forma_friccion.py (`1dHMO1YOkefmUrF5H56vFgL-D4pjmhMVm`); version-32-marco-conceptual.md (`1rwc5SLjyiCxbrEgARw2N6TS8SmMJke2f`); resumen-marco-conceptual.md (`1HvH6f7VxMVFpv17DFtkd_vDT0H9zAv0p`); files (4).zip (`100jZG-fBVs88ygV_EX3z5uPahVUTAM2a`); friccion_dominios_nuevos_casos.csv (`1ceUowU5N3rj5JwCph8vZoCCB5UjZwsLd`); friccion_por_caso_resumen.csv (`1SzV016qqTn07z1iapRSEef5pu9EDhGOL`); friccion_dominios_nuevos_resumen.csv (`15YGIm4sl3x5YOiNeZaeeEBoJ4A_gfr1R`).

### 2.12 Resumen de ceros

**Ninguno de los 11 términos dio 0 resultados** en fullText. Pero dos matices importantes:
- "cinético" dio solo 13 resultados (los demás, 20 = tope).
- "UNO" es no discriminante: 20 resultados, ninguno identificable como el concepto SNT "UNO".
- "breach" y "switchover": 20 resultados cada uno, pero los únicos hits SNT son los documentos de auditoría de noviembre 2026; en los manuscritos de versiones, 0 ocurrencias.

---

## 3. Lectura de manuscritos — definiciones por versión

Archivos leídos (texto extraído): `snt_english_v22.docx` (34,970 B extraídos), `snt_english_v22.pdf` (35,166 B), `snt_english_v23.docx` (35,371 B), `snt_plos_submission.pdf` (28,423 B), `PCSY-D-26-00059.pdf` (41,359 B), `PCSY-D-26-00059_R1.pdf` (96,896 B), `PCSY-D-26-00059R1_changes_highlighted.docx` (39,555 B).

### 3.1 snt_english_v22 (.docx `1inw09YqYD0-UQ2Q9m3IwwGSYkpqLWY32` y .pdf `13j1Sq5rgaetUEC3xRBK8mBkRAc9IIn91`)

Título interno: "Shadow Node Theory v2.2". Corpus: 57 casos, 4 dominios. Seis criterios RC1–RC6.

- **Leapfrog:** "When b < 0, convergence or leapfrog is occurring." (§2, definición operativa por el signo de b). "Leapfrog requires two parallel dimensions: Intrapersonal (DI, mandatory base) and Professional (DP, visible leap). Without sufficient DI, the leap is temporary — the node cannot maintain the new position." Casos documentados: "The first documented cases of successful leapfrog within the Mexican national system are verified: Querétaro (b=−0.155) and Nuevo León (b=−0.058) converging toward Mexico City through dimensional leaps." Y: "That leapfrog is always possible for any node."
- **Colapso / decaimiento:** no hay definición de colapso como eje ni de decaimiento. "Collapse" aparece solo como mecanismo de caso: "Mechanism: physical infrastructure collapse (silting of the Zwin Canal, c.1490)" y en la taxonomía de triggers ("An abrupt trigger — infrastructure collapse, political decree, military conquest — produces irreversible structural change…"). **Decaimiento como concepto: no está.**
- **Disonancia:** no está (0 ocurrencias).
- **Muro de 5 eventos (§6.3 "The 5-Event Wall"):** "A Gradient Boosting Classifier trained on 284 event-type features achieves ROC-AUC = 0.9994 (CV mean = 1.0000, 5-fold stratified). The classifier reveals that users who trigger fewer than five distinct event types have a >90% probability of churning — the 5-Event Wall. This threshold is detectable within the first platform session, making it the earliest possible intervention signal."
- **Luz:** no está (0 ocurrencias). La palabra "light" no aparece.
- **Hub:** "A Hub Node is the dominant component that absorbs the residual productive energy of shadow nodes, increasing its own mass gravitational advantage." "The Central Hub administers the network through continuous extraction of residual energy from Shadow Nodes." "The Hub is practically immovable from inside — displacing it requires redesigning the entire network."
- **Sombra:** "A Shadow Node (or Peripheral Node) is any system component whose productive output is systematically extracted by a dominant hub over time, resulting in progressive divergence of productive capacity."
- **Puente:** no está (0 ocurrencias; "bridge" no aparece).
- **ASI:** operacionalizado con "precision=1.0 with zero false positives" sobre 4,774 usuarios HackerEarth 2026. La fórmula ASI = (δH × α) / F **no aparece en el texto extraído del .docx** (tampoco "δH" ni "Shannon"); solo aparece en el PDF de PLOS (§3.1). Umbral: ASI ≥ 1.0 = soberanía ("normalized so that complete sovereignty (ASI ≥ 1) is rare").
- **Fricción:** índice institucional ordinal 0–3, asignado a priori por dominio (§2.3 "The institutional friction index"): "We assign each domain an a-priori ordinal friction level on a 0–3 scale, fixed before examining the exponents, reflecting the structural resistance to rapid absorption: 0 (none): biological invasion (E1), epidemic growth (E3), where no institutional or immune brake operates during the observed window." No hay campo φ ni Principio de Mínima Fricción.
- **Breach / switchover / tela de incertidumbre / cimática / cinético:** no están (0 ocurrencias cada uno).

### 3.2 snt_english_v23 (.docx `1AL62YSMKzGMLp8M8pxb2h2vvWsWEGwRH`)

Título interno: sigue siendo "Shadow Node Theory v2.2" (el nombre de archivo dice v23, el texto dice v2.2). Corpus ampliado: **502 casos, 11 dominios** (frente a 57 en v22). Añade RC7 y RC8.

Diferencias medibles respecto a v22:
- Hallazgo de triggers invertido: "A preliminary finding from the 57-case corpus had suggested hybrid triggers were fastest (p=0.0098); the 502-case result definitively refutes that artifact of small N." Nuevos valores: "Means: abrupt b=+0.552 (n=128), hybrid b=+0.200 (n=48), gradual b=−0.013 (n=310)" (Mann-Whitney U=24,802, p=1.91×10⁻⁵, n=486).
- Fricción como hallazgo central: "Across all 714 social and biological cases, the Spearman correlation between the a-priori friction index and the case-level exponent b" (ρ = −0.68, p = 2.5×10⁻⁹⁷, en el docx R1; en v23 el texto reporta Kruskal-Wallis H=38.863, p<0.0001).
- ASI con fases calibradas: "The Atomic Sovereignty Index phase thresholds are empirically calibrated: Phase 1 ASI<0.016, Phase 2 ASI 0.016-0.167, Phase 3 ASI 0.167-1.0, Phase 4 ASI≥1.0 (precision=1.0)." — aquí aparece el umbral **0.167** (mediana Intermediate) que luego recalibró el umbral de soberanía.
- El resto de definiciones (sombra, hub, R(t), bandas de b, Muro de 5 eventos, leapfrog Querétaro/Nuevo León) es **idéntico en texto** a v22, palabra por palabra en los pasajes verificados.
- **Disonancia, luz, puente, breach, switchover, tela de incertidumbre, cimática, cinético, colapso-eje, ACO-A:** no están (0 ocurrencias cada uno).

### 3.3 snt_plos_submission.pdf (`1xmkT127GRXHjDaobiK-VLjyQF7n6ktQN`)

Versión PLOS del mismo cuerpo v2.2/v2.3 (corpus 502, 11 dominios, RC1–RC8). Esencialmente el mismo texto que v23.

- **ASI (fórmula explícita, §4):** "The ASI quantifies the degree of cognitive sovereignty of an Atomic Node from observable behavioral data. Formula: ASI = (δH × α) / F, where δH is the Shannon entropy of event-type distribution (normalized 0–1, measures diversity of problems solved), α is the proportion of autonomous events over total classified events (measures initiative), and F is the tanh-normalized coefficient of variation of daily performance (measures internal chaos). The threshold ASI ≥ 1.0 [soberanía]. Classification precision: 1.0000 (zero false positives)."
- **Fricción:** "The institutional friction hypothesis predicts that the primary determinant of b is not substrate or temporal scale but [friction]… In the absence of friction, dominant nodes extract from peripheral ones at rates determined only by their mass advantage, producing b > 1. In the presence of friction, [b ≈ 0]."
- **"Bridge":** 1 ocurrencia, no es término SNT: "The present work bridges these literatures by [formalizing satellization…]".
- **Muro de 5 eventos:** 0 ocurrencias de "5-Event" en el texto extraído (la figura 5 del R1 lo menciona, pero en este PDF no se encontró el término).
- **Disonancia, luz, breach, switchover, tela de incertidumbre, cimática, cinético, colapso-eje, ACO-A:** no están (0 ocurrencias).

### 3.4 PCSY-D-26-00059.pdf (`1xxAK4lAiluOQ97XhlAWyT6UBZXBMzfb5`) — sumisión original

Mismo cuerpo que el PLOS (v2.3.1, corpus 502). "bridge": 1 ocurrencia, mismo uso ("bridges these literatures"). "light": 0. "5-Event": 0. ACO-A: 0. Definiciones de sombra/hub/leapfrog/fricción/ASI idénticas a §3.3.

### 3.5 PCSY-D-26-00059_R1.pdf (`1B0V29W70_ogv4mBzkA6Q37qPQNs_rMja`) y docx con cambios (`17IMxy3GRqYbuDufA6i1_r4NQDYvSYK7F`)

Revisión R1 = **v2.5.0**. Es el único manuscrito que contiene el colapso como eje. Cambios principales respecto a la sumisión original:

- **ACO-A (abstract):** "Version 2.5.0 adds a coupled Orbital Collapse layer (ACO-A): an orthogonal collapse axis (Delta), a hazard layer h(tau), a three-factor taxonomy of collapse modes (friction x trigger x floor/ceiling), and a Principle of Least Friction unifying them, with collapse evidence in five domains (finance, history, crypto, biology, astronomy) from real data. The v2.4.0 corpus replaced the v2.3.1 corpus (502 cases) which contained synthetic values."
- **Colapso — definición:** el colapso es un eje ortogonal a la satelización (b ⊥ Δ), con A(τ) = c·τ^Δ; "Colapso NO es muerte: es un punto de reorganización crítica (bifurcación). Al colapsar, el sistema decae (absorción terminal, lo mide Δ) o da el brinco / leapfrog" (según TEORIA_ATRAS_ADELANTE.md §(a), que cita SNT_Colapso_Acoplado.md §3; en el R1 el detalle de los modos está en el abstract y en la respuesta a revisores, no en el cuerpo principal leído).
- **Fricción — redefinición:** "We propose that the primary predictor of satellization velocity is not substrate or temporal scale but what we call institutional friction — the degree [of] resistance a system has against rapid absorption." Y en la respuesta a revisores: "we now separate the physical-friction (astrophysical) domains from the central [claim]… computed only where 'friction' has a consistent institutional/interdependence meaning." La fricción física (astrofísica) se separa de la institucional.
- **ASI — retracción:** "The precision=1.0 statement is removed. The ASI is now [presented as behavioral application with] held-out ROC-AUC = 0.715." (respuesta a revisores §1.4). El umbral ASI ≥ 1.0 se mantiene como definición de soberanía, pero sin el "precision=1.0".
- **"Light":** 2 ocurrencias, ninguna es término SNT: "In light of the further audit described above…" (frase hecha) y el encabezado "Revised Article with Changes Highlighted".
- **"5-Event":** 1 ocurrencia, solo en el pie de la Figura 5: "Figure 5. Atomic Sovereignty Index validation on HackerEarth: ASI distribution, held-out ROC curve, the 5-event threshold, and churn by sovereignty zone."
- **Disonancia, breach, switchover, tela de incertidumbre, cimática, cinético, puente (como término SNT):** no están (0 ocurrencias). "Bridge": 1 ocurrencia ("bridges these literatures").

### 3.6 Tabla de presencia por término en manuscritos (conteos por grep sobre texto extraído)

| Término | v22 docx/pdf | v23 docx | PLOS pdf | PCSY orig. pdf | PCSY R1 pdf |
|---|---|---|---|---|---|
| disonancia | 0 | 0 | 0 | 0 | 0 |
| breach | 0 | 0 | 0 | 0 | 0 |
| switchover | 0 | 0 | 0 | 0 | 0 |
| luz / "light" (término) | 0 | 0 | 0 | 0 | 0 (2 usos de "in light of" / encabezado) |
| puente / "bridge" (término) | 0 | 0 | 0 (1 "bridges these literatures") | 0 (1 igual) | 0 (1 igual) |
| tela de incertidumbre | 0 | 0 | 0 | 0 | 0 |
| cimática / cymatic | 0 | 0 | 0 | 0 | 0 |
| cinético / kinetic | 0 | 0 | 0 | 0 | 0 |
| 5-Event Wall | 2 | 2 | 0 | 0 | 1 (pie Fig. 5) |
| ACO-A / colapso-eje | 0 | 0 | 0 | 0 | 1 (abstract) |
| fricción (institucional) | sí (§2.3) | sí | sí | sí | sí (redefinida) |
| ASI | sí (precisión 1.0) | sí (fases 0.016/0.167/1.0) | sí (fórmula explícita) | sí | sí (precisión 1.0 retirada; ROC-AUC 0.715) |
| leapfrog (b<0) | sí | sí | sí | sí | sí |

### 3.7 Contradicciones entre documentos (citadas ambas)

1. **Triggers híbridos:** v22: "hybrid triggers … produce faster satellization than purely abrupt triggers (Mann-Whitney U=167.0, p=0.0098)". v23/R1: "A preliminary finding from the 57-case corpus had suggested hybrid triggers were fastest (p=0.0098); the 502-case result definitively refutes that artifact of small N" — abruptos más rápidos (b=+0.552 vs híbridos +0.200).
2. **ASI precision=1.0:** v22/v23/PLOS/PCSY original: "precision=1.0 with zero false positives". PCSY R1: "The precision=1.0 statement is removed. The ASI is now [ROC-AUC = 0.715]."
3. **Corpus:** v22: 57 casos; v23/PLOS/PCSY original: 502 casos; R1: "The v2.4.0 corpus replaced the v2.3.1 corpus (502 cases) which contained synthetic values" — corpus real de 721 casos.
4. **Umbral ASI:** v22/v23/PLOS: soberanía = ASI ≥ 1.0. v23 introduce además las fases con 0.167 como límite Fase 2/3 ("Phase 2 ASI 0.016-0.167, Phase 3 ASI 0.167-1.0"). TEORIA_ATRAS_ADELANTE.md §(b) registra la recalibración HackerEarth 0.5 → 0.167 y NOMBRES-ACORDADOS.md §5 registra el conflicto abierto ">1 vs 0.167" como vigente.
5. **Luz en Finanzas-mundo vs definición de Elán:** informe-finanzas_mundo.md §1 define "Luz: Capital regulatorio (Basilea 8%), capital/activos, provisiones/morosidad, Z-score (distancia a la insolvencia)" y "Sombra: Los sistemas bancarios con señales de decaimiento: mueven el mismo flujo sin pagar la luz". NOMBRES-ACORDADOS.md e INVENTARIO-DOMINIOS.md marcan esa definición como **contraria a la ley del 9 nov** (luz = energía cinética liberada; la fórmula "sin pagar la luz" está RETIRADA). Es una contradicción documento-vs-definición vigente, no entre dos manuscritos.
6. **Muro de 5 eventos:** en v22/v23 es un umbral digital de churn ("users who trigger fewer than five distinct event types have a >90% probability of churning"). En TEORIA_ATRAS_ADELANTE.md §(a) se amplía: "Umbral crítico en dominios digital y genómico: usuarios con <5 tipos de evento distintos tienen >90% probabilidad de churn; en TCGA, 2-5% de pacientes presentan ≥5 eventos hub simultáneos definiendo el 5-Event Wall" y v31 añade 4 trayectorias tipo. El sentido genómico **no está** en v22/v23.

---

## 4. TEORIA_ATRAS_ADELANTE.md — lectura completa y las 13 preguntas §(d)

Archivo: `1NuDLyrYYomyPmgkvdI9BLHk88zWcnLLg`, 54,687 B, carpeta auditoria-terminos, modificado 2026-11-22. Fecha interna: 2026-11-09. Leído completo (981 líneas aprox.).

Resumen de su contenido: §(a) estado actual v2.7.5.1/marco v34 (5 capas, ASI, lectura de b, Muro, ACO-A, 12 axiomas + capa de proyección); §(b) evolución hacia atrás v34→v01 (qué se añadió/retiró/cambió de sentido); §(c) encaje de las definiciones nuevas de Elán (luz, hub/disonancia, decaimiento, fractura, puente/breach/ruptura, enlace efímero, comunicación no se pierde); §(d) 13 preguntas abiertas; adendas (puente mismo nivel, modo 5 eventos al ACO-A, K_max/redistribución).

### Las 13 preguntas §(d), transcripción literal

1. **¿Luz y E_res son la misma cantidad?** Luz = energía que libera cada nodo; E_res = capital/conocimiento/capacidad disponible en el nodo antes de la extracción sistemática (`marco_teorico_v30.md:895`). ¿La luz liberada es el flujo y E_res el stock? ¿La luz es lo que, en su parte residual, absorbe el hub (README:313)?
2. **¿Qué es "cinético" en luz?** Primera aparición del término como energía. ¿Energía del movimiento/cambio? ¿Cómo se mide por nodo y por dominio?
3. **Derivación luz → ASI.** ASI = δH·α/F. ¿Cómo la energía liberada por nodo produce diversidad (δH), autonomía (α) y caos/fricción (F)? Sin cadena, queda como hipótesis de trabajo (cláusula 1, v33).
4. **Hub redistribuye — RESUELTO (Elán, 2026-11-09 ~12:19):** función activa de distribución, como un país a sus estados; NO solo desbordamiento pasivo por K_max. "No compite, extrae" (`marco_teorico_v30.md:843`) necesita revisión.
5. **Disonancia: ¿estado de quién, observable cuál?** ¿Umbral R(t) = 1? Resolver la orientación de R(t) en Ueno (R 0.096–0.24, todo < 1).
6. **Fractura — RESUELTO por Elán (2026-11-09 ~11:15):** no es un desenlace aparte. Es la forma visible del decaimiento dentro de la taxonomía ACO-A (las grietas son el camino de mínima fricción, §5). Queda por escribir en la integración: fractura = grietas por donde el sistema pierde cohesión; el semáforo la ubica entre verde y amarillo.
7. **Breach positivo: ¿en 5 eventos o en 4+leapfrog?** v31 pone el leapfrog en 4 eventos; el breach de Elán es cruzar el muro (5) en cualquier dirección.
8. **¿El salto (switchover) lo puede hacer cualquier nodo?** El repo lo restringe: la ruptura asintótica es exclusiva del Nodo Atómico; un Nodo Sombra completo no puede hacer leapfrog masivo (`marco_teorico_v30.md:827`). ¿El switchover es definición operativa del salto (con R(t) = 1) o analogía pedagógica?
9. **¿La fuerza del entrelazamiento sigue la forma t^b de R(t)?** Si los enlaces se hacen más fuertes con el tiempo, ¿sigue la misma ley de potencia? Hipótesis, no afirmación.
10. **¿Qué es "efímero" en el enlace?** ¿Existe solo mientras los sistemas están juntos? ¿Se ve solo como trayectoria en la tela? Confirmar la reconciliación: puente se crea en conjunción, se rompe en ruptura, no se reconstruye.
11. **Persistencia de identidad en la absorción.** ¿"Formar parte de ese nodo" significa que la identidad del caído persiste distribuida en sus absorbedores? ¿Cómo se mide, y cómo se extiende a la reconstrucción (conjunto ℛ)?
12. **Disonancia en Drive — LEÍDO (2026-11-09 ~11:14, tras conectar Google Docs).** "Autorregulación de Nodos Críticos en Red" (2026-04-26, contexto Fungiverso) SÍ contiene "disonancia": "Disonancia Topológica" — un nodo en -0.5 supera el límite de supresión eficiente del algoritmo UA-SE (-0.45); genera una frecuencia en disonancia con la distribución de ley de potencias (Gamma 3.31); la red deja de enrutarle información crítica y el nodo muere por "inanición" de datos (aislamiento). Sentido DISTINTO de la disonancia SNT de Elán (nodo supera al hub → descentralización de flujos de poder): en el Doc la respuesta es aislamiento/inanición; en la SNT nueva es descentralización. Pregunta: ¿mismo mecanismo en otro dominio, o estado distinto? "V33snt" (manuscrito v33 r33, 75,335 caracteres): CERO ocurrencias de disonancia/luz/puente/fractura/breach/ruptura.
13. **Decaimiento: ¿disonancia → colapso → decaimiento, o disonancia → decaimiento directo?** En ACO-A el decaimiento es resultado del colapso. El camino desde la disonancia no está escrito.

Estado según NOMBRES-ACORDADOS.md §5 y AUDITORIA_TAXONOMIA_CHECKLIST: **resueltas 2** (4 y 6); **abiertas 10** (1, 2, 3, 5, 7, 8, 9, 10, 11, 13); la 12 está leída (sentido distinto, no mezclar).

---

## 5. Los otros documentos de la lista de nombres

### 5.1 informe-finanzas_mundo.md (`1IAWj0Jh02IaN9rp4ClX9C1UTflQTgwxk`, 7,692 B) — leído completo

Plantilla aplicada (definiciones operativas del dominio financiero, generadas por agente snt_agent.py v1.0.0, fuentes Banco Mundial API v2):
- Flujo: "Dinero y crédito: crédito al sector privado (% PIB), crédito/depósitos, morosidad (la parte dañada del flujo), reservas totales (el stock acumulado)."
- Luz: "Capital regulatorio (Basilea 8%), capital/activos, provisiones/morosidad, Z-score (distancia a la insolvencia)."
- Hub: "Los acumuladores de reservas (Nivel 0: China 23.25% del mundo en 2024; Nivel 1: Japón, Suiza, EE. UU., India, Rusia, Arabia Saudita)."
- Sombra: "Los sistemas bancarios con señales de decaimiento: mueven el mismo flujo sin pagar la luz (no provisionan, no capitalizan, dejan crecer la morosidad)."
- Puente: "Corresponsalía bancaria, centros offshore, corredores de remesas — rol definido, NO medido con estos datos (gap)."
- Datos: 154 nodos con serie, 143 reportados (n≥8); b<0 (convergencia/leapfrog): 81; deriva 0≤b<1: 58; banda b≥1: 4; cruces alerta 66, crisis 25.
- Reglas: "b ≥ 1 es banda descriptiva sin clasificar, NUNCA prueba de superlinealidad"; "u = NULL en todos los dominios (Axioma 0). ASI no computable sin datos de eventos conductuales."

**Advertencia registrada en la auditoría (INVENTARIO §3.2):** luz/hub/puente de este informe NO respetan las definiciones de Elán del 9 nov (luz = coste de cumplir la regla, no energía liberada; hub = acumulador de reservas; puente = hub–sombra que cobra por traducir). La desviación no estaba registrada en el propio documento (C-01).

### 5.2 informe-genomico.md (`1GuVYopNq9tWbRczPvPdLUoEXoS5qQkp8`, 3,624 B) — leído completo

Informe genómico TCGA-BH-A18H (motor genomico-agent-core.py v1.0.0-kaggle, Z umbral |Z| > 2.5, base 51 pares, 14 hubs, 11 cromosomas; genes 59/60, falta PI3K; F = 0.1118).
- Nivel 1 confirmados (10): 2 LEAPFROG (Lung_Adenocarcinoma EGFR→STAT3, Z=38.0105; Renal_Cell_Carcinoma PTEN→AKT1, Z=3.6144), resto SATELLITE_CAPTURE o HUB_COLLAPSE.
- Nivel 2 huérfanos (13): todos tipo LEAPFROG (p. ej. EGFR→GRB2 Z=67.3279, R_paciente 59.96556 vs R_sano 2.0703).
- ACO-A (6 hubs): modos Floor_Arrested, Cracquelure_Decay, Catastrophic_Cliff; Δ = "N/A (snapshot)"; absorbedor "unknown" en los 6.
- Round 2 (8 casos): medias confirmados 5.50, huérfanos 12.75, ACO-A 2.50.
- Nota de verificación: huérfanos 13 (post-fix); el JSON de referencia lista 14 incluyendo NRAS→PI3K (Z=-5.5833), falso positivo pre-fix (commit 28450d5).
- **Definiciones de leapfrog/colapso/disonancia/luz/hub/sombra/puente/ASI/fricción como texto: no están** — el informe usa LEAPFROG / HUB_COLLAPSE / SATELLITE_CAPTURE como etiquetas de tipo, sin definirlas. "Leapfrog" aquí es una etiqueta de clasificación genómica, no la definición b<0 del paper.

### 5.3 NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md (`1BaSm-cajRy1vn6JT_dZS60T2fb1hsuO-`, 40,239 B, 293 líneas) — leído (grep completo + secciones clave)

Registro de nombres acordados con Elán (6 nov, chat 61e8d7ad) y definiciones vigentes del 9 nov. Puntos clave ya citados en §3.7 y §4. Definiciones vigentes (§4, textual):
- Luz: "Energía cinética que libera un sistema complejo / nodo en movimiento que no está en decaimiento ni entró en ACO-A. Refinamiento: es la energía que libera cada nodo individualmente." **ASI CREA luz, nunca al revés.**
- Hub: "Distribuye/redistribuye energía activamente entre TODOS sus nodos (como un país a sus estados)."
- Puente: "Conexión/comunicación DE INICIO entre dos nodos del MISMO nivel; el link es efímero; se crea en la conjunción, se rompe en la ruptura, no se reconstruye."
- Sombra (fórmula): "mueve el mismo flujo sin pagar la luz" **NO sobrevive**; se reescribe.
- Fractura: forma visible del decaimiento dentro de ACO-A.
- Breach/ruptura: cruzar el Muro de los 5 Eventos (positivo o negativo).
- Semáforo: fractura entre verde y amarillo; puente = amarillo; ruptura = rojo; switchover = cambio de fase.
- "UNO" sin confirmar (¿modo uno, primer evento, o lado bueno?).
- Sin definir (29 términos, inventario §4.2): disonancia, decaimiento (camino), enlace efímero, "UNO", switchover, etc.
- Conflictos abiertos: ASI >1 vs 0.167; Querétaro leapfrog vs "convergencia gradual"; leapfrog nace en v2.0 (2026-03-19), no en v1.0; Muro entra en v30.

### 5.4 AUDITORIA_TAXONOMIA_CHECKLIST_2026-11-10.md (`1up-9YYohrc9kMi28ioBZMD7poQ2qzRnV`, 18,349 B, 112 líneas) — leído (grep completo)

Checklist del auditor con las 10 reglas duras (§2): no mezclar ruptura con modos/eventos/trayectorias; no presentar fractura como desenlace aparte; no invertir ASI→luz; no definir luz como coste; no definir hub como concentrador; no definir puente como hub–sombra/persona/cobro; no usar la sombra de plantilla; no responder las 10 preguntas §(d) por suposición; no atribuir a Elán lo que no dijo. Veredictos C-01/C-14/C-15 PASA (2026-11-10 ~21:00).

### 5.5 INVENTARIO-DOMINIOS-PARAGUAY-2026-11-10.md (`1RVOEdZsUOKX9UDLS7le8zMn34dRxjUXB`, 53,419 B) — leído por grep (luz/puente/hub) + secciones §0, §3.1–3.3

Inventario por dominio con veredictos luz/hub/sombra/puente (MAL/BIEN/GAP). Claves: luz GAP en los 11 dominios del corpus; puente GAP en los 11; ACO-A luz PARCIAL→GAP; Finanzas-mundo y Estado con plantilla llena pero definiciones contrarias a la ley del 9 nov; Salud sin hub ni sombra (D-01); Energía solo con luz (D-02); Medios sin medición de sombra/puente (D-06).

---

## 6. Lo que NO se pudo leer y por qué

1. **Google Docs nativos (mimeType `application/vnd.google-apps.document`)**: el mecanismo autorizado (`drive files get` con `alt=media`) no exporta Docs nativos, y el conector de Google Docs no está conectado en este entorno. No leídos:
   - `snt_english_v22` (`1C01Pak040xgJP3TSs8-NaT_ChUTdkaja94GDstRgyps`) — pero su contenido está cubierto por el .docx y el .pdf del mismo nombre, leídos.
   - `snt_english_v23` (`19QzFWV5nDpiTQj_MdArdDDipl-IVdGLT_YmqSYZnP84`) — cubierto parcialmente por el .docx leído (mismo tamaño de texto, 35,371 B); el Doc nativo puede diferir, no verificado.
   - `snt_paper_regional_economics_en` (`1x_FeXpCdyMufnBYK6NRUAbK47rPwe5kxn2WlfkxmOVo`) — **sin cobertura alternativa**: no existe .pdf ni .docx con ese nombre en Drive. No se pudo leer nada de su contenido.
   - `Autorregulación de Nodos Críticos en Red` (`1lWoMktnz1qnYZaAeqTVfYWcO-_-AQ2UDgs2B7Xx5z0k`) — contiene "disonancia" según fullText; no leído en esta tarea, pero TEORIA_ATRAS_ADELANTE.md §(d) 12 registra que SÍ fue leído el 2026-11-09 tras conectar Google Docs, con la cita de "Disonancia Topológica" transcrita allí.
2. **Manuscritos v27 / v30–v34**: no se encontraron por nombre en Drive con los términos pedidos. El marco v34 existe en Drive (`marco_teorico_v34.md` `1HALGX_VmZYI99CsfQmBYgM2zQvX4HdET` y `.pdf` `1hoxQjmXvh0T78cuKttzsW79CmIaldfgi`, aparecidos en fullText), pero no se descargó ni leyó porque no estaba en la lista de nombres de la tarea; sus definiciones se conocen solo por las citas de TEORIA_ATRAS_ADELANTE.md.
3. **`muro-5-eventos.md` (`1K8Zj_ajCNG2Ae1aHJAZcxF4o_IWSLm9d`)** y carpeta `muro-5-eventos` (`1-PsZGPE-eDIitGFWUSOFsDF3Ghs-bK5g`): hallados por fullText "muro", no descargados (fuera de la lista de nombres pedida). Quedan como siguiente paso obvio.
4. **Búsquedas fullText con tope de 20**: 10 de 11 términos llegaron al tope; las listas del §2 son los primeros 20 resultados, no el total. "cinético" (13) es el único conteo completo.
5. **Fórmula ASI en los .docx v22/v23**: el texto extraído de `word/document.xml` no contiene la fórmula ASI = (δH × α) / F ni "δH"/"Shannon" (puede estar en una tabla/figura no extraída por ese método, o no estar en el .docx). La fórmula se cita solo desde el PDF de PLOS (§3.3), donde sí aparece explícita.

---

## 7. Síntesis: cómo cambió cada definición entre versiones

| Término | v22 (mar 2026) | v23 (mar–abr 2026) | PLOS / PCSY orig. (v2.3.1) | PCSY R1 (v2.5.0) | v27/v30–v34 (según TEORIA_ATRAS_ADELANTE.md, no leídos directamente) | Definición vigente Elán 9 nov 2026 |
|---|---|---|---|---|---|---|
| Leapfrog | b<0; DI+DP; Querétaro/Nuevo León | idéntico + fases ASI | idéntico | idéntico | Entra formal en v2.0 (2026-03-19); en v01 solo casos históricos; v31: leapfrog como canal alternativo (Ax-M1–M4), 4 trayectorias del Muro | Salto = cruce del Muro positivo; switchover (¿R(t)=1 o analogía? — pregunta 8) |
| Colapso / decaimiento | Solo "infrastructure collapse" como trigger | igual | igual | **Eje ortogonal Δ, A(τ)=c·τ^Δ; hazard h(τ); 3 factores; Principio de Mínima Fricción** | ACO-A §3: colapso = bifurcación: decaer (Δ) o brincar; 5 modos (fricción × trigger × piso/techo) | Decaimiento = rama terminal del colapso; fractura = su forma visible |
| Disonancia | no está | no está | no está | no está | no está (0 en repo/libro) | Nueva: nodo supera al hub → descentralización; sin observable fijado (pregunta 5) |
| Muro 5 eventos | §6.3: <5 tipos de evento → >90% churn (digital) | idéntico | solo pie Fig. 5 (R1) / ausente (PLOS) | pie Fig. 5 | v30: entra el término; v31: 4 trayectorias (0→5, 0→4+leapfrog, 0→3, 0→2); TCGA 2–5% pacientes ≥5 eventos | Breach = cruzarlo, positivo o negativo (¿en 5 o en 4+leapfrog? — pregunta 7) |
| Luz | no está | no está | no está | no está ("in light of" solo frase) | 0 ocurrencias en repo; solo metáfora en marco v34:165 | Energía cinética liberada por nodo; ASI la crea |
| Hub | Absorbe energía residual; inmovible desde dentro | idéntico | idéntico | idéntico | "No compite, extrae" (v30:843); redistribución solo pasiva K_max (v30:723) | **Distribuye activamente entre TODOS sus nodos** (resuelto 12:19) |
| Sombra | Producción extraída sistemáticamente | idéntico | idéntico | idéntico | 3 sentidos (Nodo Sombra v2.0; sombra Π_θ v34; 41 sombras de la tela) | Fórmula "sin pagar la luz" RETIRADA; se reescribe |
| Puente | no está | no está | no está | no está | Solo "puente construido" (infraestructura) | Mismo nivel + de inicio + efímero; ER=EPR (libro §1.1) |
| ASI | prec. 1.0; umbral ≥1 | + fases 0.016/0.167/1.0 | fórmula explícita δH·α/F | prec. 1.0 RETIRADA; ROC-AUC 0.715 | Umbral 0.5→0.167 (HackerEarth); "precision 1.0" retirada como tautológica (v2.5.3) | ASI crea luz |
| Fricción | Índice ordinal 0–3 a priori | + hallazgo ρ=−0.68 | idéntico | Se separa fricción física (astro) de institucional | φ postulada, no medida (Axioma 0.1); fricción→b NO MEDIDA (2026-10-26); vigente fricción→Δ (n=6, ρ=−1.000) | φ se opone a la luz (lectura por confirmar, no afirmada por Elán) |

---

## 8. Pendientes para el siguiente paso (no resueltos por esta tarea)

1. Leer `snt_paper_regional_economics_en` (Google Doc nativo, sin alternativa .pdf/.docx) cuando el conector de Docs esté disponible.
2. Descargar y leer `muro-5-eventos.md` + carpeta `muro-5-eventos` (hallados, no leídos).
3. Descargar y leer `marco_teorico_v34.md` / `.pdf` y `snt_ssrn_v33.md` (aparecen en fullText) para verificar directamente las definiciones v33/v34 en vez de citarlas vía TEORIA_ATRAS_ADELANTE.md.
4. Verificar si las copias duplicadas de v22/v23 (.docx en Snt vs Downloads vs files (1)) son byte-idénticas.
5. Las 10 preguntas §(d) abiertas (1, 2, 3, 5, 7, 8, 9, 10, 11, 13) siguen abiertas; solo Elán las resuelve.
