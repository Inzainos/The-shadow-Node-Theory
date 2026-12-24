# Shadow Node Theory (SNT) · v2.9.0

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="figures/readme/banner_dark.svg">
    <img src="figures/readme/banner_light.svg" alt="Shadow Node Theory: un hub y un nodo en órbita; R(t) = a·t^b, ACO-A y tela de incertidumbre" width="100%">
  </picture>
</p>

<p align="center">
  <a href="CHANGELOG.md"><img alt="Release" src="https://img.shields.io/badge/release-v2.9.0-6f42c1"></a>
  <a href="https://doi.org/10.5281/zenodo.19027089"><img alt="DOI (todas las versiones)" src="https://zenodo.org/badge/DOI/10.5281/zenodo.19027089.svg"></a>
  <a href="https://github.com/Inzainos/The-shadow-Node-Theory/actions/workflows/python-package-conda.yml"><img alt="Python CI" src="https://github.com/Inzainos/The-shadow-Node-Theory/actions/workflows/python-package-conda.yml/badge.svg"></a>
  <a href="reconstruction_real/claims.yaml"><img alt="Cifras del README verificadas en CI" src="https://img.shields.io/badge/cifras_del_README-verificadas_en_CI-2ea44f"></a>
  <a href="papers/marco_teorico.md"><img alt="Marco teórico" src="https://img.shields.io/badge/marco-v34-0e8a8a"></a>
  <a href="https://ssrn.com/abstract=6418778"><img alt="SSRN" src="https://img.shields.io/badge/SSRN-6418778-1f6feb"></a>
  <a href="LICENSE"><img alt="Licencias" src="https://img.shields.io/badge/licencias-MIT_%C2%B7_CC_BY_4.0_%C2%B7_CC_BY--NC_4.0-555"></a>
</p>

<p align="center">
  <a href="#qué-es-snt-capas-y-fórmulas">Qué es</a> ·
  <a href="#mapa-de-evidencia">Mapa de evidencia</a> ·
  <a href="#números-clave-v290">Números clave</a> ·
  <a href="#reproducir">Reproducir</a> ·
  <a href="#zenodo-y-ssrn">Citar</a> ·
  <a href="#what-is-snt-layers-and-formulas">English</a>
</p>

> **En 30 segundos.** SNT compara la escala de un hub con la de un nodo, `R(t) = hub / nodo`, y resume la
> trayectoria con `R(t) = a·t^b`. Es un **marco descriptivo**, no una ley universal ni un predictor validado:
> cada hipótesis se preregistra, se corre una vez y se reporta pase lo que pase, incluidas las que no se sostienen.

## Mapa de evidencia

