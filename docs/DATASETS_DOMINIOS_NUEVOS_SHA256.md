# Manifiesto de datasets de los dominios nuevos (SHA-256)

Generado el 2026-12-04 por Muse a partir de la copia local; revisado y publicado aquí por Claude. **Los datos no están en este repo**: son 316 archivos, 3 141 373 631 bytes (3.14 GB). Este archivo solo permite verificar que una copia (Drive restringido o re-descarga desde la fuente) es byte a byte la misma.

## Estado

- **Copia en Drive (restringida), subida el 2026-12-04/05.** Carpeta `datasets-dominios-nuevos-2026-12-04`, ID `1b5pisrGP9Zv6xBEDNtdrfhxrlMVySPsk`, dentro de la carpeta SNT. Permisos verificados: un solo permiso (propietario); sin acceso por enlace. Los nombres y tamaños de los 8 archivos coinciden con la tabla de abajo (comprobado en Drive; los SHA-256 de los zip los calculó Muse en local antes de subir).
- **Re-descarga verificada el 2026-12-07** (Muse, desde Drive con `alt=media`): los 7 contenedores coinciden en bytes y SHA-256 con la tabla; la concatenación de las 3 partes de `estado` da `4639718044ee…b004cce` (1 147 750 146 B). No se resubió nada.
- No están en git: GitHub rechaza archivos de más de 100 MB y este repo no permite reescribir historia.
- Procedencia, licencia y fecha de descarga de cada fuente están en los `PROCEDENCIA-*.md` listados abajo; la revisión de licencias está en la sección siguiente: hay conflictos sin resolver y una fuente (OLADE) que no se debe redistribuir.
- Los SHA-256 de los 316 archivos individuales los calculó Muse en local; no se recalcularon desde esta sesión.

### Contenedores en Drive

| Archivo en Drive | Bytes | SHA-256 |
|---|---|---|
| `snt-datasets-energia-2026-12-04.zip` | 3225911 | `6a4908b9e9ac0a56749f765dd7ed1d2fa2a79b2a33d43e4e99bbb1dcc1bb7082` |
| `snt-datasets-estado-2026-12-04.zip.part-00` | 419430400 | `0a2f8b85445f24dbb12bd832d998c107e55cf659439bf5bfe1bf262210461097` |
| `snt-datasets-estado-2026-12-04.zip.part-01` | 419430400 | `b04f070c70076d89f8e40af14c963cbb17720a8775f9a159174db4d8e7f514f5` |
| `snt-datasets-estado-2026-12-04.zip.part-02` | 308889346 | `908f6ff25f6f8f33316465d4ed94fd78257e3e96898c5af6ca40d06f60ea2655` |
| `snt-datasets-finanzas-2026-12-04.zip` | 470303254 | `4e340cfe6816b47e89c4f1a7a9926373a3b70b995a0bd34487f1340255fca839` |
| `snt-datasets-medios-2026-12-04.zip` | 4862596 | `f44da4542d95f6d69d626f04a0a26f208fb43a71f3ef1dc4f18f08791881acc2` |
| `snt-datasets-salud-2026-12-04.zip` | 4049850 | `8905225b2c7069a9e5358e749b467efe944bd3f4ee6269e9290d606e17c3406e` |
| `LEEME_DATASETS_DOMINIOS_NUEVOS.md` | 2503 | (sin SHA) |

Total de datos comprimidos: 1 630 191 757 bytes (1.63 GB). El zip de `estado` (1 147 750 146 B) se subió en 3 partes porque la subida de un solo archivo falló 4 veces (HTTP 500). Para reconstruirlo: `cat snt-datasets-estado-2026-12-04.zip.part-00 …part-01 …part-02 > snt-datasets-estado-2026-12-04.zip`; su SHA-256 debe ser `4639718044ee5def48e844206f0b00fe5f7b74fdd803ec3d6d5e7f0b1b004cce` (calculado por Muse sobre el zip completo antes de partirlo).

## Licencias (revisión del 2026-12-05)

Resumen de trabajo de una revisión de las 12 fuentes (hecha fuera de este repo; **no asesoría legal**; yo no verifiqué las páginas citadas, solo resumo el informe). El veredicto es por fuente y se refiere a **redistribuir los datos descargados** (compartir la carpeta o un zip, o publicarlos), no a usarlos en un análisis. No certifica los 316 archivos uno por uno.

| # | Fuente | Licencia encontrada | Redistribuir |
|---|---|---|---|
| 1 | Our World in Data | CC BY solo para lo producido por OWID; los datos de terceros siguen la licencia de su proveedor | Con condiciones: revisar indicador por indicador |
| 2 | Banco Mundial (WDI / GFDD) | CC BY 4.0 (salvo indicadores de terceros) | Permitida, con atribución y traslado del reconocimiento |
| 3 | BIS (CBS / LBS) | Términos propios, sin CC | Con condiciones: no comercial o sin cargo adicional; citar al BIS |
| 4 | OMS (GHO) | Términos propios (salud pública); `data.who.int` dice CC BY 4.0: **conflicto** | Con condiciones: confirmar con la OMS por indicador |
| 5 | UNICEF (inmunización) | CC BY-NC 3.0 IGO según el pie del sitio; la página legal general exige permiso: **conflicto** | Con condiciones: solo no comercial |
| 6 | OPS / PAHO | CC BY-NC 3.0 IGO (datos); CC BY-NC-SA 3.0 IGO (publicaciones) | Con condiciones: solo no comercial |
| 7 | GDELT | Términos abiertos propios, sin CC | Permitida, citando y enlazando a gdeltproject.org |
| 8 | DNCP Paraguay | CC BY 4.0 (Res. Adm. 3549/2015) | Permitida, con atribución |
| 9 | MEF Paraguay | Licencia de Uso de la Información Pública (Decreto 4064/2015); el Aviso Legal del portal es más estricto: **conflicto** | Con condiciones: verificar a nivel de dataset |
| 10 | OLADE (SieLAC) | Sin licencia de dataset; los términos de la app prohíben duplicar | **No claro: no redistribuir** |
| 11 | DIGIES (MSPBS) / INE Paraguay | Licencia de Uso de la Información Pública (Decreto 4064/2015) | Permitida, con atribución y fecha de última actualización |
| 12 | HubEnergía (BID) | Términos propios, sin CC; solo no comercial | Con condiciones: sus datos vienen en gran parte de OLADE, así que la restricción de OLADE manda |

Uso actual: equipo de una persona (el autor) y sus asistentes de IA, con los datos en una carpeta privada. En ese uso no hay redistribución, así que ninguna licencia bloquea el trabajo; las reglas de abajo aplican desde que se comparta o publique algo.

Reglas que se derivan, mientras no se resuelva lo demás:
- La carpeta de Drive **se queda restringida**. No se comparte ni se publica nada de lo de energía (OLADE, HubEnergía y las series de energía de OWID) sin permiso escrito o revisión de cada serie.
- Cualquier compartición con colaboradores es solo para uso no comercial y con la atribución de cada fuente.
- Pendiente antes de publicar: resolver los conflictos de OMS, UNICEF y MEF, y revisar los metadatos de cada indicador de Banco Mundial, OWID, OMS, OPS y UNICEF.
- Lo que el informe no pudo confirmar: la API V3 de DNCP (se abrió solo la página de datos abiertos), la licencia del dataset de OLADE (hay ausencia de licencia, no prueba de prohibición) y la declaración de UNICEF (se apoya en metadatos de terceros).

## Resumen por dominio

| Dominio | Archivos | Bytes |
|---|---|---|
| `energia` | 4 | 9306533 |
| `estado` | 161 | 2350826351 |
| `finanzas` | 100 | 722634789 |
| `medios` | 8 | 10276701 |
| `salud` | 43 | 48329257 |
| **Total** | **316** | **3141373631** |

## Observaciones

- 9 archivos pesan más de 100 MB (el más grande, `finanzas/bis/raw/WS_LBS_D_PUB_csv_flat.zip`, 365 590 895 B).
- 66 archivos son `.gz` de otro CSV de la misma lista (copia comprimida); el manifiesto los trata como archivos distintos, cada uno con su SHA-256.
- `estado/slim/dncp_2024/contracts_implementation_purchaseOrders.csv` y `…contracts_implementation_transactions_finantialObligations.csv` pesan 2 B cada uno y comparten SHA-256 (archivos prácticamente vacíos); es el único SHA-256 repetido.

## Archivos

Formato: ruta relativa (dominio/archivo), bytes, SHA-256.

