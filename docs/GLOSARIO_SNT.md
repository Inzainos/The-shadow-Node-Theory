# Glosario SNT — términos con estatus A / B / C

**Fecha:** 2026-12-03
**Estado:** borrador para auditoría en GitHub. **No modifica el marco v34** (`papers/marco_teorico.md`) ni `claims.yaml`.
**Origen:** reporte interno «Definiciones SNT en Drive vs repo» (2026-12-03), glosario preparado por Muse (Mole) y auditoría de Claude del mismo día. Los nombres de los términos del 9–12 nov los sacó Mole; las definiciones asociadas son del autor (Elán).
**Repo de referencia:** HEAD `5262487` (v2.7.5.1, marco v34).

> **Fuentes no versionadas.** Varias citas apuntan a documentos que viven en Drive y **no están en este repo**: `TEORIA_ATRAS_ADELANTE.md`, `NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md`, `propuesta-D01-D02-2026-11-12.md`, `muro-5-eventos.md`, `backcast-roche-notas.md` y los manuscritos v22/v23/PLOS/PCSY. Se marcan **(Drive)**. Hasta que se suban a `docs/` con su SHA-256 (regla de procedencia de `AGENTS.md`), esas citas no son verificables desde el repo. Lo que sí se verificó contra el repo lleva ruta y línea.

---

## 1. Criterio y estatus

Cuatro filtros para que un término entre:

1. **Operacionalizable:** tiene una métrica o un observable.
2. **Sin choque** con una definición vigente en el marco v34.
3. **Un nombre, una definición.**
4. **No circular:** no depende de un instrumento retirado ni se lee de los mismos datos que luego clasifica.

| Estatus | Significado | Uso |
|---|---|---|
| **A** | Está en el marco o se midió | Definición vigente |
| **B** | Propuesta del autor, sin operacionalizar | Nota de propuesta; no es definición vigente |
| **C** | Analogía o divulgación | Solo en apartado de divulgación, nunca en el cuerpo teórico |

Columna adicional **Medido**: *sí* (hay dato versionado que lo respalda), *no* (está escrito en el marco pero nunca se midió), *caso* (medido en un solo caso, sin generalizar).

---

## 2. Términos base del marco (A)

Son los términos contra los que se definen los B. Sin ellos, los B quedan colgando.

| Término | Definición vigente | Medido | Fuente |
|---|---|---|---|
| **Hub** | Nodo dominante que absorbe la energía productiva residual de los nodos sombra y aumenta su masa gravitacional. | no | `README.md:313`; manuscritos v22/v23 **(Drive)** |
| **Nodo sombra** | Producción extraída sistemáticamente por un hub, con divergencia progresiva. **Tres sentidos conviven** (ver §6): extracción (v2), proyección Π_θ(𝒞) (v34, Axioma 0.2) y ampliado a entidad/contrato/norma/ausencia de protocolo (docs Ueno). | no | `README.md:314`; `papers/marco_teorico.md` (v34, Axioma 0.2) |
| **R(t)** | Razón hub/nodo en el tiempo; ley de potencia `R(t) = a·t^b`. | sí (con las salvedades de autocorrelación de `README.md` y `reconstruction_real/audits/`) | `AGENTS.md`; `README.md` |
| **b** | Exponente de R(t). b > 0 satelización; b < 0 convergencia/leapfrog. **Esa lectura solo vale si pasa la regla R-CSA** (§2.1); sin control sin arista, b se reporta como descriptor de la deriva de R. | sí (ídem) | `README.md`; regla R-CSA (2026-12-30) |
| **Δ / ACO-A** | Capa de colapso orbital acoplado: `A(τ) = c·τ^Δ`, absorción posterior al colapso. | sí, descriptivo; la prueba prospectiva está en curso | `papers/SNT_Colapso_Acoplado.md`; `README.md` |
| **Tela de incertidumbre / Axioma 0** | Lienzo del cubo 𝒞(u, m, τ): m = R, τ = fase normalizada, **u = NULL en todos los dominios**; φ postulado. 740 trayectorias (699 reales + 41 sombras). | sí (reproducible; no es clasificador fiable de dominio) | `papers/marco_teorico.md`; `reconstruction_real/data/tela_de_incertidumbre.csv` |
| **Nivel Exógeno** | El literal «Nivel Exógeno» no existe en el repo; el README usa «E Exógeno» (nivel E). | — | `README.md` |

