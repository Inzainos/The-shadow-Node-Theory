# Adenda 1 al preregistro del dominio Energía — estructura, exclusiones, panel y script

**Fecha:** 2026-12-14 · **Responde a:** §2.1 (paso 2) de `PREREGISTRO_ENERGIA_2026-12-14.md`, con el panel de `ADENDA0_ENERGIA_PANEL_2026-12-14.md`. Append-only. **Sin calcular:** nada de lo que sigue usa un valor de `electricity_generation_twh`; solo nombres de columnas, códigos, etiquetas y si cada celda está vacía o no (§1(a)).

## 1. Mapeo de columnas

`owid_energy.csv` (SHA-256 `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de`, 19 494 filas, 130 columnas). Se usan cuatro: `country` (etiqueta), `iso_code` (código), `year` (año) y `electricity_generation_twh` (X, TWh). Las otras 126 no se leen. No hay pares (entidad, año) duplicados.

## 2. Entidades: regla por códigos

- **Cuenta como unidad** toda fila con `iso_code` de tres letras mayúsculas (ISO 3166-1 alfa-3): **220 entidades**. Incluye territorios con código propio (por ejemplo PRI, HKG, GRL, MAC), igual que H3-BIS («países o territorios»); se tratan como unidades separadas de su soberano, como los publica OWID.
- **Se excluyen** las 40 etiquetas sin `iso_code`: agregados de continente o región (Africa, Asia, Europe, North America, Oceania, South America y sus variantes «(EI)» y «(Ember)», y World), de ingreso (High-, Upper-middle-, Lower-middle-, Low-income countries), de organización o grupo (ASEAN, CIS, EU, European Union (27), G7, G20, OECD, OPEC y sus variantes por fuente, Latin America and Caribbean (Ember), Middle East, Asia Pacific (EI), South and Central America (EI)), entidades históricas (USSR, Yugoslavia, Czechoslovakia, Serbia and Montenegro, East Germany, West Germany) y **Kosovo** (sin código en este archivo). La lista completa está en el CSV de §4.

## 3. Paneles (de la disponibilidad de celdas)

- **Principal — panel 2000–2024: 193 países** con celda no vacía en todos los años 2000–2024. Paraguay (PRY) está.
- Quedan fuera **27** de las 220: sin ningún dato (ANT, ATA, CUW, FSM, MNP, TUV); sin dato en 2024 (CAF, COM, DMA, FLK, FRO, GLP, GUF, MTQ, NIU, REU, SHN, SPM, STP, VGB, VIR, VUT); Ucrania (sin 2023 ni 2024); Sahara Occidental (sin 2010–2024); Montenegro (sin 2000–2004); Sudán del Sur (sin 2000–2011); Timor Oriental (sin 2000–2002).
- **Sensibilidad — panel 1985–2024: 75 países:** ARE ARG AUS AUT AZE BEL BGD BGR BLR BRA CAN CHE CHL CHN COL CYP CZE DEU DNK DZA ECU EGY ESP EST FIN FRA GBR GRC HKG HUN IDN IND IRL IRN IRQ ISL ISR ITA JPN KAZ KOR KWT LKA LTU LUX LVA MAR MEX MYS NLD NOR NZL OMN PAK PER PHL POL PRT QAT ROU RUS SAU SGP SVK SWE THA TKM TTO TUR TWN USA UZB VEN VNM ZAF.
- **Total con entradas:** las 220 unidades, con las que tengan dato en cada año desde 2000.
- **Salvedad de estructura, sin verificar (exige valores):** Serbia (SRB) tiene dato desde 2000 y Montenegro desde 2005; la serie de SRB de 2000–2004 podría incluir a Montenegro. Se reporta con el resultado; no se corrige.

## 4. Archivos y script

- Lista de entidades con su clasificación, años con dato y pertenencia a cada panel: `reconstruction_real/data/energia/h3e/estructura_2026-12-14_entidades.csv`, **SHA-256 `2dd509ddd2360ea97656ad7f23698417fd7a53edd38752e916d0a5ea58e998e6`**, y su log `estructura_2026-12-14_log.txt` (en el log: `valores_leidos: 0`).
- **Script de análisis:** `reconstruction_real/code/energia_h3e_prueba.py`, **SHA-256 `af2bbb973ed0342d9f604cb3ef04f29b9dde5459e39d142795d4af81eb27c318`**. Modos `estructura`, `congelar`, `probar` y `hindcast`. Reutiliza `bis_h3_prueba.analizar` (líneas base, bootstrap y nulo AR(1) de H3-BIS) con la semilla 20261210.
- **Prueba de lectura sobre el archivo real:** `reconstruction_real/tests/test_energia_h3e_prueba.py`. Sin datos sintéticos: envuelve cada celda para que aborte si algo la convierte a número y comprueba que `estructura` no convierte ninguna, que `congelar` solo pediría convertir celdas de 1985–2019 (y se detiene antes de calcular) y que `probar` exige el SHA-256 de los b. La prueba no carga ningún valor.

## 5. Reglas de implementación que se fijan aquí

- **Top-5 de 2019:** los cinco países del **panel principal** con mayor X_c(2019), elegidos por el modo `congelar` leyendo valores de 2019 (ventana de ajuste) y marcados en el CSV de b congelados.
- **Valores:** el modo `congelar` convierte a número solo celdas de 1985–2019; las de 2020–2024 solo cuentan como disponibles para el panel. `probar` lee 1985–2024.
- **Persistencia** y **nulo AR(1)**: los de H3-BIS (`bis_h3_prueba.vectores` y `nulo_ar1`), con 5 pasos de 2019 a 2024 y parámetros de la serie de la ventana de ajuste de cada análisis.
- **Hindcast (exploratorio, §7; solo después de la corrida única):** b ajustados con datos hasta 2014 (2000–2014 en el panel principal, 1985–2014 en el de 1985), contra la dirección de R₂₀₁₉ − R₂₀₁₄ (persistencia R₂₀₁₄ − R₂₀₀₉, 5 pasos) y de R₂₀₂₄ − R₂₀₁₄ (persistencia R₂₀₁₄ − R₂₀₀₄, 10 pasos), mismas líneas base y semilla. Sin valor de contraste; no cambia el veredicto de H3-E.

## 6. Siguiente paso

Adenda 2: `python reconstruction_real/code/energia_h3e_prueba.py congelar --owid reconstruction_real/data/energia/owid_energy.csv --salida reconstruction_real/data/energia/h3e/congelar_2026-12-14`, y registrar el SHA-256 del CSV de b congelados antes de leer cualquier valor de 2020–2024.
