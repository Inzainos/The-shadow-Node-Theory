# EFIPEM (INEGI) — finanzas públicas estatales de México, 1989–2025

**Fuente: INEGI, Estadística de Finanzas Públicas Estatales y Municipales (EFIPEM) 1989-2025, información anual, cifras preliminares 2025** (identificador `MEX-INEGI.EEC6.03-EFIPEM-2025`, metadatos modificados el 2026-08-13; https://www.inegi.org.mx/programas/finanzas/). Cobertura: 31 gobiernos estatales; la Ciudad de México (CVE 09) no está.

## Licencia y condiciones

Términos de Libre Uso de la Información del INEGI (https://www.inegi.org.mx/inegi/terminos.html, consultados el 2026-12-14). Permiten hacer y distribuir copias **sin alterar ni suprimir sus metadatos**, difundir y publicar, adaptar y reordenar, y explotar comercialmente, con la cita «Fuente: INEGI, nombre del producto». Por eso el zip se versiona tal como se descargó, con sus metadatos (`metadatos_…txt`, `diccionario_datos_…csv`, `tc_entidad.csv`, `modelo_er_…png`) dentro.

**Aviso de transformación (exigido por los términos):** los CSV de esta carpeta son análisis propios del proyecto SNT (razones total/estado, ajustes log-log y control de autocorrelación). No son cifras ni análisis del INEGI y no representan una postura oficial del INEGI.

## Archivos

| Archivo | Bytes | SHA-256 | Qué es |
|---|---|---|---|
| `efipem_estatal_anual_1989_2025.zip` | 3 902 033 | `c1d00984c1eb244805f2f3af20be291c90a4076ca3bd5f4302b96ab4e61a4cac` | Crudo de INEGI, sin tocar (37 CSV anuales `efipem_estatal_anual_tr_cifra_AAAA.csv` + metadatos) |
| `efipem_snt_fit.csv` | 3 318 | `650056139c9d2f3066d6518fff01a8407bfad69be6620500e1211135a69a1f98` | Ajustes con la receta original (cifras citadas) |
| `efipem_snt_fit_solo_tema.csv` | 3 310 | `0299152599adddcdff83705abfbf55b86dc90b1e18f7113f692c521878ecc7fc` | Corrección declarada: solo el nivel «Tema» |
| `efipem_autocorrelacion.csv` | 8 779 | `1d554ffe48c10e27d724d7b919957918f97124504c38a2ea91a66d1c3a9291bc` | Control AR(1) y Newey-West, receta original |
| `efipem_autocorrelacion_solo_tema.csv` | 8 815 | `10d06e13c67814ef923b42fb9ff5c5f55a4562759f9c17d3d46103b8c7c368d9` | Ídem, solo «Tema» |
| `efipem_snt_fit_original_2026-11-06.csv` | 3 314 | `c1288f53fdcc64b0465738b51b48db3a50bd0e70d9508448693433cef2815289` | El CSV que generó el script original el 2026-11-06 (antes en `data/efipem_snt_fit.csv` de un checkout local, sin versionar), como referencia |
| `efipem_ajuste_log.txt` | — | — | Log de la corrida que generó las salidas |

Todas las salidas las genera `reconstruction_real/code/efipem_ajuste.py`. `reconstruction_real/tests/test_efipem_ajuste.py` exige que se regeneren desde el zip (con `reconstruction_real/tests/comparar_csv.py`: mismas columnas y filas; textos, enteros y banderas idénticos; números con tolerancia absoluta 1e-9, porque las sumas en coma flotante cambian en los últimos bits entre plataformas) y que la receta original reproduzca el CSV del 2026-11-06 (mismas columnas, entidades, temas y n; |Δb| < 10⁻¹², observado 9×10⁻¹⁶; no es idéntico byte a byte porque el orden de concatenación de los CSV cambia los últimos bits de las sumas).

## Procedencia

- El zip estaba en `data/zips/` del checkout local `/home/deamon/The-shadow-Node-Theory` (ignorado por git). Llegó dentro de `~/Downloads/drive-download-20261106T063915Z-1-001.zip`, descargado el 2026-11-06. Se copió sin cambios; su SHA-256 es el de la tabla.
- El script original nunca se versionó: era un bloque heredoc que ejecutó opencode el 2026-11-06 (`~/.local/share/opencode/log/opencode.log`, línea 117858, 07:08:23Z). `efipem_ajuste.py` lo reconstruye línea a línea; las diferencias están en su docstring.

## Método y salvedades

- **R = total / estado** (hub/nodo, como el dominio B y el glosario), por tema (Ingresos, Egresos), con t = año − primer año + 1 por estado. b < 0 se lee como convergencia (el estado gana cuota).
- **El total incluye al propio estado** (nota de cuota de la auditoría 2026-12-08, fila 26): R = 1 / cuota del estado dentro de los 31 gobiernos estatales, no estado frente al resto. Tampoco incluye a la Ciudad de México.
- **Doble conteo en la receta original:** suma VALOR sobre todos los niveles de CATEGORIA (Tema, Capítulo, Concepto, Partida Genérica, Subpartida Genérica), así que cada peso se cuenta una vez por nivel de desglose. La receta «solo Tema» usa solo el total de cada estado. **En ese nivel el «Total de ingresos» es igual al «Total de egresos» en los 1 147 entidad-años** (presentación balanceada de la EFIPEM; el log del script lo comprueba), así que sus 62 ajustes son 31 series distintas, cada una dos veces: 23 con b < 0, 8 con 0 ≤ b < 1 y 0 con b ≥ 1 de 31 (46 / 16 / 0 de 62). En la receta original las dos series de cada estado difieren solo por cómo se desglosa cada tema, porque parten del mismo total; no son 62 observaciones independientes. `docs/taxonomia-llenada.md` §8 ya había registrado la igualdad.
- Descriptivo, sin preregistro: todos los años ya estaban vistos cuando se ajustó.