### 2.1 Regla R-CSA (control sin arista)

Aprobada por el autor el 2026-12-30 (18:10, hora de Tlaxcala). Origen: el estudio de los 6 hubs de npm y su placebo y control, donde H1 y H2 de debug se retiraron porque paquetes **sin la arista** mostraban el mismo b.

1. **Ningún b > 0 se lee como satelización, ni ningún Δb como efecto de un evento, sin un control sin la arista.** El control usa el **mismo hub** (mismo numerador de R) y nodos que **no** tienen la arista que se estudia, emparejados por edad y tamaño, sorteados con semilla fija y de una fuente declarada antes de mirar.
2. **La comparación que cuenta es nodo contra control**, no b contra 0. La hipótesis se respalda solo si el nodo supera a su control en la dirección predicha, con la prueba y el umbral fijados en el preregistro.
3. **Antes y después se miden con la misma longitud** de tramo (o con t continuo), nunca con tramos de longitudes distintas y t reiniciado.
4. **Todo efecto atribuido a un evento lleva placebo:** las mismas unidades con fechas falsas sin evento, cuya ventana posterior no contenga el evento real.
5. **La interpretación de cada combinación de resultados se escribe antes de correr**, en el preregistro.
6. **Si no hay control posible**, el resultado se reporta como descriptivo: «R creció con exponente b», sin las palabras satelización, absorción o colapso como explicación.
7. **Los resultados ya publicados no se reescriben en silencio:** se revisan uno por uno con el inventario de sesgo de control (2026-12-30) y cada cambio queda en el CHANGELOG con su motivo.

**Excepciones:** pruebas cuyo resultado ya es negativo o que ya tienen un control equivalente (redes revueltas en el paper genómico v3, línea base fuera de muestra en H3-E y H3-BIS) no necesitan repetirse.

### Decaimiento — tres sentidos, no mezclar

1. **Salida de la bifurcación del colapso** (absorción terminal, la mide Δ). Marco v30 §4.3.
2. **Los 5 modos de colapso ACO-A** (Regulado, Craquelado, Caída-a-piso, Acantilado Catastrófico, Barrido Logístico). Dos se llaman literalmente «Decaimiento». La frase «5 modos de decaimiento» no existe.
3. **Señal por país del Banco Mundial** (pendiente OLS adversa sobre 9 indicadores bancarios; 92 de 216 países con ≥1 señal). Ese documento dice: «decaer no es colapsar». Ver `docs/ueno-2026-11-07/finanzas-mundo-snt.md`.

---

## 3. Términos que entran

### A — Definición vigente

| Término | Definición | Medido | Fuente |
|---|---|---|---|
| **Leapfrog** | b < 0 + salto directo al nivel exógeno sin pasar por los intermedios. Entra **sin redefinir**. *Alias en v30:* «Ruptura asintótica» (título de `marco_teorico_v30.md` §2.4: «La Estrategia Leapfrog: Ruptura Asintótica»). | parcial: un solo caso (Querétaro) con etiqueta en disputa (§7) | v2.0 en adelante; README «b < 0 \| Convergencia / leapfrog»; `papers/marco_teorico_v30.md:1618`; `papers/snt_ssrn_v30.md:211` |
| **Colapso** | Punto de bifurcación: al colapsar, el sistema decae (absorción terminal, lo mide Δ) o brinca (leapfrog). «Colapso no es muerte, es bifurcación entre decaer y brincar.» El camino depende de las reservas del nodo (criterio RC4). **No es lo contrario del leapfrog.** | descriptivo | `papers/marco_teorico_v30.md` §4.3; `papers/marco_teorico.md:100` (v34) |
| **Trayectorias del Muro** | Cuatro trayectorias tipo (v31): 0→5 completo (absorción terminal); 0→4 + leapfrog; 0→3 + estancamiento; 0→2 + reversión. El muro no es un umbral binario: es una secuencia de estados. | **no** (el «≈4 % de incertidumbre» y la «alta confianza» de v31 son afirmaciones, no resultados) | `papers/marco_teorico_v31_patch.md:70-84`; `papers/CHANGELOG_marco.md:96-97` |
| **Ruptura Cinética** | Perturbación exógena Ω(t) que supera el umbral de contención: el organismo dominante destruye los enlaces de comunicación del rival y fuerza la transferencia de jurisdicción. Escala macro (superorganismos: países, bloques). | no | `papers/marco_teorico_v30.md:833` |
| **ASI — fórmula** | `ASI = (δH × α) / F`: δH entropía de Shannon de la distribución de tipos de evento; α = eventos autónomos / total; F = tanh(std/mean/2). | **no validado** (ver nota) | `README.md:49`; PLOS §4 **(Drive)** |
| **φ (campo de fricción)** | Campo escalar `φ: 𝒞 × T → ℝ⁺` **postulado por dominio, no medido** como campo continuo. Tonos categóricos: `nula`, `alta`, `media`, `variable`, `fisica`. La relación general fricción → b **no está respaldada** (README «Qué se sostiene»). | no | `README.md` Capa 3 y tabla «Qué se sostiene»; `papers/CHANGELOG_marco.md:24-30` |

