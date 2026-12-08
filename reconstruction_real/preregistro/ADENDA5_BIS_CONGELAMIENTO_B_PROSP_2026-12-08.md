# Adenda 5 al preregistro del BIS — b congelados del perfil prospectivo (H3-BIS-P)

**Fecha:** 2026-12-08 · **Responde a:** §4 del preregistro y §4 de `ADENDA4_BIS_NOTA_RETRO_Y_REGLA_PROSPECTIVA_2026-12-08.md`. Append-only: no modifica nada anterior.

## 1. Archivo congelado

- `reconstruction_real/data/bis_finanzas/b_congelados_prosp_2026-12-08.csv`, 9 885 B. **SHA-256: `ca182589924e5bdde321354e592b39d7b4bd3459a5e56914159a7f6d628a9c81`.** Es el que imprimió el script en la corrida de Muse y el que Claude recalculó sobre la copia recibida (coinciden). `.gitattributes` (`-text`) protege los bytes.
- Log de la corrida, sin edición: `congelar_prosp_2026-12-08_log.txt` (SHA-256 `1697fecd485f39edc935641429e160e7d7f270568645805afb131ba0b948283c`).
- Generado por Muse con `python reconstruction_real/code/bis_h3_prueba.py congelar --perfil prosp` sobre `bis-lbs-transfronterizo.csv` (SHA-256 `bd8b7206…629e3`, que el script verifica y el log muestra). Muse reporta haber bajado el script de `main` y comprobado que su SHA es `73ebac4dcae6578dde8810b9eb700835b663490e0a8603003efb82904ff15021` (el de la adenda 4); **el log no registra el SHA del script**, así que ese dato es reportado por Muse, no verificado desde el log.
- Ventana de ajuste 2000–2025 (stock del 4.º trimestre), t = año − 1999, n ≥ 10. Lectura (del log): 680 583 filas; 232 580 no-Q4 (incluye 2026-Q1/Q2); 0 fuera de año; 76 489 usadas, igual que en el retro.

## 2. Contenido (recalculado por Claude desde el CSV)

- **208 contrapartes con b** (el retro tenía 206). Las 206 del retro están todas; se añaden **SSD** (n = 12, b = −5.64) y **SXM** (n = 14, b = +0.94), que con datos hasta 2025 llegan al mínimo de 10 años.
- **115 con b > 0, 93 con b < 0, 0 con b = 0.** 14 con b ≥ 1 (banda descriptiva, no prueba de superlinealidad).
- n por contraparte: 189 con n = 26; el resto entre 12 y 25. Las de n pequeño tienen b extremos (SSD, TUV, CUW, PLW, GNB). No se quita ni se corrige ninguna: H3-BIS-P usa solo el signo de b.
- Los b de las contrapartes comunes **no** son los del retro: el ajuste usa 2000–2025 y no 2000–2019.

## 3. Qué se vio y qué no

- Se vieron los 208 b y su R² (ventana 2000–2025, ya congelados). **No se ha visto ni calculado ningún valor de 2026**: el modo `congelar` descarta esas filas al leer. En el archivo de la matriz hay 2026-Q1 y 2026-Q2, vistos antes solo como total; no se usan como contraste (preregistro §4).
- La ventana de ajuste incluye 2020–2025, que ya se usó como periodo de prueba del retro. Es parte del diseño preregistrado: la prueba de H3-BIS-P es el signo de ΔR 2025 → 2026-Q4, no visto.
- La población final de H3-BIS-P y su clase mayoritaria **no se conocen**.

## 4. Siguiente paso

1. Cuando el BIS publique 2026-Q4 (esperado en 2027; si no está el 2027-06-30, adenda), registrar por adenda la fecha de corte y el SHA-256 del archivo, antes de correr `probar`.
2. Correr **una vez**, con el script de la adenda 4 y este CSV: `python reconstruction_real/code/bis_h3_prueba.py probar --perfil prosp --matriz <ruta> --salida <prefijo> --b reconstruction_real/data/bis_finanzas/b_congelados_prosp_2026-12-08.csv --sha-b ca182589924e5bdde321354e592b39d7b4bd3459a5e56914159a7f6d628a9c81 --corte <fecha>`. Con la regla de muestra emparejada, n de población y n del nulo deben coincidir; si no, se explica.
3. Se reporta con n, exclusiones, IC95, las tres líneas base y las tres sensibilidades, con los fallos tan visibles como los aciertos. Si el script falla, se reporta el error tal cual y no se modifica sin adenda.

## 5. Qué no cambia

Hipótesis, estadístico, líneas base, criterio, semilla, réplicas, regla de población (adenda 4) y el resultado del retro.
