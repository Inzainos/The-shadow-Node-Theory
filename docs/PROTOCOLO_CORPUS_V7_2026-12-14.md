# Protocolo del corpus v7 (exploratorio) — 2026-12-14

**Estado: EXPLORATORIO.** Este protocolo se escribe y se commitea **antes** de
armar el corpus v7 y antes de calcular cualquiera de sus análisis. Nada de lo
que produzca es confirmatorio: todos los b que entran ya se habían visto (ver
§3), y la fricción de los cuatro dominios de diciembre se asignó después de
ver sus b. El orden se acredita solo con la historia de git (commits locales y
push el mismo día, sin sello externo).

Decisiones del autor (2026-12-14) que este documento fija: composición,
fricciones de diciembre y su criterio, tratamiento de las series de BIS y de
Finanzas-mundo, y los valores por defecto de §2.3.

## 1. Composición

El corpus v7 es la unión de los componentes siguientes. Cada b se toma **tal
como está versionado**; ningún b se recalcula para entrar al corpus. Los SHA-256
son los de los insumos en `main` (`dee0883`); el script los recalcula y se
detiene si alguno difiere.

| Componente | Casos | b tomado de | SHA-256 del insumo |
|---|---|---|---|
| Corpus v6 (intacto) | 721 (A 4, B 446, C 24, D 3, E1 4, E2 2, E3 234, F1 2, F2 1, F3 1) | `reconstruction_real/data/snt_corpus_REAL_v6.csv`, columna `b` | `9f380d1c…3d38f1` |
| A2 ciudades (WUP 2018) | 1704 | `reconstruction_real/data/friccion_dominios_nuevos_casos.csv` (prueba 2026-09-27), filas `dominio == A2` | `a6577637…cdccedf` |
| B-comercio | 102 | ídem, `dominio == B-comercio` | ídem |
| D2 cuotas digitales | 18 | ídem, `dominio == D2` | ídem |
| E4 mpox 2022 | 59 | ídem, `dominio == E4` | ídem |
| Energía (H3-E, panel principal 2000–2024) | 192 | `reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv`, `analisis == principal` (b congelados de la ADENDA 2, sin recalcular); se excluye el país que H3-E excluyó («sin R > 0 en 2019 o 2024») según `resultado_2026-12-14_detalle_principal.csv` | `5e9667e9…cab6`; detalle `cf55a884…081338` |
| EFIPEM (receta «solo Tema») | 31 estados (sin CDMX) | `reconstruction_real/data/efipem/efipem_snt_fit_solo_tema.csv`, filas `TEMA == Ingresos` (Ingresos y Egresos son la misma serie a nivel Tema: 62 filas = 31 series duplicadas) | `02991525…878ecc7fc` |
| Finanzas-mundo (Banco Mundial, NPL) | 143 | `reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-valores.csv`, columna `b_R_analogo` | `7b8d843d…f897e18b` |
| BIS retro (H3-BIS) | 206 | `reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv`, columna `b` | `76fe604d…65397cd8` |

**Total previsto: 3 176 casos en 18 dominios** (los 10 de v6 más A2, B-comercio,
D2, E4, Energía, EFIPEM, Finanzas-mundo y BIS). Si el script cuenta otra cosa,
se reporta la diferencia y no se corrige a mano.

**Fuera de v7:** Estado-Paraguay (espera el resultado de H3 de su preregistro) y
Ueno (n = 1).

SHA-256 completos de todos los insumos, incluidos los de series (§4.1):

