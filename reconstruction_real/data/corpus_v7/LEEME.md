# corpus_v7 — salidas del corpus v7 (exploratorio)

Generadas por `reconstruction_real/code/corpus_v7.py` según
[`docs/PROTOCOLO_CORPUS_V7_2026-12-14.md`](../../../docs/PROTOCOLO_CORPUS_V7_2026-12-14.md).
Resultados y lectura: [`RESULTADOS_CORPUS_V7_2026-12-14.md`](../../audits/RESULTADOS_CORPUS_V7_2026-12-14.md).
El corpus por caso está en `reconstruction_real/data/snt_corpus_v7.csv`.

| Archivo | Contenido |
|---|---|
| `bandas.csv` | (1) bandas de b, DW, AR(1) y Newey-West por dominio, v6 y v7 |
| `friccion_dominio.csv` | (2) y (4c) Spearman fricción–b por dominio, permutación exacta |
| `friccion_caso.csv` | (4a) Spearman por caso (descriptivo) |
| `loo_forma.csv`, `loo_forma_por_dominio.csv` | (3) LOO forma → dominio y recall por dominio |
| `finanzas_reproduccion.csv` | Regla de §5: b publicados frente a la re-descarga del Banco Mundial |
| `resultado.json` | Resumen (composición, Finanzas-mundo, LOO) |
| `corpus_v7_log.txt` | Log de la corrida versionada (SHA-256 de cada insumo) |
| `wb_FB.AST.NPER.ZS_2010_2024_2026-12-14.json.gz` | Crudo del Banco Mundial (ver abajo) |
| `wb_paises_2026-12-14.json.gz` | Metadatos de países del Banco Mundial (para excluir agregados) |

## Crudo del Banco Mundial

- **Indicador:** `FB.AST.NPER.ZS`, *Bank nonperforming loans to total gross
  loans (%)*, todos los países y agregados, 2010–2024. Fuente: World Bank,
  World Development Indicators (`lastupdated` 2026-11-11 según la API).
- **Descarga:** 2026-12-14, respuesta JSON sin modificar, comprimida con gzip
  determinista (sin nombre ni fecha en la cabecera).
  - `https://api.worldbank.org/v2/country/all/indicator/FB.AST.NPER.ZS?date=2010:2024&format=json&per_page=20000`
    — JSON sin comprimir SHA-256 `8be08af26f1aa60ae7116082eb77a1257a2fb647aac54005d8a60ee96007cb77`.
  - `https://api.worldbank.org/v2/country?format=json&per_page=1000`
    — JSON sin comprimir SHA-256 `99c199efc2fc2880c169eb611f5a32ba69adc0e225b83f54fe384a5d66ba2448`.
- **Licencia:** CC BY 4.0 (World Bank Open Data). Atribución: «The World
  Bank: World Development Indicators, FB.AST.NPER.ZS». Se redistribuye sin
  cambios en los valores.
- **Uso:** reproduce los 143 b de `finanzas_mundo/finanzas-mundo-snt-valores.csv`
  (a 3 decimales) y las bandas 81 / 58 / 4; por eso Finanzas-mundo entra en
  los análisis con serie del corpus v7.