**Nota ASI.** El README llama la separación en datos HackerEarth «perfecta»; esa cifra no está verificada de forma independiente y no se cita como resultado. En el reporte interno, el manuscrito PCSY R1 retira «precision = 1.0» y deja ROC-AUC = 0.715 **(Drive, no verificado desde el repo)**. El umbral no está resuelto: `README.md:49` dice «ASI > 1 define soberanía» y `docs/ueno-2026-11-07/finanzas-mundo-snt.md:253` cita «umbral 0.167». Las fases por umbral (<0.016, 0.016–0.167, 0.167–1.0, ≥1.0) se leen de los manuscritos **(Drive)** y quedan como pregunta abierta, no como definición. **Sentido único (decisión del autor, 2026-12-08):** ASI es el Índice de Soberanía Atómica, el que se maneja desde el inicio de la teoría. Ningún otro concepto usa esa sigla; los documentos de Ueno no definen un ASI distinto.

### A-caso — medido en un solo caso, no es término del marco

| Término | Definición | Fuente | Salvedades |
|---|---|---|---|
| **Roche** (bandas) | Roche-C = fondos públicos en Ueno / patrimonio efectivo (umbral > 1.0). Roche-R = R(t) = Ueno / resto del sistema (umbral > 0.10). Roche-S = solvencia reportada / mínimo legal 12 % (umbral < 0.50). Metáfora del autor; **no es término oficial BCP/MEF ni el teorema de Rouché**. | `docs/ueno-2026-11-07/backcast-roche-notas-v3.md`; `modelo-ueno-resultados-v3.md` | El umbral 0.10 de Roche-R se lee de la propia tabla («primer umbral observable»): es **circular** (filtro 4). La discrepancia balance-Tesoro (Gs 557,038M, mar 2026) sigue sin resolver. Los contrafactuales de las bandas son hipótesis de trabajo. |

---

## 4. B — Propuesta del autor, sin operacionalizar

