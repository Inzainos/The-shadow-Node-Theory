# Adenda 2 al preregistro del dominio Energía — b congelados

**Fecha:** 2026-12-14 · **Responde a:** §2.1 (paso 3) y §3 («Congelamiento») de `PREREGISTRO_ENERGIA_2026-12-14.md`, con las adendas 0 y 1. Append-only. Se registra **antes de leer cualquier valor de 2020–2024**.

## 1. Archivo congelado

- `reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv`, 34 740 B, saltos de línea LF (regla `-text` en `.gitattributes`).
- **SHA-256: `5e9667e98dc2672919184e1cdb8f1b22c3f2d367713983c56a55e4547aedcab6`.**
- Generado por `python reconstruction_real/code/energia_h3e_prueba.py congelar --owid reconstruction_real/data/energia/owid_energy.csv --salida reconstruction_real/data/energia/h3e/congelar_2026-12-14` (script SHA-256 `af2bbb97…c27c318`, el de la adenda 1) sobre `owid_energy.csv` (SHA-256 `9d8efc4a…6de`, que el script verifica). Log: `congelar_2026-12-14_log.txt`.

## 2. Contenido

| Análisis | Ventana de ajuste | t | Países con b | n por país | b > 0 / b < 0 |
|---|---|---|---|---|---|
| principal (panel 2000–2024) | 2000–2019 | año − 1999 | 193 | 20 en todos | 102 / 91 |
| panel_1985 (sensibilidad) | 1985–2019 | año − 1984 | 75 | 35 en todos | 36 / 39 |
| total_con_entradas (sensibilidad) | 2000–2019 | año − 1999 | 212 | 20 (209), 17, 15, 10 | 107 / 105 |

- Sin b en «total con entradas»: Sudán del Sur (n < 10; dato desde 2012) y Niue (sin ningún R > 0 en 2000–2019).
- Ningún b = 0. b ≥ 1: 1 en el principal y 2 en «total con entradas» (banda descriptiva, no prueba de superlinealidad).
- **Top-5 de generadores de 2019 en el panel principal** (leído de los valores de 2019, dentro de la ventana de ajuste): **CHN, USA, IND, RUS, JPN**, marcados con `top5_2019 = 1`.

## 3. Qué se vio y qué no

- Se leyeron los valores de 1985–2019 de los países ISO alfa-3 (5 440 celdas) y se vieron los b, su R² y el top-5. **No se convirtió ni se vio ningún valor de 2020–2024:** el log registra 1 052 celdas con dato no convertidas (1 047 de 2020–2024 y 5 de GBR en 1980–1984).
- La población final (países con R > 0 en 2019 y 2024), la dirección observada y la clase mayoritaria **no se conocen todavía**.

## 4. Siguiente paso: una sola corrida

`python reconstruction_real/code/energia_h3e_prueba.py probar --owid reconstruction_real/data/energia/owid_energy.csv --salida reconstruction_real/data/energia/h3e/resultado_2026-12-14 --b reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv --sha-b 5e9667e98dc2672919184e1cdb8f1b22c3f2d367713983c56a55e4547aedcab6`

Se reporta el análisis principal con n, exclusiones, IC95 y las líneas base, y las sensibilidades (panel 1985, total con entradas, sin top-5, ponderada), con los fallos con la misma prominencia que los aciertos. Si el script falla o aborta, se reporta tal cual y no se modifica sin adenda. Después, el hindcast exploratorio (adenda 1 §5).