```
9f380d1cd1c70685136192fd13f632da6f2dae55949e14a1c7913a263c3d38f1  reconstruction_real/data/snt_corpus_REAL_v6.csv
a6577637b9e9187ee286c64d0dcf1eace817f3065ad443170c53c2a91cdccedf  reconstruction_real/data/friccion_dominios_nuevos_casos.csv
bc7d9ca5476448d62fd201e07a2af5e7519cda227730e38c0c0f2bd41b3c41c0  data/owid_mpox_casos_totales.csv.gz
851ed4eedcff152724af3e3c84325810f2211712361ac72b3282c6b9f223a118  data/statcounter_2009_2024.csv.gz
8eb47691607e7e9a3cafb0c3049d3dff51b4c6bd8c1927c8eb11398baf2d0665  data/wup2018_aglomeraciones_1950_2018.csv.gz
465e8906b30e8be7e9475674ac9f8efba972bc35b530be95299c56ff9028f791  reconstruction_real/data/dominio_B_hub_comercio.csv
1c0b15ae4b78d54134d3c781e361784ee06c8519762ca6ceb45ef65fc31d54c0  data/maddison_mpd2020.csv
e22f9387af008fc5bf8fd21e31e18780b421229537363eae415aac6f15c9529a  reconstruction_real/data/tela_exogena_series.csv
efcd97568a5f79663083e148033d47e1aa5b1e32425224df46f08fabd062e2b3  reconstruction_real/data/tela_de_incertidumbre.csv
5e9667e98dc2672919184e1cdb8f1b22c3f2d367713983c56a55e4547aedcab6  reconstruction_real/data/energia/h3e/congelar_2026-12-14_b_congelados.csv
cf55a8841bd870e95178b53fb36bd65cda86fcf771099abd347e6ad00f081338  reconstruction_real/data/energia/h3e/resultado_2026-12-14_detalle_principal.csv
9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de  reconstruction_real/data/energia/owid_energy.csv
0299152599adddcdff83705abfbf55b86dc90b1e18f7113f692c521878ecc7fc  reconstruction_real/data/efipem/efipem_snt_fit_solo_tema.csv
c1d00984c1eb244805f2f3af20be291c90a4076ca3bd5f4302b96ab4e61a4cac  reconstruction_real/data/efipem/efipem_estatal_anual_1989_2025.zip
7b8d843d0ba96b215b1f0e626cb81f66f9b516428bbb8fdf4eb26879f897e18b  reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-valores.csv
76fe604d4e1395435a7ab6c4d90098e72fac97855b81b22ba251261165397cd8  reconstruction_real/data/bis_finanzas/b_congelados_retro_2026-12-08.csv
```

## 2. Fricción

Escala ordinal 0 nula · 1 baja · 2 media · 3 alta. Criterio único: **misma
clase que un dominio ya clasificado**.

### 2.1 Dominios con fricción previa (sin cambios)

Mapa de `prueba_friccion_dominios_nuevos.py` (preregistro 2026-09-27):
A 2, A2 2, B 3, B-comercio 3, C 3, D 1, D2 1, E1 0, E2 3, E3 0, E4 0.

### 2.2 Los cuatro dominios de diciembre (asignada el 2026-12-14, con sus b ya vistos)

| Dominio | Fricción | Criterio |
|---|---|---|
| Energía | 3 alta | Países soberanos frente al resto: misma clase que B |
| Finanzas-mundo | 3 alta | Sistemas bancarios nacionales: misma clase que B |
| BIS retro | 3 alta | Flujos bancarios entre países: misma clase que B-comercio |
| EFIPEM | 2 media | Unidades subnacionales dentro de un mismo Estado: misma clase que A/A2 |

**Sensibilidad declarada de antemano:** EFIPEM = 3 (mecanismo fiscal).

**Declaración:** los b de estos cuatro dominios ya se habían visto (resultados
de H3-E y H3-BIS, análisis descriptivo de Finanzas-mundo, reproducción de
EFIPEM) cuando se asignó su fricción. **Todo lo de fricción en v7 es
exploratorio**, también la versión v6 del lado a lado, que repite contrastes
ya publicados.

### 2.3 Valores por defecto aprobados

- F1, F2 y F3 (v6) no tienen fricción asignada: quedan fuera del análisis (2) y
  del (4); entran en (1) y (3).
- La fecha del nombre de este archivo es la de su commit.

## 3. Unidad de análisis y dependencias

**Unidad principal: el dominio.** Los análisis por caso son **solo
descriptivos**: las filas no son observaciones independientes y no se les
calcula p.

Dependencias conocidas, declaradas antes de calcular:

- **Energía:** R es la cuota de un país frente al resto del panel; todos los
  países comparten el denominador (el total del panel), así que sus R se mueven
  juntos y b < 0 puede salir por construcción cuando el total crece.
- **BIS retro:** varias contrapartes se reportan desde los mismos sistemas
  declarantes y comparten los mismos cortes de serie; un choque de un país
  declarante mueve a muchas contrapartes a la vez.
- **Finanzas-mundo:** R-análogo NPL/(100 − NPL); los países comparten ciclos
  de crédito globales (2010–2024).
- **EFIPEM:** los 31 estados comparten el pacto fiscal federal (participaciones
  y aportaciones).