| Término | Propuesta | Fuente | Nota / pendiente |
|---|---|---|---|
| **Fractura** | Forma visible del decaimiento. | Autor, 2026-11-09 (TEORIA §(c)) **(Drive)** | Coherente y sin choque, pero «decaimiento» tiene tres sentidos (§2); falta el observable. |
| **Breach** (+ / −) | Alias de cruzar el Muro de 5 Eventos: positivo = 4 + leapfrog (v31); negativo = 0→5 absorción. | Autor, 2026-11-12, nota de voz (propuesta-D01-D02 §0) **(Drive)** | **Contradicción interna:** se define como «cruzar el muro de 5», pero el positivo ocurre en 4 + leapfrog, antes de completar los 5. Hay que elegir una cuenta. Verificar la transcripción de la nota de voz antes de canonizar. «Breach» no existe como término SNT en el repo (el único hit es una cuota de HackerEarth). |
| **Puente** | Conexión efímera de inicio entre dos nodos del mismo nivel; se crea en la conjunción, se rompe en la ruptura, no se reconstruye. | Autor, 2026-11-09 (TEORIA adenda) **(Drive)** | Choca con el «puente» de los docs Ueno (el fideicomiso, estructura permanente que cobra por traducir) y con la plantilla por dominio de `finanzas-mundo-snt.md` (corresponsalía, offshore, remesas). Marcar el de Ueno como otro objeto o renombrarlo. Abiertas: ¿puede ser una persona?, ¿siempre es efímero? |
| **Disonancia** (estado por nodo) | Cuando un nodo supera al hub central entra en disonancia; empieza a descentralizar flujos de poder y el sistema **puede** entrar en decaimiento o fractura. El hub central también es un nodo. | Autor, 2026-11-09 y 2026-11-12 **(Drive)** | **Problema del cruce:** «un nodo supera al hub» es el mismo evento que el salto/switchover («el nodo chico supera al grande»), con consecuencia contraria. Nadie dice qué decide cuál de los dos es, y no hay observable: en Ueno R < 1 en toda la serie, así que el cruce nunca se midió. Hasta resolverlo, **no se escribe como hecho**. Sin «cognitiva» ni «fase de retroceso». |
| **Hub distribuidor** (subtipo) | Hub que distribuye/redistribuye energía activamente entre todos sus nodos. | Autor, 2026-11-09 **(Drive)** | **No reemplaza** al hub del marco: la sombra se define por lo que el hub extrae, y si el hub pasa a ser distribuidor la sombra pierde su base. Entra solo como subtipo, con la métrica por dominio que hoy falta. |
| **Luz** (autor) | Energía cinética que libera un sistema complejo / nodo en movimiento que no está en decaimiento ni entró en ACO-A; «ASI crea luz, nunca al revés». | Autor, 2026-11-09 **(Drive)** | **No es definición vigente.** «Cinético» no aparece en los manuscritos; no hay derivación luz → ASI; el cimiento (ASI) tiene historial débil. El propio autor la marcó como una definición que no se oye bien. Se conserva como nota. |
| **φ de Ueno** (secuencia de captura) | Secuencia observable de captura normativa en 5 pasos (9 nov 2023 → jun–oct 2026). «No es una métrica con unidad.» | `docs/ueno-2026-11-07/modelo-ueno-resultados-v3.md` | Los 5 pasos se eligieron **a posteriori** y se mapean al «5» del muro: el «5/5 negativos» no podía fallar. No se usa como evidencia del muro. Distinto del φ del repo y de H-φ. |
| **Muro de 5 Eventos — lectura bipolar** | 5 eventos negativos → colapso; 5 positivos → salto. | `docs/ueno-2026-11-07/forecast-ueno-2026-11-06.md` §7.2 | Propuesta para el caso Ueno. **No redefine el leapfrog** (que sigue siendo b < 0). La reconciliación muro-b es hipótesis. «Tipo de evento» en finanzas **no está definido** (candidatos: bancos, instrumentos, contrapartes), así que en finanzas el muro es analogía, no medición. |
| **Taxonomía de cinco niveles (N0–N3 y E)** | **N0 Macro-Hub Central:** absorción unidireccional, limitante K_max, respuesta inmunológica. **N1 Atractores Secundarios:** preferential attachment propio, drenado por N0. **N2 Bypass Logístico:** intercepta el desbordamiento de N0, crecimiento parasitario. **N3 Nodos Sombra Profundo:** extracción unidireccional, flujo compuesto w(N3→N1)+w(N3→N0). **E Exógeno:** inyecciones externas, exogeneidad dimensional. | Autor. Tabla del README (Módulo 0) hasta 2026-12-08; retirada del cuerpo del README el 2026-12-09 por decisión del autor. `docs/taxonomia-llenada.md`; `docs/NOMBRES-ACORDADOS-TAXONOMIA-2026-11-10.md` | **No operacionalizada.** Hub y sombra tienen «Medido: no» (§2), así que los niveles no tienen observable por dominio. En Finanzas-mundo los niveles se asignaron por cuota de reservas con cortes de 10 %, 3 % y 1 % (`docs/ueno-2026-11-07/finanzas-mundo-snt.md`); la auditoría del 2026-12-08 (fila 24) los califica de arbitrarios. Entra como propuesta de lenguaje, no como clasificación medida. |

