# Resultados del corpus v7 (exploratorio) — 2026-12-14

**Estado: EXPLORATORIO.** Protocolo: [`docs/PROTOCOLO_CORPUS_V7_2026-12-14.md`](../../docs/PROTOCOLO_CORPUS_V7_2026-12-14.md)
(commit `5bf6fc8`, anterior a cualquier cálculo). Todos los b ya se habían
visto y la fricción de los cuatro dominios de diciembre se asignó después de
verlos: **nada de esto confirma ni refuta la relación fricción → b.**

Script: `reconstruction_real/code/corpus_v7.py`. Dos corridas dieron salidas
idénticas byte a byte (corpus, tablas y `resultado.json`). Log:
`reconstruction_real/data/corpus_v7/corpus_v7_log.txt`.

## Composición

**3 176 casos en 18 dominios**, como preveía el protocolo: v6 721; A2 1 704;
B-comercio 102; D2 18; E4 59; Energía 192 (sin LSO, excluido igual que en
H3-E); EFIPEM 31; Finanzas-mundo 143; BIS retro 206. Los 18 insumos coinciden
con los SHA-256 del protocolo. Corpus: `reconstruction_real/data/snt_corpus_v7.csv`.

**Finanzas-mundo reproduce → opción (a).** La re-descarga del indicador
`FB.AST.NPER.ZS` del Banco Mundial (actualizado por el Banco el 2026-11-11;
crudo versionado en `data/corpus_v7/`, CC BY 4.0) da los mismos 143 países, los
143 b a 3 decimales y los mismos n, y las bandas 81 / 58 / 4. Entra en (1) y (3).

**Series que reproducen el b publicado: 2 928 de 2 929 disponibles.** La
excepción es E3_060 (b publicado 0.6875; su serie en la capa exógena da
0.111), que queda fuera de DW/AR(1)/NW y del LOO, como fija el protocolo. Sin
serie: A, C, D, E1, E2, F1–F3 (v6, 41 casos) y BIS (206).

## (1) Bandas de b por dominio, con DW, AR(1) y Newey-West

Bandas: b < 0 / 0 ≤ b < 1 / b ≥ 1. AR(1): [cota inferior, cota superior] de
significativos entre los estimables (n_eff ≥ 3).

| Dominio | Fricción | n | Bandas | b media / mediana | Con serie | DW / ρ medianos | Nominal | AR(1) [inf, sup] de estimables | Newey-West |
|---|---|---|---|---|---|---|---|---|---|
| A | 2 | 4 | 1 / 3 / 0 | +0.082 / +0.060 | 0 | — | — | — | — |
| B | 3 | 446 | 170 / 270 / 6 | +0.092 / +0.058 | 446 | 0.11 / 0.94 | 374 | [33, 113] de 156 | 326 |
| C | 3 | 24 | 10 / 14 / 0 | +0.091 / +0.059 | 0 | — | — | — | — |
| D | 1 | 3 | 3 / 0 / 0 | −1.364 / −1.520 | 0 | — | — | — | — |
| E1 | 0 | 4 | 0 / 0 / 4 | +2.891 / +3.272 | 0 | — | — | — | — |
| E2 | 3 | 2 | 1 / 1 / 0 | +0.145 / +0.145 | 0 | — | — | — | — |
| E3 | 0 | 234 | 0 / 144 / 90 | +0.912 / +0.846 | 233 | 0.44 / 0.78 | 233 | [176, 196] de 197 | 232 |
| F1–F3 | — | 4 | 2 / 0 / 2 | — | 0 | — | — | — | — |
| **v6** | | **721** | **187 / 432 / 102** | | **679** | | | | |
| A2 | 2 | 1 704 | 1 346 / 358 / 0 | −0.315 / −0.214 | 1 704 | 0.05 / 0.97 | 1 590 | [17, 31] de 32 | 1 490 |
| B-comercio | 3 | 102 | 66 / 36 / 0 | −0.074 / −0.094 | 102 | 0.11 / 0.94 | 90 | [10, 31] de 36 | 83 |
| D2 | 1 | 18 | 8 / 6 / 4 | +0.018 / +0.072 | 18 | 0.08 / 0.96 | 17 | [4, 8] de 10 | 16 |
| E4 | 0 | 59 | 0 / 53 / 6 | +0.425 / +0.303 | 59 | 0.26 / 0.87 | 58 | [34, 41] de 41 | 58 |
| Energía | 3 | 192 | 91 / 100 / 1 | +0.025 / +0.005 | 192 | 0.58 / 0.71 | 152 | [35, 59] de 108 | 147 |
| EFIPEM | 2 | 31 | 23 / 8 / 0 | −0.063 / −0.094 | 31 | 1.02 / 0.49 | 27 | [20, 26] de 31 | 24 |
| Finanzas-mundo | 3 | 143 | 81 / 58 / 4 | −0.115 / −0.104 | 143 | 0.76 / 0.62 | 84 | [31, 40] de 79 | 85 |
| BIS | 3 | 206 | 82 / 106 / 18 | +0.062 / +0.081 | 0 | — | — | — | — |
| **v7** | | **3 176** | **1 884 / 1 157 / 135** | | **2 928** | | | | |