- **A2 y B:** pares que comparten hub dentro de un mismo país (A2) o el mismo
  hub entre nodos (B); **D2:** pares de una misma categoría comparten hub;
  **E3/E4:** la misma epidemia en todos los países; B y B-comercio comparten
  nodos y fuente (Maddison).

## 4. Análisis

Todo se reporta **v6 y v7 lado a lado**. «v6» es el corpus de 721 casos; «v7»,
el corpus completo de §1. Lo de v6 repite cálculos sobre datos ya publicados y
sirve de referencia; si una cifra de v6 no coincide con la publicada, se
reporta la diferencia.

### 4.1 (1) Bandas de b por dominio, con DW, AR(1) y Newey-West

- **Bandas** sobre el b tomado de §1: b < 0 · 0 ≤ b < 1 · b ≥ 1 (las mismas de
  Finanzas-mundo y EFIPEM; b ≥ 1 es banda descriptiva, no régimen). Por
  dominio: n, conteos por banda, media y mediana de b.
- **Autocorrelación**, solo donde hay serie R(t) versionada que reproduce el b:
  ajuste log-log con `code/snt_utils_v32.fit_powerlaw` (DW, ρ = 1 − DW/2,
  p de Newey-West) y corrección AR(1) de `corregir_corpus` (cota inferior
  `sig_ar1`, cota superior `sig_ar1_solo_gl`, entre los casos estimables).
  Por dominio: casos con serie, mediana de DW y de ρ, significativos
  nominales (p < 0.05), intervalo AR(1) [cota inf., cota sup.] sobre
  estimables y significativos con Newey-West (p < 0.05).
- **Series por componente:**
  - v6 B (446) y E3 (234): `tela_exogena_series.csv`.
  - v6 A, C, D, E1, E2, F1–F3: sin serie cruda versionada → **no estimable**.
  - A2, D2, E4: misma receta que `prueba_friccion_dominios_nuevos.py` sobre los
    subconjuntos versionados de WUP, StatCounter y mpox.
  - B-comercio: R(t) = PIBpc_hub / PIBpc_nodo de Maddison 2020 en
    [`year_min`, `year_max`] del CSV, t = 1..n (receta de
    `reconstruccion_B_hub_comercio.py`).
  - Energía: la serie R del panel principal con la que se congelaron los b
    (2000–2019, t = año − 1999), con las funciones de `energia_h3e_prueba.py`.
  - EFIPEM: la serie de la receta «solo Tema» de `efipem_ajuste.py`.
  - Finanzas-mundo: según la regla de §5.
  - BIS: **no estimable** (§5).
- **Regla de reproducción:** una serie entra al cálculo de autocorrelación solo
  si su b reajustado coincide con el b de §1 dentro de media unidad del último
  decimal publicado (|Δb| ≤ 5×10⁻⁷ para b con 6 decimales; ≤ 5×10⁻⁵ con 4;
  ≤ 5×10⁻⁴ con 3; ≤ 10⁻⁹ con precisión completa). Los casos que no reproducen
  siguen en las bandas con su b publicado, quedan fuera de DW/AR(1)/NW y se
  cuentan en el log.

### 4.2 (2) Spearman fricción–b por dominio

- Estadístico principal: ρ de Spearman entre la fricción del dominio y la
  **media** de b del dominio, sobre los dominios con fricción (v6: A, B, C, D,
  E1, E2, E3 = 7; v7: esos 7 más A2, B-comercio, D2, E4, Energía, EFIPEM,
  Finanzas-mundo y BIS = 15).
- p por **permutación exacta**: se enumeran todas las asignaciones distintas
  de las etiquetas de fricción a los dominios (v7: 15!/(3!·2!·3!·7!) =
  3 603 600; v6: 7!/(2!·1!·1!·3!) = 420) y se reportan p de una cola (ρ ≤ ρ
  observado) y de dos colas (|ρ| ≥ |ρ observado|).
- Sensibilidades: (a) **mediana** de b; (b) **EFIPEM = 3**; (c) sin los
  dominios COVID E1 y E3, como en el principal del 2026-09-27.
- Etiqueta descriptiva (no decisión confirmatoria): «en la dirección de SNT» si
  ρ < 0 y p de una cola < 0.05; «contraria» si ρ > 0 y p de dos colas < 0.05;
  «sin asociación detectable» en otro caso.

### 4.3 (3) LOO forma → dominio contra la clase mayoritaria