### Término local de dominio (no es B)

| Término | Uso | Salvedad |
|---|---|---|
| **Luz de costo → «costo de visibilidad»** | Lo que cuesta estar en regla en un dominio (en finanzas: capital, provisión, auditoría, cuota al fondo de garantía, límite a partes relacionadas). | Es una operacionalización por dominio, no la luz del marco. **Renombrada a «costo de visibilidad» (2026-12-04)** en `docs/ueno-2026-11-07/finanzas-mundo-snt.md` y en el esqueleto `docs/taxonomia-por-dominio.md`. Quedan con el nombre anterior, sin tocar: los guiones de video y podcast (audio ya producido, ver `docs/ueno-2026-11-07/NOTA_GUION_FORMULA_SOMBRA.md`), los documentos de auditoría (registro histórico) y dos líneas de `modelo-ueno-resultados-v2/v3.md` cuyo sentido debe decidir el autor. |

### Muro de 5 Eventos (A, con su medición)

| Término | Definición | Medido | Fuente |
|---|---|---|---|
| **Muro de 5 Eventos** | Afirmación del repo: usuarios con < 5 tipos de evento distintos tienen > 90 % de probabilidad de churn; en TCGA, 2–5 % de los pacientes presentan ≥ 5 eventos hub simultáneos. Equivalente de diversidad funcional mínima para escapar de la satelización. | **parcial.** En la medición con población honesta (HackerEarth, corte 2025-11-08, n = 2,058): < 5 tipos → 97.4 % churn, ≥ 5 → 86.2 %, **sin acantilado en 5** (gradiente suave), con tasa base de 92.7 %, lo que vuelve casi vacío el «> 90 %». La curva del reporte original era circular. El 2–5 % de TCGA no se verificó. | `README.md` (sección «Muro de los 5 eventos»); medición: `muro-5-eventos.md` **(Drive)** |

---

## 5. C — Analogía o divulgación

| Término | Definición | Nota |
|---|---|---|
| **Switchover** | Analogía Oracle Data Guard (standby ↔ primary): el nodo chico supera al grande; cambio de fase. | 0 ocurrencias en el repo; sin definición formal; se traslapa con disonancia (mismo cruce, valencia opuesta). Pedagogía, no término teórico. |
| **Semáforo** | Fractura entre verde y amarillo; puente = amarillo; ruptura = rojo; switchover = cambio de fase. | Sin umbrales numéricos: color sin criterio. Solo en divulgación. |
| **Tela simática / cimática** | Representación cimática de patrones de resonancia entre dominios, por correlaciones de forma y tono (la tela como placa de Chladni). | Analogía de forma. **Retirada de la lista de capas del README el 2026-12-09** por decisión del autor. La clasificación por forma no supera la base mayoritaria (LOO dominio 50.7 % < 60.5 %) y el tono es el dominio por construcción (README, Módulo 2). No hay mecanismo vibratorio medido: la «cimática del colapso» del Axioma 12 está acotada por su cláusula anti-metáfora (`papers/marco_axiomas_conceptuales.md`). Scripts, datos y auditorías se conservan. |

---

## 6. Colisiones de nombre (filtro 3)

| Palabra | Sentidos que conviven |
|---|---|
| **ruptura** | (1) ruptura-muro = breach; (2) Ruptura Cinética (v30:833); (3) Ruptura asintótica = leapfrog (v30 §2.4); (4) «ruptura = rojo» del semáforo |
| **φ** | (1) campo de fricción postulado; (2) secuencia de captura de Ueno; (3) H-φ, la razón áurea como atractor (**refutada**, `archive/snt_phi_hypothesis_v28.md`) |
| **luz** | (1) metáfora de proyección en v34 (`papers/marco_teorico.md:165`: «no es mover la luz, es enfocar la misma sombra»); (2) costo de estar en regla (docs de dominio); (3) energía cinética creada por ASI (autor) |
| **decaimiento** | Ver §2 (tres sentidos) |
| **sombra** | (1) extracción por el hub (v2); (2) proyección Π_θ(𝒞) (v34); (3) entidad/contrato/norma/ausencia de protocolo (Ueno). La fórmula «mueve el mismo flujo sin pagar la luz» está **retirada** (TEORIA §(c)3 **(Drive)**) |
| **F** | caos interno tanh(std/mean/2) en ASI; fricción que gobierna b y Δ en ACO-A |
| **puente** | conexión efímera entre pares (autor); fideicomiso interno del hub (Ueno); corresponsalía/offshore/remesas (finanzas-mundo) |
| **hub** | extractor (manuscritos, README); distribuidor activo (autor, 9 nov) |