Lectura:
- Los 2 455 casos nuevos caen sobre todo en b < 0 (1 697), que en casi todos
  ellos es **R-análogo** o pares que convergen; b ≥ 1 queda en 135 de 3 176.
- La autocorrelación es alta en casi todos los dominios con serie (ρ mediano
  0.62–0.97, salvo EFIPEM 0.49): con la cota AR(1) la significancia se
  desploma donde la serie es larga y suave (A2: 1 590 nominales, pero solo 32
  casos estimables y 17–31 significativos entre ellos).
- **Controles v6:** E3 da [176, 196] de 197 frente a los 176 de 198
  publicados; la diferencia es E3_060, que no reproduce b. La cota inferior de
  B (33) es la de la auditoría v32. EFIPEM reproduce su titular (20 a 26 de
  31; 24 con Newey-West).

## (2) Spearman fricción–b por dominio (permutación exacta)

| Variante | v6: dominios, ρ, p una cola / dos colas | v7: dominios, ρ, p una cola / dos colas |
|---|---|---|
| Principal (media de b) | 7, −0.356, 0.207 / 0.414 (420 asignaciones) | 15, **−0.275, 0.162 / 0.324** (3 603 600) |
| (a) Mediana de b | 7, −0.505, 0.126 / 0.252 | 15, −0.370, 0.089 / 0.178 |
| (b) EFIPEM = 3 | — | 15, −0.324, 0.118 / 0.237 (1 351 350) |
| (c) Sin COVID (E1, E3) | 5, +0.894, 1.000 / 0.100 | 13, +0.142, 0.683 / 0.643 |
| (4c) Sin polo (E3 / E3 y E4) | 6, +0.030, 0.558 / 1.000 | 13, +0.142, 0.683 / 0.643 |

**Sin asociación detectable en ninguna variante.** ρ es negativa solo mientras
están los dominios de fricción nula con b alto (E1, E3, E4): basta quitar dos
de los tres para que el signo se invierta. En v7, (c) y (4c) coinciden porque el único
dominio de fricción 0 que queda (E4 o E1) tiene la b media más alta de los 13
en ambos casos, y las dos ordenaciones son iguales.

## (3) LOO forma → dominio contra la clase mayoritaria

| | v6 | v7 |
|---|---|---|
| Casos (evaluables) | 721 (719) | 2 970 (2 968) |
| Dominios evaluables | 8 | 15 |
| Exactitud LOO | 53.4 % | **36.2 %** |
| Clase mayoritaria | B, 62.0 % | A2, **57.4 %** |
| Exactitud balanceada | 60.7 % | 50.6 % |

**La forma de la trayectoria no supera a la clase mayoritaria** ni en v6 ni en
v7. La exactitud balanceada está por encima del azar uniforme (1/8 y 1/15),
pero se apoya en dominios pequeños o muy característicos: A 4/4 (sombras
exactas), E3 58.5 %, Finanzas-mundo 91.6 %, EFIPEM 87.1 %, Energía 85.9 %;
A2 recupera el 26.2 % de sus 1 704 casos y B el 21.7 %. La tabla por dominio
está en `data/corpus_v7/loo_forma_por_dominio.csv`.

## (4) Polo E3/E4

- **(4a) Por caso, descriptivo:** v6 con todos los casos con fricción
  ρ = −0.668 (n = 717) y sin E3 ρ = −0.029 (n = 483). **v7 ρ = +0.035
  (n = 3 172) y sin E3 ni E4 ρ = +0.381 (n = 2 879).** Controles del README
  reproducidos: −0.678 (n = 714, sin D) y −0.116 (n = 480, sin D ni E3); la
  definición del protocolo incluye D y por eso da n = 717.
- **(4b)** E3: 0 / 144 / 90, AR(1) 176–196 de 197 estimables. E4: 0 / 53 / 6,
  AR(1) 34–41 de 41 estimables, Newey-West 58 de 59. Los dos polos de
  fricción nula son robustos a la autocorrelación, como en v6.
- **(4c)** Por dominio sin el polo: v6 ρ = +0.030 (6 dominios), v7 ρ = +0.142
  (13 dominios); ninguna con p < 0.5 de una cola.

**Lectura de conjunto.** v7 repite lo que v6 ya mostraba y lo hace más
visible: el polo de fricción nula (E1, E3, E4) es real y robusto, pero fuera
de él no hay relación fricción → b, ni por dominio ni por caso; con los 2 455
casos nuevos la correlación por caso pasa de −0.668 a +0.035. Esto no cambia
la postura publicada («fricción → b no respaldada») y no se presenta como
prueba nueva.

## Limitaciones

- Exploratorio de punta a punta (§2.2 del protocolo): fricciones asignadas con
  los b a la vista; el único contraste con p es por dominio y con 15 unidades.
- Dependencias dentro de dominio (protocolo §3): los conteos por caso no son
  observaciones independientes.
- A2 aporta el 54 % de v7 y el 58 % de los casos con serie: pesa en las
  bandas, en la línea base del LOO y en el ρ por caso.
- Las 41 sombras de v6 son leyes de potencia exactas; BIS no tiene serie.
- La tela de v6 redondea R a 6 decimales; para los dominios nuevos R se usa sin
  redondear (en Energía el redondeo anularía las cuotas pequeñas).