| Archivo | Bytes | SHA-256 |
|---|---|---|
| `energia/PROCEDENCIA-hubenergia-olade.md` | 1772 | `1a0b68b2b0d59cb5f647732e8acbd7d89931143959ff58857341686f45717048` |
| `energia/PROCEDENCIA-owid-energy.md` | 1372 | `2585d8da07844a1222e89f73434c7f97681d8112626d0a83c091d7ab9feb22b3` |
| `energia/hubenergia-metadatos-generacion-capacidad-consumo.pdf` | 221501 | `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2` |
| `energia/owid_energy.csv` | 9081888 | `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` |
| `estado/DNCP-NOTA.md` | 5758 | `e929ab031ba9a9ff7675b0d54e5168520438d6e09855f4e9883d08645a2cd266` |
| `estado/PROCEDENCIA-archivo_000_105mb.md` | 4018 | `00b7404b160c4a6f9df4e88d6783bb7334278e98b3f3a92eaa970a543b1e28ab` |
| `estado/PROCEDENCIA-archivo_000_74mb.md` | 3979 | `be58ce98b5a693a19ff94c686f811ed090395129fa001512548b061c03ff8ca5` |
| `estado/PROCEDENCIA-dncp-2022.md` | 2166 | `0737b23d018d266a3943c289759df095b0f903443af28ea6490687d4353ffe8e` |
| `estado/PROCEDENCIA-dncp-2025.md` | 4311 | `ea9c0e47c94dc500e91d45a186d479c55b4cdd860497d03e5fb6c6c066e65520` |
| `estado/PROCEDENCIA-dncp-2026.md` | 4503 | `58ea45d3ac6e5da9c938bd7f880b8f43495303917e829226a370fda985a5f4cb` |
| `estado/SLIM-MANIFIESTO.md` | 50206 | `903df53fd3637df9f7b13c534b5b3b953a67f70eccff082ecc19f943927889a0` |
| `estado/archivo_000_105mb.zip` | 109806574 | `d7e427b30230229dd1ef578533bc40d88f09959a7e0adcb4928bcb18316fdbea` |
| `estado/archivo_000_74mb.zip` | 77924684 | `209ba5cc8261a0ddb227e919f772ca87b445cf7f1329af24b6451a584e5017bc` |
| `estado/dncp-2022-masivo.zip` | 261370913 | `dccd8ebdd382d9884f3802fbf135325761731cc729a3b8cf609352c56da2d75d` |
| `estado/mef-api/PROCEDENCIA-mef-api.md` | 6321 | `7d800ef8ca825665ec261c6d6ca95055be4c3d2c56ad52479955ebcd21afd318` |
| `estado/mef-api/etl_mef_api.log` | 170330 | `cc3a50ccf41ff5275573e0767fe6b3ca1fd8355502d647ad36a346fca1b98d0f` |
| `estado/mef-api/etl_mef_api.py` | 21879 | `1b856b4db846a934e6e926793d32e42ed4f03d30e4ac753e812d6ddeefe11d8a` |
| `estado/mef-api/etl_mef_resumen_2023.json` | 1447 | `a5661c4a484fa1aaaf0e08fe454c8f213be6270e1604fe9bf0d65aa9294fad71` |
| `estado/mef-api/etl_mef_resumen_2024.json` | 793 | `d26968783583e8e94d4446c8a730ffae7a0b610b89355cbcf4d5f6460855602c` |
| `estado/mef-api/etl_mef_resumen_2025.json` | 793 | `169ed775376ae67ac2de9ee87cf48f26b5aa7b9746995d43561d7833779dc55d` |
| `estado/mef-api/etl_mef_resumen_2026.json` | 793 | `17f1240ffc6828715aad42cc467d31984d67b145f17dcfc75b03804eccf2edba` |
| `estado/mef-api/probe_columnas.json` | 4786 | `ee0dedc552e2f0f613071fbc3223774efe5b80a6d316e50783c394bd417cefbb` |
| `estado/mef-api/salida/mef_deuda_saldo.csv` | 75856 | `4dab4497223cf3903de5cf949edf45eafa64caeb92126e20ef73f8c375058414` |
| `estado/mef-api/salida/mef_deuda_saldo_2026-10-21.csv` | 70195 | `a91adf470dc28efb406fc9b44f9ea740b18a2473b41e3887e719df199b99d8a7` |
| `estado/mef-api/salida/mef_pgn_entidad.csv` | 197355 | `eae69ecfcb2709e9a92b0b9c77a42e3f6771da43cdf393b7bd184d7c53721121` |
| `estado/mef-api/salida/mef_pgn_entidad_2023.csv` | 48031 | `1047e45e5da06a2d0b421d5d30b1b92a7bf23d26ec8573bd24aaed91167898bf` |
| `estado/mef-api/salida/mef_pgn_entidad_2024.csv` | 49894 | `2982ff43987452f4498e093750b4e8181de6d16d7d50e0c9486fd37c11203305` |
| `estado/mef-api/salida/mef_pgn_entidad_2025.csv` | 50035 | `cae1f685c3d85803de317e7633123cc638d7f70ae705482bd85b344bf7e4b817` |
| `estado/mef-api/salida/mef_pgn_entidad_2026.csv` | 49767 | `ef1574c82be75659e79751fc981ece2dff94117b78ac3fe284889702fd884dd0` |
| `estado/mef-api/salida/mef_pgn_presupuestapp.csv` | 52304 | `4f8784da86f24f97b562377b0fb5f5e69236a1eca8e9c4bf3e8a117b5aa73de5` |
| `estado/mef-api/salida/mef_pgn_presupuestapp_2023.csv` | 13162 | `551e520e5e07a28e033f57ce2fd5c14b7b9d68538430d1b2604e8dd2788a68af` |
| `estado/mef-api/salida/mef_pgn_presupuestapp_2024.csv` | 13180 | `0e10d328dfc58546e62c8f07e954e803e479dd25a6df241aaab56fa0bb93f85f` |
| `estado/mef-api/salida/mef_pgn_presupuestapp_2025.csv` | 13150 | `ca063bd5edf0912c54fed4e327154fc3608233abcf265eb520938f769af770d1` |
| `estado/mef-api/salida/mef_pgn_presupuestapp_2026.csv` | 13133 | `1212a90e5e050ea703f1385887321102462aa69a6578a46f53b2041253330889` |
| `estado/mef-api/salida/mef_pgn_versiones.csv` | 1403 | `9913f91be6f6098f5fa7f4507d383e1d38c4b500c1c3830d28b3b829d13462a5` |
| `estado/paraguay_dncp_records_2025.csv.tar.gz` | 235603156 | `c6d9e2d8d6d9f83797d768e79a598b10080b648303de65b287b750f0cbb31def` |
| `estado/paraguay_dncp_records_2026.csv.tar.gz` | 138153066 | `6d894405a5f98a3c46e6bd874e75ec0c491a39ac23d6f73d82d6871e73ddcad2` |
| `estado/slim/dncp_2022/awa_suppliers.csv` | 3910771 | `386dcad2367e0579ff7225286f0ee9e56affd5f58aec392605f28dde4b5de8a8` |
| `estado/slim/dncp_2022/awa_suppliers.csv.gz` | 1127742 | `219e16397430eeddfab0a87da07cc3ab405c02b28982453576e607e2696fc986` |
| `estado/slim/dncp_2022/awards.csv` | 4353812 | `6f6227504cd451b91aa4f83a883c2145444f933f9f19845a8354eae3c76580b2` |
| `estado/slim/dncp_2022/awards.csv.gz` | 1014125 | `75ebee287effef9d71b4f9e4c37907b8ece948e18958bc1264666b54fc96ca55` |
| `estado/slim/dncp_2022/bid_det_tenderers.csv` | 498053 | `df74d98315a7ceec11ff4e8ef4a7600f9457933f14088032f1735662abd92417` |
| `estado/slim/dncp_2022/bid_det_tenderers.csv.gz` | 91378 | `bf60e32bc2c5aa5b0a21133acb553362dc9c0c96a704c1e34061d238347a7a7d` |
| `estado/slim/dncp_2022/bid_details.csv` | 364154 | `6e795316d80dad2ae9bc4c6a47d1aa84cd69ca18bc02a779aee5fe2e1e856f78` |
| `estado/slim/dncp_2022/bid_details.csv.gz` | 41010 | `611ff6be222de7fbaf5299656a1261b01d14c290ab3d29b24d57a4130b115ddd` |
| `estado/slim/dncp_2022/con_amendments.csv` | 1058327 | `82c4d32d8de162c15fd611124338d3f37f38b0cbac42199d5039e3a9ddba9a0a` |
| `estado/slim/dncp_2022/con_amendments.csv.gz` | 206479 | `ce718bc9ec833271c815c15221a5f0db0f32e9f5183fcf15ed2e8ac72dbcb60a` |
| `estado/slim/dncp_2022/con_imp_fin_breakdown.csv` | 12043337 | `2e542b7fc543e9639580fb80a47dff86819f07267aa006a54f970153b982f93d` |
| `estado/slim/dncp_2022/con_imp_fin_breakdown.csv.gz` | 1615805 | `229acc62d6fa7a2fa00466533dd381ec773a4b5b023418084e30caed9854659a` |
| `estado/slim/dncp_2022/con_imp_purchaseOrders.csv` | 6297499 | `63295da81c36a9013dff65f808de99b31d65dd35b91fd2e8f1fa021e21476fb8` |
| `estado/slim/dncp_2022/con_imp_purchaseOrders.csv.gz` | 753205 | `53c8a71c88b170bb5d419b32e20e6eee1b55a0d5b7e3e9345efd4c37f9373870` |
| `estado/slim/dncp_2022/con_imp_tra_finantialObliga.csv` | 34975472 | `681fd8cfd2dd2068a0001fb9dc538f3ef15a498c417af226ab395430aff0fb43` |
| `estado/slim/dncp_2022/con_imp_tra_finantialObliga.csv.gz` | 3238104 | `3a05c9904f668754a577fb1172a06b949fa98ca20be8cee93f92d3fe6d7cb765` |
| `estado/slim/dncp_2022/con_imp_transactions.csv` | 52578639 | `dec52a475c2af5e999afde76f309d583ba55035563b584a86df7db4b6c577fe4` |
| `estado/slim/dncp_2022/con_imp_transactions.csv.gz` | 3798772 | `f3340088f69d01d547cafef1ca7952e076da2570fa95b8e3402c0282301479eb` |
| `estado/slim/dncp_2022/contracts.csv` | 5204388 | `852537cc272d9429b93c49131735328d18e34b0a833257329d6071d3e45dd55b` |
| `estado/slim/dncp_2022/contracts.csv.gz` | 1195536 | `632a5d215768dee2474713b4ff6c191c1a760eeacb2b0aad5f6dd93a01c59378` |
| `estado/slim/dncp_2022/parties.csv` | 37441329 | `8cb283d54498c3957b57e5867b34ade35375a80daad3da3d37491b3446f75103` |
| `estado/slim/dncp_2022/parties.csv.gz` | 5450059 | `1a4fa8bbda54835cee85bab44667576b85c5ef8506468994e02b4dc7a3e8984c` |
| `estado/slim/dncp_2022/pla_bud_budgetBreakdown.csv` | 10330135 | `c98f5f1fa499362580b39f6eb9fab1ae4a54937cfbcbf18fe63ad88e2b40989b` |
| `estado/slim/dncp_2022/pla_bud_budgetBreakdown.csv.gz` | 2239933 | `b25bf78d268c0552033058b4e9db86b13ae7e4cd07717560fb787b03b161ca2a` |
| `estado/slim/dncp_2022/records.csv` | 15066675 | `bdfad5c6155a0e83e07683d17e13fa7ee50c13f9d90d5cad8f357ca79ab70d49` |
| `estado/slim/dncp_2022/records.csv.gz` | 3013983 | `f06ebe42215c0e194cc90413aa98e03434002efb9b2ebb6e112fac787ea9d027` |
| `estado/slim/dncp_2022/ten_items.csv` | 152882868 | `a7ce92b4c4d74e3625fc33dc5c1e6b92274881a2b3cb7b44c7e63ca0aa6360f6` |
| `estado/slim/dncp_2022/ten_items.csv.gz` | 21214236 | `699a09a05f04f06d04194ca4694e1821795c4018674c6d8ebef2852941798c94` |
| `estado/slim/dncp_2022/ten_lots.csv` | 16261281 | `6e737409e582b646b618767c8d77b1269eb84a8a1a92800e1c8129b06179c58b` |
| `estado/slim/dncp_2022/ten_lots.csv.gz` | 2957290 | `6214f3136f4d277d03c94d8f94fd4adae5e1544d46c6dbb53eaddb78128ac94e` |
| `estado/slim/dncp_2022/ten_tenderers.csv` | 9268620 | `5368a1136329a3cedc52a034be7a9e90a54cd6f60a9f8810e133d66e8aaedd73` |
| `estado/slim/dncp_2022/ten_tenderers.csv.gz` | 1480899 | `5ab4a66abfb525da6014ca9e9c3dd9803908e01680b046362d70a9f3792260e4` |
| `estado/slim/dncp_2023/awards.csv` | 3542388 | `8abc0994384d78e0812c493698bae25442fecd7fa1120b66026c44fad440b4f9` |
| `estado/slim/dncp_2023/awards.csv.gz` | 650525 | `ae1a266bd2ba1fdb31892564d7c17eed9afda775986e282129fc1bb823c26560` |
| `estado/slim/dncp_2023/awards_suppliers.csv` | 2793948 | `076c8430a687582b571f54d7919c5646ef660d0fabe8063f365a10c4755f7f4a` |
| `estado/slim/dncp_2023/awards_suppliers.csv.gz` | 649591 | `e54f8fdcfe37c182782dbbc59c17e01d9a00db06d67028ff5d98aaa956a6c82b` |
| `estado/slim/dncp_2023/bids_details.csv` | 298512 | `13dc3be5d5916e75ec3d21d013e0966a89408fd1791cfc7f7ec54254bf6dc4eb` |
| `estado/slim/dncp_2023/bids_details.csv.gz` | 39203 | `3c08d4cc350304f903c922bec99490174d326fa35de40b67f0950bdf7e261c64` |
| `estado/slim/dncp_2023/bids_details_tenderers.csv` | 390272 | `a68a0602b1e1d65f37d32cbff20311679776084358bf1ce308bf59e2a88f915c` |
| `estado/slim/dncp_2023/bids_details_tenderers.csv.gz` | 76071 | `2c5411f9a1f8f59def03ff63f4d8d372812cfcd54e7aef173d24f16ddc0be7dc` |
| `estado/slim/dncp_2023/contracts.csv` | 3823880 | `cb3e79697cf01d35057ebc601fd4246fb898f64a7beff98a4a9be0ebc67a280b` |
| `estado/slim/dncp_2023/contracts.csv.gz` | 731727 | `c027b9e1267c6644b09185ae96a253cb0979aee228eb07dd1f230dc447919414` |
| `estado/slim/dncp_2023/contracts_amendments.csv` | 731551 | `2c53cf021ce0df2265158f1f638cbf618d78f0ce423701777e99baef385a4b0a` |
| `estado/slim/dncp_2023/contracts_amendments.csv.gz` | 135405 | `10b8732a0286590a18eeb5997113570a2ab5745f59155405c0edf8d5ad0b119e` |
| `estado/slim/dncp_2023/contracts_implementation_financialProgress_breakdown.csv` | 8436365 | `be0fd3023786c18fc8d9bc2f6150b63e1defd3028ccead8d3ea268e5b41abed5` |
| `estado/slim/dncp_2023/contracts_implementation_financialProgress_breakdown.csv.gz` | 939390 | `2ffe28e221fda8ac204468e0eaf02c01edf12198c9dbcbaf1df743d253d84170` |
| `estado/slim/dncp_2023/contracts_implementation_purchaseOrders.csv` | 8407446 | `a0642e65049d0f0048f1efca4b4ca3bfe9180c3d64548f000780e01bedaa388d` |
| `estado/slim/dncp_2023/contracts_implementation_purchaseOrders.csv.gz` | 833580 | `829ea0cd4638e89aa97323929195c909b6181b5088db6589c83f0065bfeaadb8` |
| `estado/slim/dncp_2023/tender_lots.csv` | 10621692 | `5cb5f0997f51af1684a0927071ce01415ef63910695842d86f081c3528916419` |
| `estado/slim/dncp_2023/tender_lots.csv.gz` | 1768940 | `cb023ef65cc257f33749f7c2c40021dc2ca48375b2d8491efdd9edaba222d6e3` |
| `estado/slim/dncp_2023/tender_tenderers.csv` | 5130389 | `50f4711bd9adf83a6f2634f118d380abce9b1df5f2f78914a0629e988b3d6ec6` |
| `estado/slim/dncp_2023/tender_tenderers.csv.gz` | 784314 | `a15198c88d65d85ac385e272fb01622b842898840eac279c313f41f7c08e3b4f` |
| `estado/slim/dncp_2024/awards.csv` | 4502823 | `ef51a6910c60ad58d274df63cad18c283e11417bcf4e37a1c8dc4a8e780d3d8f` |
| `estado/slim/dncp_2024/awards.csv.gz` | 844148 | `b5b387892ec588c94c7f58b6eb85ac34e4750bf77ae10bd3cafd4c9bd441bd54` |
| `estado/slim/dncp_2024/contracts_implementation_purchaseOrders.csv` | 2 | `7eb70257593da06f682a3ddda54a9d260d4fc514f645237f5ca74b08f8da61a6` |
| `estado/slim/dncp_2024/contracts_implementation_purchaseOrders.csv.gz` | 66 | `2eb8d3e7695e152329b90697e7217e99d077c346e6b0741cfa00a1fb80a359b9` |
| `estado/slim/dncp_2024/contracts_implementation_transactions_finantialObligations.csv` | 2 | `7eb70257593da06f682a3ddda54a9d260d4fc514f645237f5ca74b08f8da61a6` |
| `estado/slim/dncp_2024/contracts_implementation_transactions_finantialObligations.csv.gz` | 85 | `7d1fa484a44602b2316e4c0a4974ddea282ec688c8c48788f1c29ff924e311d8` |
| `estado/slim/dncp_2024/tender_items.csv` | 216741993 | `be7e285d49cc0b771160b361f5cd9c5a30ff4eaba380433a1eae54907e4efc35` |
| `estado/slim/dncp_2024/tender_items.csv.gz` | 26066103 | `ef8844fa26c53d8e145ab3b7586d792faa90bf43df4e0753be357035d3685557` |
| `estado/slim/dncp_2024/tender_lots.csv` | 13802962 | `375c141429c2fbba3f8b6db388dacbf955a7881f4a3f0b498a2d749d51ceb86f` |
| `estado/slim/dncp_2024/tender_lots.csv.gz` | 2550570 | `83a41fc0206613af00fcd48112f8a057b61088adf6730ab37c14bb700960e125` |
| `estado/slim/dncp_2024/tender_tenderers.csv` | 5300380 | `94f88bde77f5b267ef4b46723701c20f8f93b31da2a63a46274bff9866cb027f` |
| `estado/slim/dncp_2024/tender_tenderers.csv.gz` | 887813 | `ff06b2902fa944485ad027094d8185bf897531bca8fa195f0934f3647370e803` |
| `estado/slim/dncp_2025/awards.csv` | 3004542 | `9a1ba12a0c44f5fa63eb400e6dea89eced8a1bf56555aa1a7d2dda0c385a6900` |
| `estado/slim/dncp_2025/awards.csv.gz` | 753053 | `94ec2e783450cd936d5d449baf5abae1c1a897641856bb5b77ddfba87ae05112` |
| `estado/slim/dncp_2025/awards_suppliers.csv` | 2602043 | `702a9649e86dfeb0590d31ce75ac24016dc6279b43c5a575c2bbb643db4b204f` |
| `estado/slim/dncp_2025/awards_suppliers.csv.gz` | 840118 | `4399de71f0b1b845e833c58a8a8f6b9bb5c47cfa1f0819cb7ac20d8ad2407830` |
| `estado/slim/dncp_2025/bids_details.csv` | 357435 | `09d3c99f9ca14b080b636818cd77610dcbe0e4ec3dbc40ea17c911f512624cfb` |
| `estado/slim/dncp_2025/bids_details.csv.gz` | 37712 | `9afb254d8f2dba6680218548e12c74511e2f9a29c4ab2bb8df705bbb07eef9c2` |
| `estado/slim/dncp_2025/bids_details_tenderers.csv` | 1027734 | `d9b3be80527e22788c171aebca2a362dc4da86fdd82fb6c2b94bda5640d3af0c` |
| `estado/slim/dncp_2025/bids_details_tenderers.csv.gz` | 97938 | `171ea00fa8aadcf0953e07d9f6753ee91424a6a4276b43825b51ba6505d68641` |
| `estado/slim/dncp_2025/contracts.csv` | 3352696 | `45073bde25b9d704eb0259f9a09934c660e656589b1a299e9af616cccea0101b` |
| `estado/slim/dncp_2025/contracts.csv.gz` | 839938 | `ecbad61939d46ceaed7ffa45c396847815a65e87ec9414e03786d4e489a3b59f` |
| `estado/slim/dncp_2025/contracts_amendments.csv` | 991707 | `2c7d5d0f9b8960076ca8971a24965e6e959fe98e55012238197ac42890d83536` |
| `estado/slim/dncp_2025/contracts_amendments.csv.gz` | 166690 | `aab2fba7526f685405612b5fecb2922891cfc1e3b6916c30449fd941a4d46adb` |
| `estado/slim/dncp_2025/contracts_implementation_financialProgress_breakdown.csv` | 8872646 | `008d66eef78c21842d47c216a906f42fe839131263d8a9a4158c3e7eb84db2aa` |
| `estado/slim/dncp_2025/contracts_implementation_financialProgress_breakdown.csv.gz` | 1018932 | `e2bae08f85c1827156ce36af9b55da929f54377f1e89df7e0971ce90122c4212` |
| `estado/slim/dncp_2025/contracts_implementation_purchaseOrders.csv` | 5544587 | `0a4bf2acf7b8905c7c80f0f0199608a479fea18458f3b52dca48d4e3484648a8` |
| `estado/slim/dncp_2025/contracts_implementation_purchaseOrders.csv.gz` | 447123 | `ca72895f34de38c959f1bccf8c01192f560ff492ddb5c253f9f71d9f9840ef02` |
| `estado/slim/dncp_2025/contracts_implementation_transactions.csv` | 61587448 | `d6c43aa73658277bb046b4c593e1676f0889ab05332c1ef48bb2c4ffc1727bec` |
| `estado/slim/dncp_2025/contracts_implementation_transactions.csv.gz` | 3875297 | `d43c09f7148d02684b47268344eb5acaf816fe6d9f8e97fabec3633e416ea584` |
| `estado/slim/dncp_2025/contracts_implementation_transactions_finantialObligations.csv` | 41921946 | `2d10d96dac18579bad261cb68b74f391f61454fa5ada6949e639d7ab7c0b2900` |
| `estado/slim/dncp_2025/contracts_implementation_transactions_finantialObligations.csv.gz` | 3704319 | `eeb157cd4d5d92c2bcc47d39f6a3e052a9808629e41857dbb532bc2803207e95` |
| `estado/slim/dncp_2025/main.csv` | 6507677 | `942da4db90c6549610c6df745b2e11bb11baef7d83d3c4b85bd6e49dc5edc12c` |
| `estado/slim/dncp_2025/main.csv.gz` | 1463827 | `ab600631df1b14a3acfef3a248c0395c3f638ed39511c6d63daf5760abbf9e49` |
| `estado/slim/dncp_2025/parties.csv` | 13378955 | `aa9c955c7ddc90a7488961a6873fbfda9fc685f11f1b1bb64a5cc488f1a67f29` |
| `estado/slim/dncp_2025/parties.csv.gz` | 2123758 | `543f203eee4db09bb90461e5ba48f42ba54a2451b1f585ffbd6ebf0ac676df81` |
| `estado/slim/dncp_2025/planning_budget_budgetBreakdown.csv` | 3940607 | `76377c2e39f7cc0d5c0f37bd7fec5292cd03656c4f8d860a66a98e6b0049d835` |
| `estado/slim/dncp_2025/planning_budget_budgetBreakdown.csv.gz` | 731598 | `d38d427bd60b30888fe2f16c80d74641d45f6e595fdeb3ca614cb3365b79cc16` |
| `estado/slim/dncp_2025/tender_items.csv` | 252715419 | `045d09d237f4f6c59571a30087a703638fb03ffd63227486b006c4044e6fb44e` |
| `estado/slim/dncp_2025/tender_items.csv.gz` | 29625331 | `e55e9c5a7945d7883edadeb135fa17c79d6783f3909947b9d9a7dc82a9bb3b9f` |
| `estado/slim/dncp_2025/tender_lots.csv` | 12207901 | `5c93bbbb4e4d87acc12d3153e53d29e4211238a26f807db8ecc377eee2ef17d0` |
| `estado/slim/dncp_2025/tender_lots.csv.gz` | 2587424 | `de6f9aa5164e2fed606fbcdd2ecf36604b0a3af6b5f14f2746cffee00fb89384` |
| `estado/slim/dncp_2025/tender_tenderers.csv` | 4520140 | `d333f34831c72d2e9d37f0c9004a40d59aad3849f091cee021089309033048f9` |
| `estado/slim/dncp_2025/tender_tenderers.csv.gz` | 810700 | `29a8e9a5461ed85c5943a578cb2b3ab5a43a1cf8d66c3a0c36061b6486597ce7` |
| `estado/slim/dncp_2026/awards.csv` | 5877494 | `896c5d85f581741b06dff60daa1e020d1b0be23560ea689dcc8c9978467b18bf` |
| `estado/slim/dncp_2026/awards.csv.gz` | 765908 | `086f726a15df186b42b42b7e836d251d08a4c5bab1dd5326cd031bf76bca6c52` |
| `estado/slim/dncp_2026/awards_suppliers.csv` | 3726859 | `52448e87d29f249e274075dfd006f604010af060e5a76bd5b71b2e447a49faec` |
| `estado/slim/dncp_2026/awards_suppliers.csv.gz` | 483491 | `b871b7961029bf7fa2167cfebc5dbc21e0c4a2ef6f0e72c7d536367dba9f632b` |
| `estado/slim/dncp_2026/bids_details.csv` | 341402 | `8e947f7b1925eaeba74969a8173859297d71f336ddff2d063084b8b69a69d751` |
| `estado/slim/dncp_2026/bids_details.csv.gz` | 30286 | `54bf2b804664d4c0181c4acc2a3b1429bf229d6f67ee31c64434111ffb3d4da2` |
| `estado/slim/dncp_2026/bids_details_tenderers.csv` | 1022383 | `4f2c7b29b4bc8d29ff61613e38640a468a919bb0b09ebd36c9d1beee204b3d8a` |
| `estado/slim/dncp_2026/bids_details_tenderers.csv.gz` | 82783 | `2ffc7f232fb721456f83cfa6c9be4559cbc611a58c9ca4095ef0f07337cb3c51` |
| `estado/slim/dncp_2026/contracts.csv` | 3880001 | `37093df608b692cc7d25abba2915e4dad3484e3956f711ed6416af84d1a7bed7` |
| `estado/slim/dncp_2026/contracts.csv.gz` | 522482 | `1abbc3af6a2bf99efa2766f756575ee8adbdd0f8ce9e09c551dd99ca8330398d` |
| `estado/slim/dncp_2026/contracts_amendments.csv` | 829843 | `8580f92e2ab50fdf6024021cf0dd8ecbdcf72cd5d9438cb665662a27d1b90536` |
| `estado/slim/dncp_2026/contracts_amendments.csv.gz` | 98692 | `078098fc699d8cd5bf529fd8512c826b63831df00689f511f0c83bc1f9391c22` |
| `estado/slim/dncp_2026/contracts_implementation_financialProgress_breakdown.csv` | 9063855 | `0c433faf6d51568f4c2f2d7d074342cd82d19fc53b2636b658bfa8754bfc4d25` |
| `estado/slim/dncp_2026/contracts_implementation_financialProgress_breakdown.csv.gz` | 789513 | `34897a0d8db5029ef0d920637ded82a95ba7cd5e3bf344d89b4b5d9dcc5c7d31` |
| `estado/slim/dncp_2026/contracts_implementation_purchaseOrders.csv` | 4937964 | `8587797daac34bb88452ea4c39f77e23a9b24eb2bb59c7e06623caf79584929c` |
| `estado/slim/dncp_2026/contracts_implementation_purchaseOrders.csv.gz` | 367979 | `7f2f7101099efe2c8bee8b6728176d1eae1c8a08fa8d8dcd92e54b594117450c` |
| `estado/slim/dncp_2026/contracts_implementation_transactions.csv` | 50926891 | `d26e8fd4f79c61406083b1b2f322012c38673140256adf3b6103004ab4a200d0` |
| `estado/slim/dncp_2026/contracts_implementation_transactions.csv.gz` | 2653413 | `1e931838c84f929b5dbd0c541ac46651389b5223b644d9158d3aa4dee071dfd5` |
| `estado/slim/dncp_2026/contracts_implementation_transactions_finantialObligations.csv` | 34851877 | `79e455f89a25a72d682fc0906d70f0d9c3eb48d43fd1cd52c16372776524a424` |
| `estado/slim/dncp_2026/contracts_implementation_transactions_finantialObligations.csv.gz` | 2758951 | `d93849dfb66dc990862e09c5bdc0713f317c024a9f86095b18ba7722d5960074` |
| `estado/slim/dncp_2026/main.csv` | 3270583 | `5c7e01759b2fe6fe217000a4972b5662c431ee8140bf285814bedd6a0d625713` |
| `estado/slim/dncp_2026/main.csv.gz` | 725808 | `092c3a92efbd377442a2ed21f525e5cae723a5a97838f39afa6d5e1c9bf79e8b` |
| `estado/slim/dncp_2026/parties.csv` | 7775740 | `ad1cdd252b189bb122bb3eb824f0d760a241da1ed599b10e685605bf9476a1c2` |
| `estado/slim/dncp_2026/parties.csv.gz` | 1142088 | `159b2d4fd731b98ce3e2365bf8edbeb4d83bf5b84a77d538c25b6a38bd4ead85` |
| `estado/slim/dncp_2026/planning_budget_budgetBreakdown.csv` | 2855847 | `d0986db5e5a88748576f153d70e78fae7073bee8463a368eba0b09c5c4186685` |
| `estado/slim/dncp_2026/planning_budget_budgetBreakdown.csv.gz` | 467846 | `7fcac97bd85a88f76bc97dea08d8d3e3fd2d6c94dd146250126aebf756c40557` |
| `estado/slim/dncp_2026/tender_items.csv` | 151753782 | `3a431fc44d9f8704bd75834acb3341d016bc9f567dfd6829d514cf6b93eb6651` |
| `estado/slim/dncp_2026/tender_items.csv.gz` | 17052092 | `9e577f18ddb9de3a30cbb42057b72da054f95059319ecb6d74dc7864937431ec` |
| `estado/slim/dncp_2026/tender_lots.csv` | 8444152 | `9a87a6cb16a3333d3ecef6358bac6bc2154c29b7185adc71c09a1293e349446c` |
| `estado/slim/dncp_2026/tender_lots.csv.gz` | 1558518 | `c323af6e7216c149be5dc5f4e306f05db1695cd76ef5da32a339e70e0f707761` |
| `estado/slim/dncp_2026/tender_tenderers.csv` | 2491338 | `9865e92d3c54410da5ae061e7b1415fdb198bcd58da9cce8d30b4e8cd358656d` |
| `estado/slim/dncp_2026/tender_tenderers.csv.gz` | 375256 | `2f57e00ff300f7b4b7a3729c9d03b8ac2fdc50e83fbca5712576ed4778c41ed6` |
| `finanzas/PROCEDENCIA-wb-finanzas.md` | 2088 | `f0db43a8cfd8e99978385caec095cc3af7b40f2a2a9b846daf1207dfe8c2f128` |
| `finanzas/banco-mundial-decaimiento-metricas.csv` | 101133 | `cb870ebf69e4d2ad5cf7221609fc0af488e02107e66da9293c5d2f8c54b3feb9` |
| `finanzas/banco-mundial-finanzas-agregados.csv` | 467113 | `fa4cfa93c016f0e1069ea91cc70e75b8315b276d0ecf46c97106260dc7ee16d1` |
| `finanzas/banco-mundial-finanzas-limpio.csv` | 2800477 | `6d7e350c7c6cd063a8809cbd4cc79e5b6f224ca738be5e71fabd79f489dd6720` |
| `finanzas/banco-mundial/PROCEDENCIA-DT.DOD.DECT.CD.md` | 1545 | `3a2527cae625e2735ca5ba98a0271ce535ce5718609f4e0fdc23011360c20296` |
| `finanzas/banco-mundial/PROCEDENCIA-DT.DOD.DECT.GN.ZS.md` | 1530 | `e7f5214275b42397b1524f6151766c21216e6daff71360f9cb9f6454c8529bc9` |
| `finanzas/banco-mundial/PROCEDENCIA-FB.AST.NPER.ZS.md` | 1543 | `af3e5749b6eae99a999d77ee01ccaa39ebee13c49585661cfcbef391c4e9b1ff` |
| `finanzas/banco-mundial/PROCEDENCIA-FD.RES.LIQU.AS.ZS.md` | 1558 | `80161778c23b8ab5b3c477632768d6b7110df8b48a1fd49147fb8261be842b3e` |
| `finanzas/banco-mundial/PROCEDENCIA-FI.RES.TOTL.CD.md` | 1541 | `6012499fa162e5ca8cf858aff9faafdd0022f466d9f7c8185fb493d44efcd5af` |
| `finanzas/banco-mundial/PROCEDENCIA-FI.RES.TOTL.MO.md` | 1533 | `aa7b6b5965b550e50840337637601cda260579df1207f8985e493305df6b77a1` |
| `finanzas/banco-mundial/PROCEDENCIA-FS.AST.DOMS.GD.ZS.md` | 1589 | `502980d29aca0e3655d33ad6b47e4ed695395371478502fdb0139f921035bb03` |
| `finanzas/banco-mundial/PROCEDENCIA-FS.AST.PRVT.GD.ZS.md` | 1557 | `038b273f00c01df02563069ca09af763dd238614dac240286aff02acf0767973` |
| `finanzas/banco-mundial/PROCEDENCIA-GC.DOD.TOTL.GD.ZS.md` | 1551 | `476ea53118f17719423379ddd1453425d25c93d3b67af033285c98ea9d0e9a64` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.DI.01.md` | 1530 | `60573a14d3b537fcf5f71fedd11a63a9e0f939d6360d6b90c635bdb1f6e41788` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.DI.02.md` | 1558 | `d7d3b3a35c55dc3e68aac5267b273537b6ba318f0e2d04e36dd0401bd9ff1b04` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.DI.05.md` | 1538 | `4039a3ebcc47d556ab3c6cb10c5681c9cbd8e789184acbf642e5f58b07903999` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.DI.12.md` | 1604 | `ff4695eb793fc6d9ce107f7053b183ee7693724153e33b50905aedae9e33b518` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.01.md` | 1491 | `cf3c17e2a61eb6732664976aaf6e97720e2f5a63b605c4fb050a03259ccdc204` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.02.md` | 1544 | `00a9478db2bc6a368c951dcbeb55fb059d56140c096c133dcb9525bf6ba0f047` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.03.md` | 1534 | `6f1a350cc654d8b10250932ecb2206e65d2f07c35a241c1fb193be057fb6b8f4` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.04.md` | 1497 | `467e4011114a09021098a09bdad504f7bc49f38b8daff4667c62e87ceec87edf` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.05.md` | 1538 | `71ebc5e814451c70f8263210c6b478ee7265da1af29af5728a5d08fec1364f5c` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.06.md` | 1537 | `7d48e385a7de46c6092687a5fa2479b59ec8a006f4634518610f349821eabe55` |
| `finanzas/banco-mundial/PROCEDENCIA-GFDD.SI.07.md` | 1512 | `076d5a4450bcd3a3bd7de872d7b1c3e51ba4085da43380595e2a59be0511ae7c` |
| `finanzas/banco-mundial/PROCEDENCIA-NE.RSB.GNFS.ZS.md` | 1607 | `8d266e5121800ff8e32abbb788a0673f09c9a2a2e16869911ee8376d7be8ac2b` |
| `finanzas/banco-mundial/PROCEDENCIA-NE.TRD.GNFS.ZS.md` | 1524 | `985ba128868bbf263b3e004424d6617953249014434f71b34d00b096ab8892f6` |
| `finanzas/banco-mundial/PROCEDENCIA-NY.GDP.MKTP.CD.md` | 1477 | `251b3fccb44b93dda5f3fe3b48517f4423321bd2f57f8e2261dc557485ed8f9f` |
| `finanzas/banco-mundial/PROCEDENCIA-NY.GDP.PCAP.CD.md` | 1510 | `2e62ca4af6b76bb7f54603f6ac5c2374b0a566bb302b9a7eb2664302bc9d66e3` |
| `finanzas/banco-mundial/analizar_decaimiento.py` | 11087 | `504b127cbc6d1d1be5bf91cfe79e3f9c3a9c7e21243cf5431acf4354de425300` |
| `finanzas/banco-mundial/banco-mundial-decaimiento-resumen.json` | 572 | `aab46ffbed5b97a3bfe15ec46fc56002f6d1e7dd3dc36e859da55e8965c621dd` |
| `finanzas/banco-mundial/banco-mundial-limpieza-resumen.json` | 4855 | `feff9894e10b51ba8272ef359e22e324237d41feb9c1acd74b5fd1d4564799fc` |
| `finanzas/banco-mundial/csv/DT.DOD.DECT.CD.csv` | 316016 | `cb6164da1eb75d028723e4899965224fc3eb8fe54dad097cf465898a82b6aa9d` |
| `finanzas/banco-mundial/csv/DT.DOD.DECT.GN.ZS.csv` | 344450 | `0badfff58cc8339e298441b47b4928d0d3a7a3d6ee05c03dcad8e818c987f0ef` |
| `finanzas/banco-mundial/csv/FB.AST.NPER.ZS.csv` | 115648 | `36eca210f10adb22788415c07d3053b6798f320672db92f189b25140165f4a98` |
| `finanzas/banco-mundial/csv/FD.RES.LIQU.AS.ZS.csv` | 252214 | `375a8c08503a769e1676ecdc34ae3d8d91885873fad8ffaac088c688f45315ae` |
| `finanzas/banco-mundial/csv/FI.RES.TOTL.CD.csv` | 468375 | `fc09cea0c80dec2b3e622002067e68f90a84edc5fe7797d4937f53b09202ac31` |
| `finanzas/banco-mundial/csv/FI.RES.TOTL.MO.csv` | 503048 | `4743834d6d2e7edd247e84be07fd367f82d6d6691c9857001d0734754b144232` |
| `finanzas/banco-mundial/csv/FS.AST.DOMS.GD.ZS.csv` | 92795 | `3d997aa8e9506d38d947145d5d8b82277a0b3609e8541d80ac7118f514426321` |
| `finanzas/banco-mundial/csv/FS.AST.PRVT.GD.ZS.csv` | 574751 | `c80620b0428ba2c97d2d3569953a88446d53b58233fcf81ae33e40c492ecabc4` |
| `finanzas/banco-mundial/csv/GC.DOD.TOTL.GD.ZS.csv` | 99663 | `0788e728f62e4f90ac14b870755f628d0e6d8d6e9bc3e7f8f47cd607bb406e63` |
| `finanzas/banco-mundial/csv/GFDD.DI.01.csv` | 334294 | `4700d304720ed00799c34ad7b303e5155151150a40b34c8ed867eb7073ce9717` |
| `finanzas/banco-mundial/csv/GFDD.DI.02.csv` | 336600 | `600fbf9ed1a2c2cc80750b4438617ed2718695191e40a1b263193144a83a6525` |
| `finanzas/banco-mundial/csv/GFDD.DI.05.csv` | 331806 | `33f77e6b747fa6862c3ba10e35488ac658e99b96d7e5519eaf6e96cb4c07bde5` |
| `finanzas/banco-mundial/csv/GFDD.DI.12.csv` | 334835 | `43916c6fc40729449a1ea32caa59dc16199b1676b70665732d26eea8caf08d65` |
| `finanzas/banco-mundial/csv/GFDD.SI.01.csv` | 127752 | `87138051a850b549e1ae2ab189c81a896289efadbb98617505d42f80fe159304` |
| `finanzas/banco-mundial/csv/GFDD.SI.02.csv` | 94216 | `563b7d779e6e7daf2361211a647c8ffd08873255406f62ad28e57dcb99316a68` |
| `finanzas/banco-mundial/csv/GFDD.SI.03.csv` | 91506 | `0a3a73c8fb15ff4af32c727afa27296d821d0bcaa465091a90056b62462d72ad` |
| `finanzas/banco-mundial/csv/GFDD.SI.04.csv` | 332277 | `1f7a2d25953ec5aeac195af3de6d0b239fd3bac92114542c8ca7178e7ac875d6` |
| `finanzas/banco-mundial/csv/GFDD.SI.05.csv` | 93586 | `bab3f4258ad8073789376dca4ef96d38c1181562e273b2723ae1a4b65488ac39` |
| `finanzas/banco-mundial/csv/GFDD.SI.06.csv` | 125689 | `0efd646750acad7a8019d40f084fef61a9e98a1ab19b6506cb89a934fb7f69f1` |
| `finanzas/banco-mundial/csv/GFDD.SI.07.csv` | 86769 | `fc7e5c2b98e4e319d2d51ccdfcaca98c883d46412d4880f7f2a09d729a9041aa` |
| `finanzas/banco-mundial/csv/NE.RSB.GNFS.ZS.csv` | 620627 | `eb88bb7c814a2324d10c4af037480eb9c775cbb9fd291215869135f6fe92339f` |
| `finanzas/banco-mundial/csv/NE.TRD.GNFS.ZS.csv` | 600582 | `de6e2b08b973b75e5c6dd42e1b96b1a6791354230760194ce5711a314b7f9913` |
| `finanzas/banco-mundial/csv/NY.GDP.MKTP.CD.csv` | 790956 | `5f5c16337bf024763eeda7cf881f28be3358220fc56f394506dfa078777220df` |
| `finanzas/banco-mundial/csv/NY.GDP.PCAP.CD.csv` | 797892 | `58feac1c6c19b500fff3bb306a2746813a95cd50ff14c71cf635057358de469a` |
| `finanzas/banco-mundial/descarga-resumen.json` | 16301 | `02ac87c39b7c11b1c8f427d62078e934c022175ecb52fc0d96261d28de3f4746` |
| `finanzas/banco-mundial/descarga.log` | 2085 | `8633b590e2bb1b15b64aaeb20320c07409ed04a90fccafc98fa4316ac574dcd7` |
| `finanzas/banco-mundial/descargar_banco_mundial.py` | 9377 | `a1c63d5624e967e9759dcc88bffc50f5db1be5eb1f0854c7b9fdc2369ff7baca` |
| `finanzas/banco-mundial/generar_documento.py` | 25766 | `09e2a2248fb572aedee14f09a51efffd5de9b0316a0cad456d816e2874d996fc` |
| `finanzas/banco-mundial/limpiar_banco_mundial.py` | 7469 | `0b8e2e4b97543fa1ce2d71e15681e0f0069051b85f048e9e8a5ff778f1317e2c` |
| `finanzas/banco-mundial/raw/DT.DOD.DECT.CD.json` | 4402510 | `8355fad4b00ecba8e1408d814373e062bf8a50dc2c71904a59c2145dd39dd04c` |
| `finanzas/banco-mundial/raw/DT.DOD.DECT.GN.ZS.json` | 4216908 | `5f8f29c37b6d9a2b441a857ff6caa52348c258e90eed739f29a8af8aa725f67e` |
| `finanzas/banco-mundial/raw/FB.AST.NPER.ZS.json` | 4429735 | `236b74b0688333e630173ea5e4c865fae385293318b910d182a110fcf6d84a1d` |
| `finanzas/banco-mundial/raw/FD.RES.LIQU.AS.ZS.json` | 4437160 | `4e105c5975fdda958cd0e704a317ad8e315fa89392544c8c490199c9b1bd7b3b` |
| `finanzas/banco-mundial/raw/FI.RES.TOTL.CD.json` | 4401671 | `3408c53facb0a27eb8354d4af759847df62cf24de97b9c68fbcd3c29725bb86c` |
| `finanzas/banco-mundial/raw/FI.RES.TOTL.MO.json` | 4270883 | `0068a86a601f63afb7698e68fba1de1661b5b759f6255587cb72b55055cffeea` |
| `finanzas/banco-mundial/raw/FS.AST.DOMS.GD.ZS.json` | 4578466 | `5e5f8ab1e86ca66ee299158bf3cce03923bd41e71eff1788c10f0ac893e47268` |
| `finanzas/banco-mundial/raw/FS.AST.PRVT.GD.ZS.json` | 4485767 | `77167a954dbd8b4efcd27335e7abb7f58089476b750b444de560e42dafd551c3` |
| `finanzas/banco-mundial/raw/GC.DOD.TOTL.GD.ZS.json` | 4337947 | `fd584e2ee31fccdfbeb5c998cf99b85d3194f944c396dda8a7b27563b6d500e4` |
| `finanzas/banco-mundial/raw/GFDD.DI.01.json` | 3480583 | `7d84a589aa2d01cbdd165e5bed04193d1cd1fc0133dcb8a0013445611429d3aa` |
| `finanzas/banco-mundial/raw/GFDD.DI.02.json` | 3355302 | `f4bbf83ca232a4301b9157e3115a19a944befe2ecdc8b65d5363ebeafdc9b4b1` |
| `finanzas/banco-mundial/raw/GFDD.DI.05.json` | 3215279 | `ab8a8d5b7a20a9f0eacd6a6488eb7e0c8a1926332ecf939bbb84ce3466024cc9` |
| `finanzas/banco-mundial/raw/GFDD.DI.12.json` | 3941022 | `4f9e0ffe7aba5eaa29ca057509e0553fbd168ae505fabdbf4ecc371267978337` |
| `finanzas/banco-mundial/raw/GFDD.SI.01.json` | 2957891 | `9bca0d87d16685498ae34919ca669e274f0245a8a68eae1adf1222a5b3b165a1` |
| `finanzas/banco-mundial/raw/GFDD.SI.02.json` | 3399540 | `afc9b7ce1045b00919eea481c5d80ab673fab2b9b87813f9afe77bf0b9bac620` |
| `finanzas/banco-mundial/raw/GFDD.SI.03.json` | 3232384 | `588e3c7fe8b6364bf99adfd5b3b6aa0a58f1693518b1091ff97d434349c2030a` |
| `finanzas/banco-mundial/raw/GFDD.SI.04.json` | 3257170 | `b648f7c9bbc16b8d55d256910962666f1e4ade5d0c2158f3caa25a5b28a3a466` |
| `finanzas/banco-mundial/raw/GFDD.SI.05.json` | 3495914 | `a0eecc3631d74c6f6325a90fcec5c7824f7cfcb51d53704dbd27673189e5fd3c` |
| `finanzas/banco-mundial/raw/GFDD.SI.06.json` | 3515644 | `38e9c435f8c168799ef8c8cb18b00b6aa3aff3584465820312ba68b695239dd2` |
| `finanzas/banco-mundial/raw/GFDD.SI.07.json` | 3302743 | `4d6c92ac192d1a3e2a93ee43839cce11941fee39d773d55f78c9a56dba55e4fc` |
| `finanzas/banco-mundial/raw/NE.RSB.GNFS.ZS.json` | 4544772 | `c898096e1cabad24fc4f90b19b5259b399687e188f68cf7087a9192b31eda89f` |
| `finanzas/banco-mundial/raw/NE.TRD.GNFS.ZS.json` | 3963255 | `0a0ac7a9bae39a6a71a1685bfa62781c8dbc662f7db318cc83c33719f5c02765` |
| `finanzas/banco-mundial/raw/NY.GDP.MKTP.CD.json` | 4015918 | `7bb4bb87b0e05b39375bd5ab2d745d5ad38584ab1074a1c968b7f98760992f44` |
| `finanzas/banco-mundial/raw/NY.GDP.PCAP.CD.json` | 4213044 | `0a789b6560f2ba7bf20de4eada441d2c37e8cb8e7c876d20feecf874b5ad0c9a` |
| `finanzas/banco-mundial/wb-countries.csv` | 23295 | `720480b848774a594082be21b341020fa1d4f38fb8e80ffaed4bd8ebd31eba62` |
| `finanzas/banco-mundial/wb-countries.json` | 125801 | `6de70e3e7ecb3496d0d3925b3cb6e28951a04eb6fcedfd3b9f87249357a9aa5a` |
| `finanzas/bis/PROCEDENCIA-bis-cbs.md` | 4972 | `abb174c8294a0cf0eeb8ee9180a8018c111a73244437595184d75327c61bac3f` |
| `finanzas/bis/PROCEDENCIA-bis-lbs.md` | 5396 | `9f9f5daa2faa5fae1dbb5a8b6ec80fdd61f2bef1d5c815a2c9c7034d945a7267` |
| `finanzas/bis/bis-cbs-por-pais.csv` | 99386837 | `6a256853c89ebe06957dc8211cfe4e48d23ae39b4f63dba3d0ef19c4e29b08fb` |
| `finanzas/bis/bis-cbs-sector.csv` | 5364210 | `f45ea0babdb1623112db6706e1e57edceda0bcfd67c218bbd0f796e6d3ff8dc3` |
| `finanzas/bis/bis-cobertura.json` | 3028 | `7c3f79638870fac97c388168193d544ad943e11566a072c51d7214408f1a562f` |
| `finanzas/bis/bis-lbs-por-pais.csv` | 2485894 | `b15da26715c42bb7022cd9b1f52beb387bd8960f58cd29da6880f9946a8009d6` |
| `finanzas/bis/bis-lbs-sector.csv` | 2015663 | `1d40d15f1f8aedb14105cab75c5757433892e09bdb4d6800d46099654913006f` |
| `finanzas/bis/bis-lbs-transfronterizo.csv` | 55614649 | `bd8b7206519bd78df51ef62bbfb6cf849b96a8c9c68718b8463a3587afc629e3` |
| `finanzas/bis/bis-resumen.md` | 6535 | `e401fb89076723edf2412022080954aad44ee67a7381c7b47bfa75546e159a14` |
| `finanzas/bis/limpiar_bis.py` | 16903 | `8fb0acaa3856301d9e0c975ee2ea10dcc0927542e0a87b38736400824e873bae` |
| `finanzas/bis/raw/WS_CBS_PUB_csv_flat.zip` | 87127105 | `323b06496b072b82e7a7d0554272bc4e1114244b071b6989ee96d20f96dcec22` |
| `finanzas/bis/raw/WS_LBS_D_PUB_csv_flat.zip` | 365590895 | `7233743b9b13580b804b2037f013b2dd3621a21f08066c0a8faaf95fe0d01098` |
| `finanzas/wb-finanzas-pry-wld-2000-2024.csv` | 19292 | `a424855a696c8d7e18255f7de21f3a13929c1155a2bb98241fae28b122f09056` |
| `finanzas/wb-finanzas-pry-wld-2000-2024.json` | 41188 | `8e843b691833089745f5c18f61d1ddd9861b33dc8cfe52fc233396dd1d839d3e` |
| `medios/20261107060000.export.CSV` | 209640 | `fba2444ac5ce52d8e9aaac8808a7423bec32454dd1a0e278a3ec56e7f29a7a61` |
| `medios/20261107060000.export.CSV.zip` | 32876 | `91f4998efe9f8649756784fca2ce8bf9b1dcd79c48f51ba9aba0d5dbc4e6de9f` |
| `medios/20261107060000.gkg.csv` | 7246369 | `37e0e12a8d9c317c8358079cfff7aca3924a7eb4fb6571f7379adf6b0c69c1d0` |
| `medios/20261107060000.gkg.csv.zip` | 2343149 | `a5d8e3cf0fc40e49c33a4b7f62b01bd75e872a5b0328ccfbf7162d8fafa5a519` |
| `medios/20261107060000.mentions.CSV` | 388084 | `412408721012964aa896bf167c849827d902b0e5f17098339e9f97087ae2f2da` |
| `medios/20261107060000.mentions.CSV.zip` | 53978 | `1491dfc7fdda0ae045119a39db0597dc6929ce30314cf019ad988408542b0084` |
| `medios/PROCEDENCIA-gdelt-20261107060000.md` | 2286 | `83aa326be76b2f2f118a4ed88ad365edcb506fed149c15502458628edd8dfeb2` |
| `medios/lastupdate.txt` | 319 | `3772ee8e7e6ff3add281a682ce96a43b7625bb72d88c6913cd3848be32141895` |
| `salud/PROCEDENCIA-digies-establecimientos.md` | 1758 | `1b6e956115daeb8b55a71b18dd6fa31f5fa5842c8592d24968a19c7dede6d6eb` |
| `salud/PROCEDENCIA-gho.md` | 3465 | `76f6976f7e34407c66fb23576a6d26f2aa382b351b78eb496bce67f0849e62ff` |
| `salud/PROCEDENCIA-owid-salud.md` | 2660 | `f2e6968f1070693be3538c5efb9de071cf4490689570ec4add20d440631f37cc` |
| `salud/PROCEDENCIA-unicef-inmunizacion.md` | 2520 | `0a1a9d0c6928783ce357c5ae2ebd08e39fd942f084d91f2f6dc3d5d486d6be4e` |
| `salud/PROCEDENCIA-wb-salud-multipais.md` | 3102 | `7478b581d537a8bb3afa66192362c27fc6a5f60901e5a4b594e272c5e6683ebe` |
| `salud/PROCEDENCIA-wb-salud.md` | 1766 | `9881b98b549c26f3c821989d3d64c76e1bf25de553c87ba8049b7ce0d6e30576` |
| `salud/descarga_salud_multipais.py` | 7338 | `fd4db7cf90ded80b22c481344049f9356832704baf72bd0e4b4bc0b8401a2583` |
| `salud/descarga_unicef_wb_numw.py` | 5876 | `0ea561555ca9f50c82368d4bafae3b19fd033f16f99feed67666a36ecc8d15a9` |
| `salud/establecimientos-salud-mspybs-2025.pdf` | 476552 | `cb7d944085fa6ce4235ed5a3c17b85936bee0bd6f360d4dd0375c0052523da3e` |
| `salud/gho-camas-hospital.csv` | 228690 | `92cbce80d258867895a00a987b3e4e66e6ef528891515a5720d3b9613d3e35b1` |
| `salud/gho-esperanza-vida.csv` | 1280616 | `c4b81f81491135e4a253f1fb67abc28097a6916112984841fd3eccdf5b5e031c` |
| `salud/gho-gasto-salud-pc-usd.csv` | 508531 | `247ce030a3c20d27613c1f6521165a406d972e3d0d6aee671a79d9d71e6fb020` |
| `salud/gho-indicadores.json` | 463253 | `e701a8cf25eaa2df728c542cefd5fe61aea12a186a3c651186b6c7c6b09ee006` |
| `salud/gho-inmunizacion-dpt3.csv` | 774287 | `d736da7e34efaaaa98c2a0b5ad938c1a3611169ee0976b535c936891a044b5ea` |
| `salud/gho-inmunizacion-sarampion.csv` | 694231 | `3a8b37a4969a2c557f20a733f54f2aa8c6c00c7f0abaada14df645b3ea2c1c75` |
| `salud/gho-medicos.csv` | 193865 | `2dcccd224e80685fa74dcacdcb1c46cae47fbaf6922ffb34dec698fadc546bde` |
| `salud/gho-mortalidad-menor5.csv` | 6418972 | `14286d15f16a7737008360fcbaf5b51dea5eff38c2e8a4c42e44a7ab79477fd9` |
| `salud/owid-annual-healthcare-expenditure-per-capita.csv` | 143447 | `bba9bf608a5883e22d88dd17f2dad58d4c146013e84468ce5ea4b8228178e632` |
| `salud/owid-hospital-beds-per-1000-people.csv` | 128899 | `db5b2f96171279978a2bc35f21544934b919965163f595ebe555a842403d2f6a` |
| `salud/owid-life-expectancy.csv` | 605250 | `c304603fb8a7da263619a8ae43b7097f35b648c458855e23f1c4ef8f2ae75c01` |
| `salud/owid-nurses-and-midwives-per-1000-people.csv` | 84693 | `6cc3c82e0cc5846c9fb3d0df89f10d768602383b6f53213048104dd2255b0d2f` |
| `salud/owid-physicians-per-1000-people.csv` | 130149 | `fdd0500213c14a864480f27871c92f985cea02581517476f392034c481c5b066` |
| `salud/paho_iris.html` | 350566 | `cfc4477ea5821d1fc51e7f5847567e7a57b72b0202acf28551b910a414ef159b` |
| `salud/parche_gho.py` | 2005 | `190aa7c2ca6819fc47633ea478d37c356369c89259cda86a082f0beaa5e4184a` |
| `salud/parche_gho2.py` | 2338 | `32876f23a82b9e1b5c696a45c8e9eb03f909e8bd929fde2350148375794c0d10` |
| `salud/siciap-alternativo/PROCEDENCIA-dncp-mspbs-2025.md` | 2047 | `e525cf4b6ebef277a37075ffcc64f57cd6913eca9768a7cb6a1138a15f340eae` |
| `salud/siciap-alternativo/PROCEDENCIA-dncp-mspbs-2026.md` | 1953 | `9589e2e979f4c6b56b7f2f0149f476806d904fb8c8a9974a14ff4a1c133f7845` |
| `salud/siciap-alternativo/PROCEDENCIA-establecimientos-digies.md` | 1933 | `e47ff2ad19d74f914e7f55ba414967930e7eabc2a4ff5fbf8a2ce050118dbb68` |
| `salud/siciap-alternativo/dncp-mspbs-items-medicamentos-2025.csv` | 5689 | `d0ff8f7949f2d3e6dfcc065afb8e93676246e6feb574ad0fabc303865c89bfed` |
| `salud/siciap-alternativo/dncp-mspbs-items-medicamentos-2026.csv` | 4335 | `ad029fc1578270c1274d093d4319a7986873e3007109fb7b9631ddbe01313530` |
| `salud/siciap-alternativo/dncp-mspbs-proveedores-2025.csv` | 1960 | `2d78eaf65ca1c44399196a2a72a565409dd8d8ba117b0a0cbe1aab622487dcad` |
| `salud/siciap-alternativo/dncp-mspbs-proveedores-2026.csv` | 1979 | `1b672bb0b78d95e2a71c4d58d625e2966667578ed1d58b36ed5459df69d25b5a` |
| `salud/siciap-alternativo/dncp-mspbs-resumen-2025.json` | 263 | `651c5a9dfc5f01d06b3d379fc95a99ced19ca18d910793bcf830aff8824d2db9` |
| `salud/siciap-alternativo/dncp-mspbs-resumen-2026.json` | 265 | `060986683b5451dffdff1f5dc83f42eacbf891d30d8dead99afecf85a2eb8441` |
| `salud/siciap-alternativo/establecimientos-salud-georreferenciados-digies.csv` | 727919 | `f974a6f5ed89f62b5aa0b018904eea0587ea4c9c0638939db8514c54969b1c1d` |
| `salud/siciap-alternativo/establecimientos-salud-georreferenciados-digies.kml` | 3008973 | `b09536a747058f2d2e29ed796f5454a21298afd7100cecaeaec69a229c5d3a62` |
| `salud/siciap-alternativo/siciap-fuentes-informe.md` | 8719 | `5caf0af9e94684471daa970a241b5fd8293dddc5a7ada405bd763529a41d32c7` |
| `salud/unicef-inmunizacion-2000-2024.csv` | 4414863 | `17347a2899cd7d44d02a4e0011aeb023e799c215a8c53afc6ff91096dd4f7ac8` |
| `salud/unicef-inmunizacion-estructura.json` | 3626 | `f4e51241dcb1e15b7e66d50334cdc8ac1b48e46ec53b284055b1428d350f0103` |
| `salud/wb-salud-multipais-2000-2024.csv` | 5903740 | `e7090040cfa6440746e441ebdfd832a837b20302e0f09ce763216de5da1f380c` |
| `salud/wb-salud-multipais-2000-2024.json` | 21672940 | `b75cb7709727024848422972d4d7a8acd3f252c5af05390e7289d7e96b43c293` |
| `salud/wb-salud-pry-wld-2000-2024.csv` | 15746 | `91ac11045e93d871f6c361f224fb052c937cc22ba36f54a349a9c070691fb460` |
| `salud/wb-salud-pry-wld-2000-2024.json` | 37478 | `ea4780eb14e6e75b0baae6aa602c516d3955a0658b8f7eefe3026687c077a1e9` |