---

## 7. Lo que NO entra

| Término | Razón |
|---|---|
| «El colapso es lo contrario del leapfrog» | Ningún documento lo dice. El opuesto del salto como salida es decaer; en el signo de b es la satelización. El colapso es la bifurcación. |
| «Disonancia cognitiva» | 0 ocurrencias en repo, manuscritos y docs. No es término documentado. |
| «Fase de retroceso» | 0 hits. Los docs dicen «decaimiento» y «fractura». |
| «5 modos de decaimiento» | No existe; la taxonomía es «5 modos de colapso» (ACO-A). |
| D-01 / D-02 (MSPBS, ANDE) | Propuestas derivadas del 12 nov, sin verificar. |
| H-φ (razón áurea como atractor) | **Refutada** (0/4 cripto, 0/6 biológico; corpus real n = 188, p = 0.642). La señal biológica era pseudorreplicación (234 países, la misma pandemia). |
| «Red micelial», «Disonancia topológica» | Del marco del Fungiverso, no de SNT. Mecanismos distintos; mezclarlos contamina ambos. |
| «UNO» | Sin definición confirmada. |

---

## 8. Preguntas abiertas para el autor

1. **ASI:** ¿el umbral es > 1 (soberanía) o 0.167 (recalibrado)? Los docs usan ambos.
2. **Querétaro:** v2.0 lo etiqueta leapfrog y un CSV posterior «convergencia gradual». Si el leapfrog exige salto directo, ¿qué fue?
3. **Disonancia vs switchover:** ¿qué decide que el cruce «nodo supera al hub» sea disonancia (decaimiento/fractura) o salto (leapfrog)? ¿Con qué observable?
4. **Breach:** ¿se cuenta en 4 + leapfrog o en 5?
5. **Tipo de evento en finanzas:** ¿bancos, instrumentos o contrapartes?
6. **Luz:** ¿queda como nota o se retira? ¿«costo de visibilidad» como nombre?
7. **«Retroceso» = «decaimiento»:** ¿se registra como sinónimo o es otra cosa?
8. **Hub distribuidor:** ¿qué métrica lo prueba en cada dominio?
9. **Lectura bipolar del muro:** ¿entra al marco o queda como propuesta para Ueno?
10. **D-01 (Salud):** ¿hub y sombra de Salud? Elán no los definió; sin ellos no hay análisis pesado posible.
11. **D-02 (Energía):** ¿flujo, hub, sombra y puente de Energía? Elán no los definió; solo la luz está definida.
12. **«5 modos de decaimiento»:** nombre del autor, 2026-11-10 (advertencia en `taxonomia-llenada.md` §0); la taxonomía oficial del repo es «modos de colapso» (ACO-A). ¿Cuál nombre queda?

---

## 9. Pendientes de este glosario

- Fuentes marcadas **(Drive)**: registradas con tamaño en `docs/FUENTES_DRIVE_SHA256.md`; los SHA-256 pendientes se calculan con `reconstruction_real/code/sha256_fuentes_drive.py` sobre las copias originales.
- Hecho el 2026-12-04: renombre de «luz de costo» en `finanzas-mundo-snt.md` y retiro de la fórmula de sombra en ese documento y en el esqueleto; nota para los guiones. El 2026-12-05 se retiró «luz» de `modelo-ueno-resultados-v2/v3.md` por decisión del autor.
- Verificar contra los manuscritos originales las fases de ASI y el ROC-AUC 0.715.
- El guion de video (`docs/ueno-2026-11-07/video-largo-ueno/guion-video-largo.txt`) y el podcast repiten la fórmula retirada. El audio y el video ya se produjeron; ver `docs/ueno-2026-11-07/NOTA_GUION_FORMULA_SOMBRA.md`.