- Rasgos de forma idénticos a `tela_cimatica.rasgos`: log10 R(τ) interpolado a
  32 fases de τ ∈ [0, 1], valor en τ = 0, 0.25, 0.5, 0.75, 1 y amplitudes de
  los tres primeros armónicos de la FFT. Estandarización sobre todos los casos
  evaluados; clasificador de centroide más cercano, leave-one-out por caso;
  dominios con menos de 2 casos, no evaluables.
- v6: los 721 casos del corpus en `tela_de_incertidumbre.csv` (serie cruda
  para B y E3; sombra del modelo ajustado para los 41 sin serie), sin ACO ni G.
- v7: los de v6 más los casos de los dominios nuevos con serie que reproduce b
  (§4.1). BIS no entra (sin serie); Finanzas-mundo según §5.
- Se reporta: exactitud LOO, **exactitud de la clase mayoritaria** (fracción
  del dominio más frecuente entre los evaluables), exactitud balanceada (recall
  medio por dominio) y recall por dominio.
- Limitación declarada: las 41 sombras de v6 son leyes de potencia exactas
  (a = 1) y su forma es trivialmente separable; A2 aporta 1 704 casos y fija la
  línea base mayoritaria de v7.

### 4.4 (4) Polo E3/E4

- (4a) Spearman fricción–b **por caso** (descriptivo, sin p): todos los casos
  con fricción, y sin E3 (v6) / sin E3 ni E4 (v7). Control: v6 debe reproducir
  ρ = −0.678 (n = 714) y ρ = −0.116 (n = 480) publicados en el README.
- (4b) E3 y E4 lado a lado: bandas y significancia nominal, AR(1) y
  Newey-West de §4.1. Control: E3 debe reproducir «176 de 198 estimables
  significativos con la cota AR(1) conservadora».
- (4c) Spearman por dominio (§4.2) sin E3 (v6) y sin E3 ni E4 (v7), con su
  permutación exacta.

## 5. Series de BIS y Finanzas-mundo

- **BIS: opción (b).** Sus términos son no comerciales y los datos del repo van
  bajo CC BY 4.0; no se versionan series derivadas. BIS entra solo con su b en
  (1)-bandas, (2) y (4); queda fuera de DW/AR(1)/NW y del LOO.
- **Finanzas-mundo: opción (a) condicionada.** Se re-descarga del Banco Mundial
  (CC BY 4.0) el indicador `FB.AST.NPER.ZS` (préstamos morosos sobre cartera
  bruta, %) para 2010–2024, se versiona el crudo con su SHA-256 y se aplica la
  receta de `origen_finanzas/aplicar_snt_finanzas_mundo.py` (R = NPL/(100 −
  NPL), t = año − 2009, ≥ 8 años con dato). **Reproduce** si salen los mismos
  143 países, cada b redondeado a 3 decimales igual al publicado (|Δb| ≤
  5×10⁻⁴) y las bandas 81 / 58 / 4. Si reproduce, entra en (1) y (3) con las
  series descargadas; si no, pasa a la opción (b) completa y la diferencia
  (países, b y bandas que no coinciden) se declara en el log y en el resultado.
  En los dos casos sus b en el corpus son los publicados.

## 6. Salidas

- `reconstruction_real/code/corpus_v7.py`: arma el corpus, verifica los SHA,
  corre (1)–(4) y escribe el log.
- `reconstruction_real/data/snt_corpus_v7.csv`: una fila por caso (id, dominio,
  componente, caso, b, n, fricción, fricción de sensibilidad, archivo y SHA-256
  de origen, si tiene serie que reproduce b y sus diagnósticos DW/AR(1)/NW).
- `reconstruction_real/data/corpus_v7/`: tablas de resultados v6/v7
  (`bandas`, `friccion_dominio`, `loo_forma`, `polo`), el crudo de
  Finanzas-mundo si se descarga y el log `corpus_v7_log.txt` (los logs de
  `reconstruction_real/logs/` no se versionan).
- Resultado en `reconstruction_real/audits/RESULTADOS_CORPUS_V7_<fecha>.md`;
  claims `corpus_v7_*` solo para cifras de v7. Las de v6 no se tocan.

## 7. Lo que este protocolo no permite

- Cambiar composición, fricciones, criterio, tolerancias o análisis después de
  ver los resultados sin una adenda fechada que lo declare.
- Leer cualquier cifra de v7 como confirmación de la relación fricción → b.