Estado de cada hipótesis según las auditorías y preregistros del repo. El detalle y las salvedades están en
[Postura de evidencia](#postura-de-evidencia-auditoría-de-la-teoría-2026-12-08).

| Hipótesis | Estado | Alcance |
|---|---|---|
| `b` decae con la madurez del nodo (H-bt1) | ![Respaldada](https://img.shields.io/badge/-respaldada-2ea44f) | 6 de 7 dominios; no es general ([adenda 2](reconstruction_real/preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md)) |
| El retador abrupto gana terreno más rápido (disparadores a ciegas) | ![Respaldada](https://img.shields.io/badge/-respaldada-2ea44f) | Pregunta estrecha, n = 8 |
| El ritmo `d` distingue dominios mejor que `b` (H-bt2) | ![No respaldada](https://img.shields.io/badge/-no_respaldada-cf222e) | Clasifica peor que `b` |
| Fricción `φ` → `b` | ![No respaldada](https://img.shields.io/badge/-no_respaldada-cf222e) | `φ` queda sin soporte empírico |
| `b ≥ 1` como régimen superlineal | ![No respaldada](https://img.shields.io/badge/-no_respaldada-cf222e) | Error de selección AIC alto |
| El signo de `b` predice la dirección futura (H3-E, H3-BIS retro) | ![No respaldada](https://img.shields.io/badge/-no_respaldada-cf222e) ![No concluyente](https://img.shields.io/badge/-no_concluyente-8c959f) | Por debajo de la clase mayoritaria |
| Pruebas prospectivas (H3 de Estado, H3-BIS-P, H3-E-P, ACO-A) | ![Pendiente](https://img.shields.io/badge/-pendiente-0969da) | Ventanas de 2026–2027 |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="figures/readme/bt_d_por_dominio_dark.svg">
    <img src="figures/readme/bt_d_por_dominio_light.svg" alt="Distribución del ritmo d por dominio en la corrida única de b(t): 446 de 588 nodos con d menor que cero; en PIB de EE.UU. la mediana es positiva" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="figures/readme/tela_composicion_dark.svg">
    <img src="figures/readme/tela_composicion_light.svg" alt="Tela integrada: 740 trayectorias, 699 series reales (B 446, E3 234, ACO 18, G 1) y 41 sombras" width="100%">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="figures/readme/releases_2026_dark.svg">
    <img src="figures/readme/releases_2026_light.svg" alt="Releases de 2026 con DOI de Zenodo, de V2.2 en marzo a v2.9.0 en diciembre" width="100%">
  </picture>
</p>

<sub>Las figuras de esta portada se generan desde los CSV versionados con
[`figures/readme/generar_figuras_readme.py`](figures/readme/generar_figuras_readme.py).</sub>

---


**Shadow Node Theory** estudia trayectorias relativas entre un hub y un nodo.
Su objeto empírico es la razón `R(t) = métrica_del_hub / métrica_del_nodo`,
resumida —cuando los datos lo permiten— por `R(t) = a·t^b`. El marco también
incluye ACO-A, una descripción separada de la absorción posterior a ciertos
colapsos, y una capa de incertidumbre que distingue observaciones, proyecciones
y reconstrucciones.

SNT es un marco de análisis, no una ley universal ni un predictor validado.
Los resultados dependen del dominio, la ventana, las variables y la calidad de
reconstrucción. La autocorrelación y la selección de casos limitan la
inferencia; 721 registros no equivalen a 721 réplicas independientes.

**Estado de la evidencia.** Cada cifra citada en este README se verifica contra
los CSV versionados con [`reconstruction_real/claims.yaml`](reconstruction_real/claims.yaml)
(`python reconstruction_real/code/verificar_claims.py`; también corre en CI).

## ¿Qué es SNT? Capas y fórmulas

**Capa 1 — Trayectoria relativa**
`R(t) = a·t^b` con `R(t)=métrica_hub / métrica_nodo`

![Trayectorias](figures/trayectorias_Rt.png)

**Capa 2 — Colapso orbital acoplado ACO-A**
`A(τ) = c·τ^Δ`

**Capa 3 — Campo de fricción φ** (postulado por dominio, no medido como campo continuo; sin soporte empírico, ver la postura de evidencia)
`φ: 𝒞 × T → ℝ⁺` , flujo `-∇_γ φ`

![Campo φ](figures/campo_phi.png)

**Capa 4 — Tela de incertidumbre**
Tela integrada de 740 trayectorias con 699 series reales versionadas y 41 sombras. Métricas LOO dominio 50.7%, tono 66.2%. La línea base mayoritaria es 60.5% (dominio) y 63.8% (tono): en dominio la tela queda por debajo de la base ([baseline](reconstruction_real/audits/TELA_CLASIFICACION_BASELINE_2026-10-25.md)).

![Tela incertidumbre](figures/tela_incertidumbre.png)

**Índice de Soberanía Atómica ASI**
`ASI = δH · α / F`. Computable desde datos de comportamiento. Umbral ASI >1 define soberanía (definición, no resultado validado; otros documentos citan 0.167, sin resolver). La «separación perfecta» en datos HackerEarth no está verificada de forma independiente y no se cita como resultado. En cripto se probó y **no pasó**: no anticipa qué altcoins se rezagan mejor que `1 − R²` ([Paso 0, 2026-12-22](reconstruction_real/audits/RESULTADOS_ASI_PASO0_2026-12-22.md)). Ver [glosario](docs/GLOSARIO_SNT.md).

**Formas de colapso y superlinealidad**
- Entrada al radio de Roche → colapso abrupto, Δ negativo, A(τ) decreciente
- Tiempos largos sin fricción → tendencia a superlinealidad b ≥1, régimen de absorción. **Hipótesis no respaldada** por la prueba de conmensurabilidad del polo (veredicto «mixto»): el polo epidémico aparece solo al medir casos acumulados en la ventana de arranque y desaparece con la incidencia en ventanas sobre toda la serie ([conmensurabilidad](reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md))
- La transición depende de φ y de la ventana temporal observada

**Utilidad:** diagnóstico descriptivo de deriva relativa, detección de cambios de régimen, y cuantificación de incertidumbre por dominio.

---

## What is SNT? Layers and formulas

**Layer 1 — Relative trajectory**
`R(t) = a·t^b`

**Layer 2 — Coupled Orbital Collapse ACO-A**
`A(τ) = c·τ^Δ`

**Layer 3 — Friction field φ**
`φ: 𝒞 × T → ℝ⁺`

**Layer 4 — Uncertainty cloth**
Integrated cloth of 740 trajectories (699 real versioned series and 41 shadows). The cymatic view of the cloth is a shape analogy, not a layer of the theory.

**Utility:** descriptive diagnosis of relative drift, regime change detection, and uncertainty quantification.

## Números clave v2.9.0

| Métrica | Valor |
|---|---|
| Casos corpus | 721 |
| Trayectorias tela | 740 |
| Dominio B casos | 446 |
| Dominio E3 reproducibles | 233/234 |
| Dominio B no estimables | 290/446 |
| Cointegración B detectada | 12.3% |
| Mediana potencia EG | 45.9% |
| Tela LOO dominio | 50.7% (base mayoritaria 60.5%) |
| ACO nulos AR(1) p | 0.013 |

*Ver `reconstruction_real/claims.yaml` para verificación completa.*

### Comparación por dominio

| Dominio | Casos | Reproducibles | b estimable | Cointegración / D2 |
|---|---|---|---|---|
| B Países | 446 | — | 156/446 | 12.3% |
| E3 Epidémico | 234 | 233/234 | — | — |
| Cripto | 60 | — | — | mediana D2 1.65 |
| Digital HackerEarth | 4,774 usuarios | — | — | 5-Event Wall |
| Genómico TCGA | 2,746 | — | — | 5-Event Wall 2-5% | [Repo independiente](https://github.com/Inzainos/genomic_agent); no es evidencia de la SNT |

![Distribución D2 Cripto](figures/crypto_d2_hist.png)

EN: Domain comparison table above.

| Afirmación | Estado |
|---|---|
| Las pendientes de B y E3 se reconstruyen desde fuentes versionadas | Reproducible (E3: 233/234) |
| Inferencia sobre `b` en B | Indecidible: 290/446 series no estimables |
| `b` de B como estimación de equilibrio de largo plazo | No confirmado: 93,3% componentes I(1), 12,3% cointegrado detectado — apenas 2–4 pp sobre el tamaño del test (EG sobre-rechaza 8–10% bajo la nula en series cortas, M=3000 versionado). Corregida por tamaño por-n y potencia, la tasa verdadera es ~4–15% (≈9% a la mediana de B con 45,9% de potencia y 9,0% de tamaño a n=69; ponderada por n: 4,2–7,4%). `b` queda como descriptor de deriva ([cointegración](reconstruction_real/audits/COINTEGRACION_HUB_NODO_2026-10-26.md)) |
| `b ≥ 1` como régimen superlineal | No respaldada (error de selección AIC de 22,6% a 96,8%) |
| Relación general fricción `φ` → `b` | No respaldada en tres vías: agrupamiento de dominios (p_perm = 0,053; MixedLM p = 0,57), dominios nuevos pre-registrados (p = 0,39), y por caso dentro de npm (ρ = +0,09, dirección contraria) |
| La forma de la trayectoria identifica el dominio | Sí, en exactitud balanceada; no frente a la línea base cruda |
| La forma de la trayectoria identifica el tono `φ` | No distinguible de asignar tonos al azar entre dominios |
| ACO-A: convergencia descriptiva de `\|log₁₀ m\|` hacia 0 | Más cerrada que la dinámica AR(1) propia (p = 0,013) pero ligada a ventanas acabadas en evento (las de B no convergen) — no interpretada como firma del colapso ([nulos AR(1)](reconstruction_real/audits/NULOS_AR1_ACO_2026-10-26.md)) |
| Prueba prospectiva ACO-A | Cohorte v2 y ventana 2026-09-30 → 2027-09-30. La ADENDA 5 fija la censura de pares sin seguimiento completo y el manifiesto/hash previo al análisis; es posterior al DOI 23678033 y se sellará en un release nuevo antes de evaluar. El backcast histórico fue actualizado bajo esta regla: P1a/P2 respaldadas, P3 inconcluso ([ADENDA 5](reconstruction_real/preregistro/ADENDA5_PROSPECTIVA_DELISTADOS_Y_HASH_2026-10-27.md); [backcast](reconstruction_real/audits/BACKCAST_PROSPECTIVA_2026-10-26.md)) |

## Hallazgos integrados v2.9.0

**Corpus global:** 721 casos, 740 trayectorias, 699 reales + 41 sombras.

**Dominio B Países**
- Casos: 446, no estimables: 290
- Cointegración detectada 12.3% vs 93.3% I(1)
- Tela LOO dominio 50.7%, tono 66.2% (base mayoritaria 60.5% / 63.8%)

**Dominio E3 Epidémico**
- 233/234 reproducibles

**Cripto Eje u**
- 60 pares, mediana D2 1.65, Spearman emb 0.939
- Distribución D2 mostrada arriba, integración macro completada

**Muro de los 5 eventos**
Afirmación de trabajo (no umbral demostrado) en dominios digital y genómico: usuarios con <5 tipos de evento distintos tienen >90% probabilidad de churn; en TCGA, 2-5% de pacientes presentan ≥5 eventos hub simultáneos definiendo el 5-Event Wall. Es el equivalente de diversidad funcional mínima para escapar de la satelización. **Salvedad:** en una medición posterior con la población honesta de HackerEarth la relación es un gradiente suave, sin acantilado en 5 (<5 tipos: 97.4% de churn; ≥5: 86.2%; tasa base 92.7%, que vuelve casi vacío el «>90%»); esa medición vive en Drive y aún no está versionada. En finanzas, «tipo de evento» no está definido. Ver [glosario](docs/GLOSARIO_SNT.md).

**Genomic Topologic Analyzer**
Aplicación genómica independiente, con [repositorio propio](https://github.com/Inzainos/genomic_agent). Su manuscrito (en revisión, [PR #1](https://github.com/Inzainos/genomic_agent/pull/1)) concluye que contar pares de genes desviados da una **señal amplia de alteración del tejido, no un diagnóstico**, y que no demuestra el mecanismo hub-satélite. No es evidencia de la SNT.

**Conclusiones**
SNT funciona como marco descriptivo con incertidumbre cuantificada. No hay evidencia de régimen superlineal general. ACO-A muestra convergencia descriptiva condicionada a ventana de evento.

### Postura de evidencia (auditoría de la teoría, 2026-12-08)

Resumen de [`docs/AUDITORIA_TEORIA_2026-12-08.md`](docs/AUDITORIA_TEORIA_2026-12-08.md) y de las decisiones del autor que la ejecutaron. Se cita completa o no se cita.

| Pregunta | Resultado | Lectura |
|---|---|---|
| Fricción `φ` → `b`, por caso (n = 714: los 721 sin D ni F) | ρ = −0.678 | Descriptivo del agrupamiento por dominio; las filas no son observaciones independientes |
| Lo mismo sin E3 (n = 480) | ρ = −0.116 | Casi toda la correlación por caso la aporta E3, y el `b` de E3 viene de la receta (casos acumulados en la ventana de arranque), no de un régimen ([conmensurabilidad](reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)) |
| Fricción `φ` → `b`, por dominio (6 dominios: A, B, C, E1, E2, E3) | ρ = −0.555, p = 0.25 | No concluyente ([historia](docs/HISTORIA.md)) |
| Fricción `φ` → `b`, nulo preregistrado con 7 dominios nuevos sin COVID | ρ = −0.131, permutación exacta p = 0.39 | No respaldada ([preregistro](reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md)) |
| Polo sin fricción (E3, series crudas OWID) | 176 de 198 estimables significativos con la cota AR(1) conservadora | Robusto como cálculo, pero es efecto de medición: con incidencia en ventanas sobre toda la serie no hay polo (prueba de conmensurabilidad, mixto; [conmensurabilidad](reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)) |
| Corpus v7, exploratorio (3 176 casos en 18 dominios; fricción asignada con los `b` ya vistos) | Por dominio ρ = −0.275, permutación exacta p = 0.16 (15 dominios); por caso ρ = +0.035 | Sin asociación detectable; E4 se suma a E3 como polo sin fricción, con la misma salvedad: es efecto de medición; con incidencia en ventanas sobre toda la serie no hay polo ([v7](docs/DOMINIOS.md#corpus-v7-exploratorio-2026-12-14); [conmensurabilidad](reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)) |
| Disparadores abruptos codificados a ciegas (traslados de capital y ZEE de 1980) | 8 de 8, Wilcoxon unilateral p = 0.0039 (mínimo alcanzable con n = 8) | Respaldada, en una pregunta estrecha y con sesgo de supervivencia de la fuente |
| El signo de `b` predice la dirección futura (H3-BIS retro) | 44.2 % de 206, por debajo de la mayoría (66.5 %) y de la persistencia (51.5 %) | No concluyente; Estado H3 y H3-BIS-P pendientes |
| El signo de `b` predice la dirección futura (H3-E, generación eléctrica, 192 países, panel 2000–2024) | 58.9 % de 192; mayoría 66.7 %; persistencia (60.9 %) | **H3-E no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6)**. H3-E-P pendiente (2027-06-30) |
| ¿`b` decae con la madurez? (H-bt1, nivel del nodo, 7 dominios no vistos) | 6 de 7 dominios bajo su umbral calibrado; 446 de 588 nodos con `d < 0` | **H-bt1 respaldada** ([adenda 2](reconstruction_real/preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md)). No es general: en PIB de EE.UU. `b` sube (mediana de `d` +0.064), y en los dominios ya vistos también sube en B, A2 y Energía. El decaimiento fuerte está en epidemias, internet y móvil, donde bastan el fin de la ola o la saturación. Los nodos no son independientes |
| ¿El ritmo `d` distingue dominios mejor que `b`? (H-bt2) | Exactitud balanceada de 26.9 % con `d` frente a 44.4 % con `b`; azar 14.3 % | **H-bt2 no respaldada**: `d` supera el azar, pero clasifica peor que `b` |
| ¿La subida informa la caída? (`b ⊥ Δ`, equivalencia con margen ±0.3) | Cripto, 242 pares: ρ = −0.119, IC95 [−0.241, +0.007]. npm, 450 paquetes: ρ = +0.114, IC95 [+0.016, +0.209] | Respaldada en las dos cohortes: la asociación, si existe, es pequeña. Se midió en la serie propia, no en `R(t)` |
| ¿El hazard del colapso es positivo a toda edad? | Sí en 663 pares cripto y 27 771 bancos (cualquier fin); en npm, solo 8 de 11 bandas | Respaldada en cripto y bancos, **no respaldada en npm** ([npm](reconstruction_real/audits/RESULTADOS_NPM_2026-10-02.md)). La forma cambia con el dominio |
| ¿`b` de un par mide la relación hub–nodo? (dominio B) | `b` es exactamente la pendiente del hub menos la del nodo; los 446 pares salen de 103 países | **No.** Dice quién creció más rápido ([aditividad](reconstruction_real/audits/ADITIVIDAD_DOMINIO_B_2026-12-23.md)) |
| ¿El ASI anticipa qué altcoins se rezagan? (exploratoria) | ASI − `1 − R²` en AUC: +0.011, IC95 −0.015 a +0.037 | **No pasa**; queda como dato descriptivo ([Paso 0](reconstruction_real/audits/RESULTADOS_ASI_PASO0_2026-12-22.md)) |

En los dominios nuevos `R` es casi siempre un **R-análogo** (cuota contra el resto del sistema): ahí `b < 0` aparece por construcción cuando el total se ensancha y no se lee como «el nodo gana terreno». El marco v34 registra esta postura en su [nota de integración del 2026-12-14](papers/marco_teorico.md#nota-de-integración-2026-12-14--dominios-nuevos-y-postura-de-evidencia-release-280); ningún axioma cambia de etiqueta.

**Postura de `φ` tras la prueba de conmensurabilidad (2026-12-14):** la fricción `φ` queda **sin soporte empírico**. Casi todo su apoyo venía del polo E3 (sin E3, la correlación por caso cae a ρ = −0.116), y ese polo es efecto de medición: aparece solo con casos acumulados en la ventana de arranque, desaparece con la incidencia en ventanas sobre toda la serie, y la misma firma aparece en cualquier nivel medido en su tramo de crecimiento (B, A2, EFIPEM). Veredicto de la regla: mixto ([conmensurabilidad](reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)).

## La idea y sus límites

`R(t)` compara la escala del hub con la del nodo. El exponente `b` describe la
trayectoria dentro de la ventana observada:

| `b` | Lectura descriptiva |
|---|---|
| `b < 0` | La razón disminuye: el nodo gana terreno relativo. |
| `b ≈ 0` | La razón permanece aproximadamente estable. |
| `0 < b < 1` | La razón crece de forma sublineal en el ajuste de potencia. |
| `b ≥ 1` | Banda descriptiva no clasificada; no prueba un régimen superlineal. |

Un ajuste de potencia no demuestra causalidad ni identifica por sí solo el
mecanismo del sistema. En la calibración RC1, el error de selección AIC excedió
el umbral preespecificado del 20% en todos los dominios calibrados. Por ello,
`b ≥ 1` no se interpreta como prueba de aceleración o como régimen físico
confirmado. Véanse [RC1 — superlineal](reconstruction_real/audits/RESULTADOS_RC1_SUPERLINEAL_2026-10-02.md)
y [RC1 — dominios restantes](reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md).

## Evolución

La historia completa — de la hipótesis de escala a la teoría que declara
sus límites, con cada auditoría que retiró una interpretación — vive en
[`docs/HISTORIA.md`](docs/HISTORIA.md).

## Desarrollo empírico por dominio

El corpus consolidado contiene **721 casos**. La tela integrada contiene
**740 trayectorias**: **699 series reales versionadas** (B 446, E3 234, ACO 18,
G 1) y **41 sombras** para casos sin serie temporal cruda versionada. Son dos
conjuntos con propósitos distintos; las sombras no amplían el corpus de casos
reales.

El detalle de cada dominio — qué sobrevivió, qué se retiró y las
auditorías correspondientes — vive en
[`docs/DOMINIOS.md`](docs/DOMINIOS.md).

| Dominio | Casos | Estado en una frase |
|---|---:|---|
| A — ciudades | 4 | No reproducible (1/4, espuria); el 8/8 pre-registrado es el mínimo alcanzable (1/2⁸) |
| B — países | 446 | Reproducible byte a byte (Maddison); sin acoplamiento (comercio); sin cointegración mayoritaria (12,3% detectado; potencia 23–98%) |
| C — estados EEUU | 24 | 23/23 reproducibles (anual); autocorrelación severa |
| D — HackerEarth | 3 | No reproducible; circularidad demostrada |
| E1 — territorial | 4 | No reproducible |
| E2 — biológico | 2 | 1/2 reproducible (E2_01) |
| E3 — epidémico | 234 | 233/234 reproducibles (OWID); polo sin fricción robusto como cálculo, pero efecto de medición: con incidencia en ventanas sobre toda la serie no hay polo (conmensurabilidad, mixto); nace por receta (≥100 casos) |
| F — planetario | 4 | Sin trayectorias R(t) equivalentes |
| G — geoquímico | 1 | Sin b publicado que verificar |
| ACO — colapsos | 18 | Serie cruda versionada; convergencia descriptiva, ligada a ventanas de evento (nulos AR(1) p=0,013) |

### Dominios nuevos (fuera del corpus de 721 casos y de la tela)

Se aplicaron después de cerrar el corpus. **No suman a los 721 casos ni a las 740 trayectorias de la tela, y el único con un resultado confirmatorio a favor es b(t) (H-bt1).** El detalle, con preregistros y adendas, está en [`docs/DOMINIOS.md`](docs/DOMINIOS.md#dominios-nuevos-fuera-del-corpus-de-721-casos).

| Dominio | Unidad | Estado en una frase |
|---|---|---|
| Estado (Paraguay; DNCP + MEF) | entidad compradora | 372 entidades. H1 y H2 exploratorias (años ya vistos, sin veredicto): τ de Kendall 0.34–0.56 entre años; porción municipal del licitado 5.73 % en 2025 con una serie inestable (0.06 %–18.05 %). H3 confirmatoria preregistrada y congelada; se prueba con el release completo de 2026 posterior al 2027-01-31 |
| Finanzas — BIS (flujos entre países) | país o jurisdicción contraparte | H3-BIS retro corrida una vez: no concluyente (resultado arriba). H3-BIS-P pendiente de la publicación del BIS 2026-Q4 |
| Finanzas-mundo (Banco Mundial) | país | Descriptivo, sin preregistro: R-análogo de morosidad en 143 países (81 con `b < 0`, 58 con `0 ≤ b < 1`, 4 en la banda `b ≥ 1`). Las cifras se reproducen desde el script y los CSV; el texto original se recuperó y verificó por reconstrucción (SHA-256 y MD5 declarados coinciden; ver `docs/cierre-huecos-2026-12-10/item1-finanzas-mundo-original.md`). Usa vocabulario anterior a la depuración del glosario |
| Ueno (caso, Paraguay) | un caso | Modelo descriptivo con bandas Roche, n = 1: 31 meses con `R(t)`, b = 0.8234 (R² = 0.9108) en la serie completa. El umbral de Roche-R se lee de la propia tabla (circular, glosario §3). No generaliza |
| Energía (generación eléctrica, OWID) | país | Preregistro sellado el 2026-12-14. H3-E corrida una vez sobre el panel 2000–2024 (193 países): H3-E no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6). H3-E-P pendiente (datos de 2026; fecha límite 2027-06-30). La parte subnacional (ANDE, Itaipú, Yacyretá, Acaray) es exploratoria y pendiente del dato |
| b(t) — `b` como variable de estado (gripe A(H1N1)pdm09, ébola, cólera en Yemen, internet, móvil, PIB real de EE.UU. y de Brasil) | nodo, en 7 dominios de prueba | Preregistro sellado el 2026-12-14 ([preregistro](reconstruction_real/preregistro/PREREGISTRO_BT_2026-12-14.md); [adenda 0](reconstruction_real/preregistro/ADENDA0_BT_DOMINIOS_EPIDEMICOS_2026-12-14.md), dominios epidémicos sustituidos; [adenda 1](reconstruction_real/preregistro/ADENDA1_BT_ESTRUCTURA_Y_SCRIPT_2026-12-14.md), fuentes, estructura y SHA del script; [adenda 1b](reconstruction_real/preregistro/ADENDA1B_BT_PRUEBAS_Y_CALIBRACION_2026-12-14.md), pruebas con datos reales de entrenamiento; [adenda 1c](reconstruction_real/preregistro/ADENDA1C_BT_UMBRAL_CALIBRADO_2026-12-15.md), umbral calibrado por dominio). H-bt1: `b` decae con el tiempo; H-bt2 (confirmatoria): la tasa de decaimiento identifica el dominio. **Corrida una vez el 2026-12-15 ([adenda 2](reconstruction_real/preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md)): H-bt1 respaldada, H-bt2 no respaldada** (resultado arriba). El decaimiento no es general: en PIB de EE.UU. `b` sube |
| Medios, Salud | — | Sin análisis SNT y sin resultado. Hay inventario de datos y de licencias en [`docs/cierre-huecos-2026-12-10/`](docs/cierre-huecos-2026-12-10/): Medios tiene una ventana de 30 días descargada (GDELT), medida solo en cobertura; Salud tiene definiciones de hub y sombra propuestas, pendientes de confirmación del autor, y sigue sin los CSV de SICIAP |

## Zenodo y SSRN

- **Cita recomendada (todas las versiones):** concept DOI
  [10.5281/zenodo.19027089](https://doi.org/10.5281/zenodo.19027089). Siempre
  resuelve a la última versión publicada. El DOI propio de v2.9.0 es
  [10.5281/zenodo.25228211](https://doi.org/10.5281/zenodo.25228211).
- **DOIs por versión** (verificados contra la API de Zenodo el 2026-12-15; el
  título es el que quedó registrado en Zenodo):

| Versión | DOI | Fecha | Nota |
|---|---|---|---|
| V2.2 | [10.5281/zenodo.19131327](https://doi.org/10.5281/zenodo.19131327) | 2026-03-20 | |
| 2.3.1 | [10.5281/zenodo.19446521](https://doi.org/10.5281/zenodo.19446521) | 2026-04-07 | Anterior a la línea de 721 casos; no es el DOI de ese corpus |
| 2.5.0 | [10.5281/zenodo.20939219](https://doi.org/10.5281/zenodo.20939219) | 2026-06-28 | |
| v2.7.1 (primer archivo) | [10.5281/zenodo.23653089](https://doi.org/10.5281/zenodo.23653089) | 2026-10-26 | Sin los preregistros de la ronda 2026-10-26 |
| 2.7.1 | [10.5281/zenodo.23661819](https://doi.org/10.5281/zenodo.23661819) | 2026-10-26 | Con los preregistros; sin las ADENDAS 2–3 tardías |
| 2.7.2 | [10.5281/zenodo.23675319](https://doi.org/10.5281/zenodo.23675319) | 2026-10-26 | Título registrado «v2.7.1» (error de metadatos) |
| 2.7.3 | [10.5281/zenodo.23678033](https://doi.org/10.5281/zenodo.23678033) | 2026-10-26 | Sello previo a la ADENDA 5; título registrado «v2.7.1» |
| 2.7.4 | [10.5281/zenodo.23684731](https://doi.org/10.5281/zenodo.23684731) | 2026-10-27 | Sello del protocolo con la ADENDA 5; el hash de la ventana futura aún no existe |
| v2.7.5 | [10.5281/zenodo.23955730](https://doi.org/10.5281/zenodo.23955730) | 2026-11-04 | Título registrado «v2.7.4» (el tag se cortó antes de actualizar README y `CITATION.cff`) |
| v2.7.5.1 | [10.5281/zenodo.23958082](https://doi.org/10.5281/zenodo.23958082) | 2026-11-04 | Mismo error de título («v2.7.4»); manifiesto `zenodo_manifest_v2.7.5.1.md` |
| v2.8.0 | [10.5281/zenodo.23959201](https://doi.org/10.5281/zenodo.23959201) | 2026-12-14 | Título y versión desde `.zenodo.json`; incluye `MANIFIESTO_SHA256.txt` del tag |
| v2.9.0 | [10.5281/zenodo.25228211](https://doi.org/10.5281/zenodo.25228211) | 2026-12-15 | Sello del preregistro b(t) con las adendas 0, 1, 1b y 1c, antes de la corrida |

  Desde v2.8.0 el título y la versión de Zenodo salen de
  [`.zenodo.json`](.zenodo.json), y una prueba de CI exige que `.zenodo.json`,
  `CITATION.cff`, `pyproject.toml` y el README declaren la misma versión
  (y que coincida con el tag cuando lo hay).
- **Preprint en SSRN:** [abstract 6418778](https://ssrn.com/abstract=6418778).
  El manuscrito vigente es la **r33** (2026-10-26, base v2.7.1, subida por el
  autor): añade la tela de incertidumbre integrada y los dos controles
  nuevos (nulos AR(1), cointegración) en el Abstract y el §16; el resto es
  r32 sin cambios. No se presenta como arbitrado.
- **Archivos del manuscrito:** r33 [inglés](papers/snt_ssrn_v33_EN.md) ·
  [español](papers/snt_ssrn_v33.md); r32 (histórico):
  [inglés (PDF)](papers/snt_ssrn_v32_EN.pdf) ·
  [español (PDF)](papers/snt_ssrn_v32.pdf).
- **Cita del software:** [`CITATION.cff`](CITATION.cff), con el concept DOI
  y el historial de identificadores publicados.

### Lo que no se presenta como hallazgo establecido

- Los valores p por caso no son pruebas independientes: existe dependencia
  temporal y agrupación por dominio.
- `b ≥ 1` no identifica por sí solo superlinealidad ni aceleración.
- La fricción `φ` está postulada por dominio, no medida como campo continuo, y
  queda sin soporte empírico: casi todo su apoyo venía del polo E3, que la prueba de
  conmensurabilidad atribuye a la medición ([conmensurabilidad](reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)).
- El eje `u` no tiene definición operativa y no se rellena con un proxy.
- Las sombras generadas a partir de ajustes no son series observadas ni nuevas
  réplicas; una forma en la tela tampoco demuestra un mecanismo causal.
- La asociación descriptiva entre variables, la clasificación exploratoria y
  la convergencia de ACO no establecen capacidad predictiva ni universalidad.
- **El signo de `b` no está confirmado como predictor de la dirección futura.**
  H3-BIS (perfil retro, preregistrado y corrido una vez, 2026-12-08): con `b`
  congelado sobre 2000–2019, el signo acertó la dirección de ΔR 2019→2025 en
  44.2 % de 206 contrapartes, frente a
  66.5 % de la clase mayoritaria y
  51.5 % de la persistencia (veredicto de la regla: no concluyente).
  **H3-E no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6)**:
  con `b` congelado sobre 2000–2019 (dominio Energía, preregistrado y corrido
  una vez, 2026-12-14), el signo acertó la dirección de R 2019→2024 en
  58.9 % de 192 países, y la persistencia acierta el 60.9 %
  ([adenda 3 de Energía](reconstruction_real/preregistro/ADENDA3_ENERGIA_RESULTADO_2026-12-14.md)).
  Las pruebas prospectivas (H3 de Estado, H3-BIS-P y H3-E-P) siguen pendientes
  ([adenda 3 del BIS](reconstruction_real/preregistro/ADENDA3_BIS_RESULTADO_RETRO_2026-12-08.md)).

## Fuentes, datos y auditorías

- [Estado empírico y reproducibilidad por dominio](reconstruction_real/README.md)
- [Corpus consolidado v6](reconstruction_real/data/snt_corpus_REAL_v6.csv)
- [Tela integrada v2](reconstruction_real/audits/TELA_V2_INTEGRADA_2026-10-21.md)
- [Implementación de la capa de incertidumbre](reconstruction_real/audits/TELA_DE_INCERTIDUMBRE_2026-10-21.md)
- [Clasificación de la tela por forma y tono](reconstruction_real/audits/TELA_CIMATICA_2026-10-21.md) (el archivo conserva el nombre histórico «capa cimática»; es una analogía de forma, no una capa de la teoría)
- [Marco teórico v34](papers/marco_teorico.md)
- [Fuentes, ediciones y checksums](data/FUENTES.md)
- [Mapa de estatus de la teoría](docs/REORGANIZACION_SNT_2026-12-23.md) (borrador en revisión): qué se sostiene, qué está abierto y qué se retiró
- Índices: [auditorías](reconstruction_real/audits/README.md) ·
  [preregistros](reconstruction_real/preregistro/README.md) · [documentos](docs/README.md) ·
  [casos de uso externos](CASOS_DE_USO.md)

Las fuentes propietarias o no redistribuibles se identifican en sus informes.
Los valores ausentes permanecen ausentes; no se imputan como cero.

## Reproducir

Usa el entorno local descrito en [AGENTS.md](AGENTS.md). Desde la raíz:

```bash
flake8 .
python -m compileall -q code reconstruction_real dashboard delta
python reconstruction_real/code/build_aco_v29.py
pytest reconstruction_real/tests          # incluye claims y auditoría integral
python reconstruction_real/code/verificar_claims.py
```

La prueba de línea base y permutación de la tela se regenera con
`python reconstruction_real/code/tela_clasificacion_baseline.py` (≈2,5 min,
semilla fija).

La prueba del corpus B y las auditorías completas pueden requerir más tiempo.
Consulta las instrucciones de cada informe antes de descargar datos o
regenerar resultados.

## Estructura

- `reconstruction_real/` — corpus, metodología, código, auditorías y pruebas.
- `papers/` — marco teórico v34 y documentos de investigación.
- `code/` — utilidades y scripts activos compartidos.
- `data/` — datos versionados y procedencia.
- `figures/` — figuras de resultados vigentes.
- `delta/` — motor independiente de señales de cripto y bolsa.
- `dashboard/` — dashboard Streamlit.
- `Legacy/` y `archive/` — material histórico supersedido; no citar como
  evidencia vigente.
- El **Genomic Topologic Analyzer** tiene repositorio propio desde 2026-10-20:
  [`Inzainos/genomic_agent`](https://github.com/Inzainos/genomic_agent) (independiente; historial completo preservado en la rama `genomic-agent-split` de este repo).

## Marco y cita

El marco activo es **v34**; la información de cita está en
[`CITATION.cff`](CITATION.cff). Contribuye mediante una rama y un pull request;
no hagas commits directamente a `main`. Cada resultado nuevo debe incluir
fuente, receta reproducible y límites de inferencia; registra los cambios en
[`CHANGELOG.md`](CHANGELOG.md).

## Evolución modular

### Módulo 0 – Base SNT

**Primera capa – Trayectoria relativa**
`R(t)=a·t^b` con `R(t)=métrica_hub / métrica_nodo`. Ajuste log-log `log R = log a + b log t`.

| b | Lectura descriptiva |
|---|---|
| b < 0 | La razón disminuye en la ventana |
| -0.1 < b ≤ 0.05 | Aproximadamente estable |
| 0.05 < b ≤ 0.3 | Crece despacio |
| 0.3 < b < 1 | Crece de forma sublineal |
| b ≥ 1 | Banda descriptiva no clasificada como superlineal |

Los cortes son convenciones de lectura, no regímenes probados: el signo de `b`
no predice la dirección futura mejor que las líneas base (ver «Lo que no se
presenta como hallazgo establecido»). Cuando `R` es la cuota de una entidad
frente al resto del sistema (Estado, BIS, Finanzas-mundo), `b < 0` aparece por
construcción si el total se ensancha o unas pocas entidades crecen; en esos
casos no se lee como convergencia ni como leapfrog.

Figura: `figures/trayectorias_Rt.png`

Umbral de activación 10-15%. Trigger abrupto vs gradual.

**Definiciones nodales**
Nodo Hub: absorbe energía productiva residual y aumenta masa gravitacional.
Nodo Sombra: producción extraída sistemáticamente, divergencia progresiva.
Proximidad Crítica: umbral de extracción > regeneración.

**Taxonomía de cinco niveles (N0–N3 y E).** Propuesta del autor, estatus B: no está operacionalizada ni medida (hub y sombra no tienen observable por dominio). La tabla de niveles y sus salvedades están en el [glosario](docs/GLOSARIO_SNT.md), §4.

Figura: distribución de ley de potencia `figures/trayectorias_Rt.png`

**Nodo Atómico**
RQ recursos cuantitativos extractables, RL cualitativos inherentes.

`ASI = δH·α / F`

| Componente | Fórmula | Lectura |
|---|---|---|
| δH | -sum(p_i log2 p_i) normalizado [0,1] | Diversidad de problemas |
| α | eventos_autónomos / total | Autonomía de decisión |
| F | tanh(std/mean/2) | Caos interno |

Umbral ASI>1 define soberanía (definición, no resultado validado; otros documentos citan 0.167, sin resolver; ver la sección de ASI arriba).
Figura: `figures/campo_phi.png`

**Muro de 5 eventos**
5-Event Wall: afirmación de trabajo, no umbral demostrado. La medición con la población honesta de HackerEarth muestra un gradiente suave, sin acantilado en 5 (ver la salvedad en «Hallazgos integrados»).

**Dataset EFIPEM 1989-2025 (Fuente: INEGI, Estadística de Finanzas Públicas Estatales y Municipales)**
**31 estados (sin la Ciudad de México): 23 convergencia leve / 8 satelización leve / 0 superlineal; con control de autocorrelación, 20 a 26 de 31 significativos (cota AR(1)) y 24 de 31 con Newey-West.**
R = total de los 31 gobiernos estatales / estado (hub/nodo), una serie por estado (el total de ingresos es igual al de egresos en los 1 147 entidad-años, así que Ingresos y Egresos dan la misma serie); bandas: convergencia leve −1 < b < 0, satelización leve 0 ≤ b < 1, superlineal b ≥ 1; b va de −0.361 a 0.370, media −0.063, mediana −0.094; 27 de 31 significativos sin corregir. Descriptivo sobre años ya vistos, sin preregistro. Reproducible desde el repo: crudo de INEGI, script y salidas en [`reconstruction_real/data/efipem/`](reconstruction_real/data/efipem/LEEME.md) (`efipem_ajuste.py`).
- **Nota de cuota (auditoría 2026-12-08, fila 26):** el total incluye al propio estado (R = 1 / cuota del estado) y no incluye a la Ciudad de México.
- **Reproducción de lo publicado (cifras de 62, desde 2026-11):** la receta original suma todos los niveles de desglose de INEGI (Tema, Capítulo, Concepto, Partida), así que cuenta cada peso varias veces, y trata Ingresos y Egresos como 62 ajustes. Reproduce exactamente: 62 ajustes, media b = −0.049, mediana −0.074; b < 0: 43 casos, 0 ≤ b < 1: 19, b ≥ 1: 0. Ingresos media −0.054, Egresos media −0.045. Control de autocorrelación (el del corpus): ρ mediana 0.483 y n_eff mediano 12.91; significativos 49 de 62 sin corregir, 35 a 46 con la cota AR(1) y 44 con Newey-West.
- Con solo el nivel «Tema» y contando las dos series duplicadas: media −0.063, mediana −0.094; 46 / 16 / 0 en las mismas bandas; 54 de 62 sin corregir, 40 a 52 con la cota AR(1) y 48 con Newey-West. Son las mismas 31 series del titular, contadas dos veces.
- Lectura: convergencia fiscal relativa dominante (b < 0 en la mayoría), sin superlinealidad ni ACO calificable.

### Módulo 1 – ACO-A

**Criterio ACO**
1. Extinción funcional del hub o nodo
2. Absorción de recursos por nodo específico identificable
`A(τ)=c·τ^Δ`

**Formas de colapso**

| Modo | Característica |
|---|---|
| Regulado | Suave, no acelerante |
| Craquelado | Quiebres por fricción |
| Caída a piso | Asintota operacional |
| Acantilado catastrófico | Super-exponencial |
| Barrido logístico | Captura de nicho |

Ratio de Roche, ventanas cortas de colapso vs ventanas largas régimen superlineal.
Colapso lento que tiende a colapso.

Figura: `figures/fig_aco_v29_absorption.svg`

Hallazgo RC1: b≥1 no identifica régimen superlineal por sí solo; requiere persistencia. Error de selección AIC supera umbral 20%.

Corpus ACO 18 casos verificados, figuras `figures/fig_aco_v29_absorption.svg`.

### Módulo 2 – Tela de incertidumbre

Capa de proyección θ=(B,V,ρ,W,λ). Tono φ.

| Métrica | Valor |
|---|---|
| Trayectorias tela | 740 |
| Series reales | 699 |
| Sombras | 41 |
| LOO dominio | 50.7% (base mayoritaria 60.5%) |
| LOO tono φ | 66.2% (base mayoritaria 63.8%; en LODO, exactitud balanceada 36.4% contra 33.3% de azar) |

Figura: `figures/tela_incertidumbre.png`

Cubo ontológico especulativo fuera del cuerpo axiomático.
