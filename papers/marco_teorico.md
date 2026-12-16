# Marco conceptual — v34
## Marco cosmológico, geofísico y evolutivo. Doce axiomas más la capa de proyección

> **Fecha de integración:** 2026-09-14
> **Sesión:** Fractal Core Research — Tlaxcala, México
> **Alcance:** este documento es el marco teórico, no el marco *de* la Shadow Node Theory. SNT es uno de sus anclajes empíricos — el que da cifras a los Axiomas 4, 5 y 10 (desde la Enmienda 2026-12-09: cifras descriptivas en 4 y 5, y un caso en 10) — y es parte del marco, no al revés. Los Axiomas 1, 2, 3, 6, 7, 8, 9 y 11 viven fuera del alcance de SNT y ahí seguirían aunque SNT no existiera.
> **Origen:** v33 íntegra + capa de proyección (Axiomas 0.1 y 0.2) + fricción como campo sobre el volumen + cimática del colapso como extensión del Axioma 12.
> **Linaje:** v33 = `archive/marco_teorico_v33.md` (activa hasta esta fecha; archivada al integrar v34). v34 = este archivo (`papers/marco_teorico.md`).
> **Numeraciones independientes:** marco teórico **v34**; release de Shadow Node Theory (software, datos y corpus de 721 casos) **2.9.0**. No hay correspondencia entre ambas y ninguna se deriva de la otra. Una versión del marco puede avanzar sin que avance el corpus, y al revés. *(Corrección 2026-12-14: esta línea decía «corpus Shadow Node Theory v2.5.2», el número vigente al integrar la v34 el 2026-09-14; no se actualizó en los releases 2.6.0 a 2.7.5.1. El cruce de la v34 contra SNT v2.5.2 queda registrado en `CHANGELOG_marco.md`.)*
> **Tipo de cambio:** aditivo. El Axioma 0 no se toca. Ninguna cifra, dominio ni etiqueta de la v33 cambia de valor. *(Al integrar v34. Ver la Enmienda 2026-12-09, que reclasifica los Axiomas 4, 5 y 10 y mueve los conceptuales al Anexo conceptual.)*

---

## Núcleo de esta versión

La versión 34 hace lo que el cierre de la v33 dejó escrito como siguiente horizonte: traducir los axiomas a variables, ejes y dinámicas dentro de un espacio tridimensional. Ese espacio recibe nombre y estatus propios — el **cubo de incertidumbre** (Axioma 0.1) — y con él aparece la capa que faltaba entre el cubo y lo que efectivamente se mide: la **sombra** o proyección (Axioma 0.2).

La segunda aportación es de vocabulario, y corrige una ambigüedad que la v33 ya arrastraba. En la v33 la palabra *tela* nombra dos cosas: la tela de incertidumbre del Axioma 0 (el lienzo, el fondo que no se apaga) y "la tela ya tejida" que SNT describe (nodos, hubs, fricción, colapso). La v34 reserva **tela** exclusivamente para el Axioma 0 y bautiza lo observable como **sombra** en uso descriptivo y **proyección** (`Π_θ`) en contexto matemático. Ninguna línea del Axioma 0 se reescribe: se agrega por debajo y al lado, como se agregó el propio Axioma 0 en la v33.

La tercera es la fricción. La v33 ya la tiene anclada en los Axiomas 4 y 5 con las cifras del corpus. La v34 le da lugar geométrico: el Principio de Mínima Fricción de ACO-A §5 es flujo gradiente sobre un paisaje de estabilidad, así que la fricción entra como **campo escalar sobre el volumen**, no como eje ni como parámetro por caso. El cubo deja de ser espacio de estados neutro y pasa a ser paisaje.

Cambios respecto a v33, todos por agregación:
- Nuevos Axiomas 0.1 (cubo de incertidumbre, ESTRUCTURAL) y 0.2 (sombra/proyección, OBSERVABLE).
- Fricción como campo `φ` sobre el volumen, con nota de lo que falta para medirla.
- El Axioma 12 gana la **cimática del colapso** como extensión: de la placa que produce forma a las morfologías recurrentes del colapso.
- Dos etiquetas de estatus nuevas (ESTRUCTURAL, OBSERVABLE) y una fuera del cuerpo (ESPECULATIVO).
- La regla metodológica gana tres cláusulas: marco de medición obligatorio, protocolo ciego con pre-registro, y no imputación de descriptores.
- La cadena operativa gana una capa transversal de proyección.
- Apéndice nuevo, etiquetado especulativo: el cubo ontológico.

---

## Contenido íntegro de la v33

*Lo que sigue es la v33 completa, sin reescritura. Las secciones nuevas de la v34 se insertan marcadas como tales.*

## Núcleo de esta versión
La versión 33 no reescribe la 32: le pone base. Conserva íntegros los doce axiomas, la regla metodológica y la cadena operativa de v32, y agrega un solo cimiento nuevo, el Axioma 0, la tela de incertidumbre como lienzo sobre el que se teje todo lo demás. Todo lo que ya estaba propuesto se apoya ahora sobre ese fondo.

La segunda novedad es de honestidad estructural, no de contenido: cada axioma lleva una etiqueta de estatus que dice qué lo sostiene hoy. La v32 dejaba implícito que todos los axiomas tenían el mismo peso; la v33 lo hace explícito porque no lo tienen. Esta etiqueta es el resultado de cruzar los axiomas contra el aparato empírico real de Shadow Node Theory (ACO-A, 11 dominios, 721 + 18 casos) y contra el Dominio G construido para este marco.

Cambios respecto a v32, todos por agregación:
- Nuevo Axioma 0 (tela de incertidumbre).
- Axioma 2 incorpora el vocabulario de cavidad y modos propios, con Schumann como caso medido.
- Axioma 12 incorpora la cimática como evidencia visual y queda enlazado al Axioma 0.
- Axiomas 4, 5 y 10 reciben su anclaje numérico en SNT.
- Axiomas 1 y 8 reciben el Dominio G como infraestructura, sin números todavía.
- La regla metodológica gana tres cláusulas: metáfora frente a validación, etiquetas visibles, y separación entre este documento y el paper empírico.
- La cadena operativa se renumera de 0 a 8.

## Convención de estatus por axioma
Cada axioma se marca con una de tres etiquetas. La etiqueta describe qué lo sostiene en esta versión, no cuánto vale conceptualmente.

- **FUNDAMENTAL.** Capa de base. No es medible por el aparato de SNT ni pretende serlo: el sistema descansa sobre ella, no la prueba. Solo el Axioma 0.
- **ANCLADO.** Tiene correspondencia formal directa con una ley o caso verificado del corpus real de SNT, con cifras publicadas en el repo. Desde la Enmienda 2026-12-09 ningún axioma la porta (la tuvieron 4, 5 y 10). **CASO** (agregada en esa Enmienda): un solo caso verificado del corpus (n = 1) con cifras publicadas, sin generalizar. Axioma 10.
- **INFRAESTRUCTURA.** Tiene un dominio construido en el repo con casos reales y citas primarias, pero sin series temporales ajustables aún: cero valores de b, Δ, R² o p. Se declara como puente construido, no como evidencia. Axiomas 1 y 8.
- **CONCEPTUAL.** Propuesta sin dominio empírico propio en SNT. Axiomas 2, 3, 4, 5, 6, 7, 9, 11 y 12 (texto en el Anexo conceptual desde la Enmienda 2026-12-09). El Axioma 2 tiene además un anclaje anecdótico (Dominio F, n = 1–2) que no alcanza para estadística.

**Agregado v34 — tres etiquetas nuevas.**

- **ESTRUCTURAL.** Es modelo, no herramienta ni tesis. Obliga a definición operativa de sus ejes por dominio y esa obligación se paga o se declara impaga. Solo el Axioma 0.1.
- **OBSERVABLE.** Es la capa que efectivamente se mide. Todo lo que entra por aquí viene con su marco de medición declarado. Solo el Axioma 0.2.
- **ESPECULATIVO.** Fuera del cuerpo axiomático, en apéndice, no citable como premisa de ningún resultado. Hoy solo el cubo ontológico.

| Axioma | Estatus | Qué lo sostiene hoy |
|---|---|---|
| 0 | FUNDAMENTAL | Vacío cuántico, fondo estocástico de ondas gravitacionales. Lectura de compatibilidad con h(τ) > 0. |
| 0.1 | ESTRUCTURAL | Espacio de estados con magnitud y fase; horizonte declarado en el cierre de v33. Eje `u` sin definición operativa. |
| 0.2 | OBSERVABLE | Proyección `Π_θ` con marco de medición declarado; única capa medible de este bloque. |
| 1 | INFRAESTRUCTURA | Dominio G, 5 casos, 4 citas verificadas, t/R vacíos. |
| 2 | CONCEPTUAL (Anexo conceptual) | Cavidad y modos propios; Schumann 7.8 Hz; Dominio F n = 1–2; relación GX01 registrada sin ajustar. |
| 3 | CONCEPTUAL (Anexo conceptual) | Environmental filtering, niche construction. |
| 4 | CONCEPTUAL (Anexo conceptual; antes ANCLADO) | Identificación por nombre con el Principio de Mínima Fricción de ACO-A, que se formula sobre `φ` (postulado, no medido). |
| 5 | CONCEPTUAL (Anexo conceptual; antes ANCLADO PARCIAL) | Fricción → b: NO MEDIDA — el ρ caso-nivel (−0.68) es descriptivo del agrupamiento de dominios (nulo por dominios p = 0.053; MixedLM p = 0.57; por caso en npm ρ = +0.09, dirección contraria; ver la nota de auditoría del Axioma 5). Fricción → Δ: ρ = −1.000, n = 6 (cohorte 2008) + tiempo de absorción ρ = −0.829 (p = 0.042). Fricción física literal en astro (Chandrasekhar, viscosidad de disco, modo «regulado» medido). |
| 6 | CONCEPTUAL (Anexo conceptual) | Morphodynamics, single-cell trajectories. |
| 7 | CONCEPTUAL (Anexo conceptual) | Desempaquetado gradual. |
| 8 | INFRAESTRUCTURA | Dominio G; Ryugu A0106 vs C0107 como señal de exposición medida (n = 2). |
| 9 | CONCEPTUAL (Anexo conceptual) | Óptimos locales; tardígrado. |
| 10 | CASO (n = 1; antes ANCLADO) | Colapso orbital con captura de nicho; Delta→Ómicron k = 0.218/día, R² = 0.79. |
| 11 | CONCEPTUAL (Anexo conceptual) | Feedbacks planetarios; gancho en la hoja de ruta de ACO-A (campo de fricción que se erosiona). |
| 12 | CONCEPTUAL (Anexo conceptual) | Cimática como evidencia visual; enlazado al Axioma 0. |

## Axioma 0: La tela de incertidumbre es el lienzo
**Estatus: FUNDAMENTAL.**

Antes de cualquier paquete, cavidad, filtro o forma hay un fondo que nunca está completamente en reposo. La tela de incertidumbre es el nombre conceptual de ese fondo: el vacío cuántico y sus fluctuaciones, un campo de base que llena el espacio y que no puede quedar inmóvil por el principio de incertidumbre. Lo fundamental no son objetos sólidos aislados, sino configuraciones locales de un fondo vibrante que nunca se apaga del todo.

Esa intuición tiene un segundo apoyo físico independiente del cuántico: el fondo estocástico de ondas gravitacionales, entendido como un murmullo compuesto por muchas fuentes y no como una señal aislada. Refuerza la misma idea desde otra escala: hay procesos de fondo que continúan aunque solo lleguen a detectarse en ciertas ventanas instrumentales o en ciertos momentos.

El Axioma 0 no se mide con el aparato de SNT y no pretende medirse. ACO-A opera sobre razones de masa o magnitud a escala macroscópica; el vacío cuántico no tiene variable en ese formalismo, y agregar casos al corpus no cambia eso. Esto no es una debilidad del axioma sino su lugar correcto: en un sistema formal los axiomas no los prueba el sistema, el sistema descansa sobre ellos, igual que las leyes macroscópicas no testean el vacío, lo presuponen.

**Lectura de compatibilidad con SNT (no derivación).** La ley más general del corpus real es que la función de hazard h(τ) es mayor que cero para todo sistema: ningún sistema es eterno, y la ley es falsable si aparece uno con hazard cero. Eso es exactamente lo que se esperaría si el fondo nunca se apaga: un sustrato que no puede quedarse quieto no admite configuraciones permanentes encima, y todo nodo, hub u órbita es un recorte temporal de algo que sigue vibrando. Se escribe como lectura y no como derivación porque no hay cadena matemática entre el vacío cuántico y h(τ); hay compatibilidad estructural. Convertir esa compatibilidad en afirmación fuerte sería el mismo error que ya se cometió y corrigió con φ.

**Relación con el resto del marco.** El Axioma 0 es el lienzo; el Axioma 2 (Anexo conceptual) es el telar (la cavidad que recorta el lienzo en un sistema concreto); el Axioma 12 (Anexo conceptual) es el proceso por el que el lienzo produce forma; y SNT describe la tela ya tejida (nodos, hubs, fricción, colapso). Cada capa tiene su estatus y ninguna le pide a la siguiente que la sostenga.


## Axioma 0.1: El cubo de incertidumbre — corolario estructural del Axioma 0
**Estatus: ESTRUCTURAL.** *(agregado v34)*

El Axioma 0 afirma un fondo que no se apaga. El 0.1 le da extensión: al incorporar magnitud y fase temporal, ese fondo deja de ser un plano de referencia y se vuelve un volumen de estados `𝒞` por el que un sistema transita antes, durante y después del colapso. El colapso no es desaparición dentro de ese volumen: es reducción, bifurcación o pérdida de accesibilidad a regiones de `𝒞`, lo cual coincide con lo que ACO-A ya afirma en su §3 — colapso no es muerte, es bifurcación entre decaer y brincar.

Instanciación de trabajo:

```
𝒞(u, m, τ)     u = apertura de posibilidades / incertidumbre
               m = magnitud, coherencia o capacidad de sostén
               τ = fase temporal normalizada del proceso
```

**Lectura vinculante: cubo de estados.** `𝒞` se declara como espacio matemático, no como herramienta de dibujo ni como estructura universal. Esa lectura tiene un precio explícito: obliga a que cada eje tenga definición operativa por dominio. Un eje sin definición operativa en un dominio no se grafica, no se interpreta y no entra en ningún ajuste para ese dominio.

**Estado real de los tres ejes, sin maquillaje.** `m` está definido: es `R` con el proxy declarado de cada dominio. `τ` está definido: es la fase sobre la que ya opera `h(τ)`. `u` **no está definido en ningún dominio**. Es el eje que hace del cubo un cubo y hoy está vacío. Mientras siga así, el volumen opera en `(m, τ)` y `u` se marca como eje pendiente de definición operativa, con la misma regla que rige al Dominio G: lo que falta se queda faltando y no se rellena con un proxy inventado para completar la figura.

**Nota de dimensionalidad.** "Cubo" nombra el caso visualizable de tres ejes. El objeto formal es `𝒞 ⊂ ℝⁿ × T`. Fijar `n = 3` por el nombre sería meter la metáfora dentro del formalismo; si un cuarto eje se incorporara, el objeto sigue siendo `𝒞` y el nombre queda como apodo del caso graficable. Regla de admisión de ejes: un eje entra a `𝒞` cuando tiene definición operativa en dos dominios o más. Con uno solo es etiqueta, no coordenada.

**La fricción entra aquí, y como campo.** El Principio de Mínima Fricción de ACO-A §5 dice que todo colapso sigue la trayectoria que minimiza la fricción integrada, y que el principio **es** flujo gradiente sobre un paisaje de estabilidad. En el vocabulario de este axioma eso significa que la fricción no es un eje de `𝒞` ni un número por caso: es un **campo escalar `φ` sobre el volumen**, y la trayectoria del sistema es el flujo gradiente sobre ese campo. El cubo deja de ser espacio de estados neutro y pasa a ser paisaje. Los seis paneles de `figures/fig_paisajes_colapso` son ese paisaje dibujado; los modos de colapso son sus geometrías.

Dos precisiones que viajan con esto. Primera: `φ` está **postulado, no medido**. Lo que existe hoy es fricción por dominio (categórica, los once dominios del README) y fricción por caso (ordinal 1–6, cohorte financiera 2008, n = 6). El propio ACO-A lo declara como pendiente prioritario: operacionalizar la fricción a lo largo de un camino. Segunda: la fricción es insumo definicional del modo de colapso (fricción × trigger × piso/techo), así que no puede formar parte del espacio donde se busque estructura de forma sin producir circularidad — ver cláusula 7.

### Definición formal del campo de fricción φ (v2.7.5)

El campo `φ: 𝒞 × T → ℝ⁺` asigna a cada estado `(u, m, τ)` del cubo y a cada instante `t` un valor de fricción instantánea.

- **Interpretación física**: `φ(u, m, τ, t)` = resistencia local al cambio de estado; integra costos transaccionales, disipación, retardo de información, rigidez estructural.
- **Principio de Mínima Fricción (ACO-A §5)**: La trayectoria del sistema `γ(t) = (u(t), m(t), τ(t))` sigue el flujo gradiente descendente de `φ`:
  ```
  dγ/dt = -∇_γ φ(γ(t), t)   +   ruido
  ```
  donde el ruido captura fluctuaciones del Axioma 0.
- **Condiciones de borde**:
  - `φ → ∞` en regiones inaccesibles (piso/techo del ACO-A).
  - `φ → 0` en regiones de flujo libre (p.ej., epidemia sin contención).
- **Medición candidata** (declarativa, no operativa aún):
  1. **Hazard rate** `h(τ)` → `φ ∝ h(τ)` en dominios con absorción.
  2. **Tiempo a absorción 90%** → `φ ∝ 1 / T_abs`.
  3. **Fricción física** (Chandrasekhar, viscosidad de disco) en dominio astronómico.
  4. **Gradiente de potencial** `∇V` donde `V` = energía libre / costo de transición (dominios socioeconómicos).

**Regla de admisión (v2.7.5)**: Un proxy de `φ` entra al corpus cuando:
  - Tiene definición operativa **continua en el tiempo** (no constante por dominio/caso).
  - Se mide **antes** del colapso (no post-hoc).
  - Pasa test de invarianza de proyección (Axioma 0.2) en ≥2 dominios.

## Axioma 0.2: La sombra — corolario observable del Axioma 0
**Estatus: OBSERVABLE.** *(agregado v34)*

Una **sombra** es la imagen de `𝒞` bajo un operador de **proyección** `Π_θ` con marco de medición `θ` declarado. Una sombra es válida y parcial a la vez: no es una versión degradada del sistema, es una sección legítima de él. El error no está en proyectar — no hay otra forma de observar — sino en confundir la forma proyectada con el objeto que la produjo.

```
𝒮ᶿ(p,q) = Π_θ( 𝒞(x₁,…,xₙ, t₀) )        θ = (B, V, ρ, W, λ)
```

| Símbolo | Nombre | En la práctica |
|---|---|---|
| `B` | Base de observación | Par de ejes sobre los que se proyecta |
| `V` | Selección de variables | Qué se midió, qué se dejó fuera, qué proxy se declaró |
| `ρ` | Resolución | Paso de muestreo, binning, granularidad |
| `W` | Ventana temporal | `[t₀−Δt, t₀]` o instante puntual |
| `λ` | Umbral de corte | Magnitud o conectividad mínima representada |

Clases de corte admitidas, cada una un `Π` distinto y no un estilo de dibujo: corte temporal, ventana integrada, proyección de intensidad acumulada, corte de magnitud sobre `λ`, corte topológico.

**No identificabilidad.** `Π_θ` no es inyectiva: existen `𝒞₁ ≠ 𝒞₂` con la misma sombra. De ahí tres consecuencias que valen como regla y no como advertencia. Una sombra única no clasifica: genera candidatos, nunca asignación. Una misma grieta en dos dimensiones es compatible con al menos tres historias distintas — fractura que el sistema repara, fractura que sigue propagándose, o borde de una reorganización lateral sin pérdida sistémica. Y la asignación de modo exige secuencia `{𝒮_t}` o volumen reconstruido, no una imagen.

**Invarianza de proyección.** Una forma cuenta como rasgo del sistema solo si persiste bajo dos marcos `θ` independientes. Si desaparece al cambiar `B`, `V`, `ρ` o `W`, es artefacto de proyección y se descarta. Independencia mínima: `θ₁` y `θ₂` difieren en al menos dos de los cinco componentes y uno debe ser `B` o `V`; cambiar solo resolución y umbral no es mover la luz, es enfocar la misma sombra.

Este criterio no es nuevo en el repo, es la generalización de un control que ya hizo falta: la auditoría del Dominio B halló autocorrelación severa en 99.8 % de 446 casos, con `n` efectivo mediano 2.2 frente a `n` nominal. En este vocabulario, variar `W` cambia el `n` efectivo — cambia la sombra sin mover el objeto. La salvedad que ya viaja con ρ = −0.68 es un caso de invarianza de proyección fallida.

**Reconstrucción bajo incertidumbre.** La salida de reconstruir el volumen desde sombras no es una reconstrucción: es el conjunto `ℛ` de las compatibles con lo observado dentro de una tolerancia. Se reporta su cardinalidad y su grado de ambigüedad. Colapsar `ℛ` a un solo elemento sin justificarlo es el error específico que esta capa existe para impedir; cuando los datos no distinguen dos reconstrucciones, se publican las dos.

## Axioma 1: El universo envía paquetes
**Estatus: INFRAESTRUCTURA (Dominio G).**

Los asteroides, meteoritos y otros cuerpos menores pueden entenderse como portadores de paquetes químicos. Las evidencias actuales muestran que meteoritos carbonáceos y muestras reales de asteroides contienen aminoácidos y las nucleobases canónicas del ADN y ARN, lo cual indica que parte del alfabeto químico de la vida circula en el cosmos antes de quedar integrado en sistemas biológicos planetarios.[cite:345][cite:347][cite:350]

Esta versión adopta la formulación de que esos paquetes no traen necesariamente vida ya organizada, pero sí componentes, potenciales y precondiciones químicas para que ciertos sistemas comiencen procesos de autoorganización. El paquete puede traer el alfabeto, pero no el texto ya ensamblado.[cite:345][cite:354]

**Agregado v33.** El Dominio G del repo de SNT (`reconstruction_real/code/build_dominio_G.py`) es la infraestructura empírica de este axioma: cinco casos reales, Murchison 1969, Ryugu/Hayabusa2 2020, Bennu/OSIRIS-REx 2023, Orgueil 1864 y Tagish Lake 2000, con metadatos, cifras publicadas y citas primarias (cuatro verificadas; Tagish Lake pendiente de verificación). Las series temporales t/R están vacías en los cinco porque ningún caso publicado ofrece hoy tres o más puntos de señal orgánica contra tiempo de exposición para un mismo cuerpo. El dominio existe; sus números no. La ruta realista hacia n ≥ 3 está en Bennu por piedra (121.6 g, heterogeneidad ya reportada) o en alícuotas adicionales de Ryugu.

## Axiomas CONCEPTUALES (2, 3, 4, 5, 6, 7, 9, 11 y 12) — en el Anexo conceptual

**Movidos el 2026-12-09 a [`marco_axiomas_conceptuales.md`](marco_axiomas_conceptuales.md), con su texto íntegro (ver la Enmienda 2026-12-09, más abajo). Siguen siendo axiomas de este marco: solo cambió dónde viven.**

| Axioma | Enunciado | Estatus |
|---|---|---|
| 2 | Todo paquete se despliega según la resonancia del sistema receptor | CONCEPTUAL (anclaje anecdótico, Dominio F n = 1–2) |
| 3 | El ambiente no es fondo, es filtro constitutivo | CONCEPTUAL |
| 4 | La realidad realizada es la realidad soportable | CONCEPTUAL (antes ANCLADO) |
| 5 | La fricción protege tanto como limita | CONCEPTUAL (antes ANCLADO PARCIAL) |
| 6 | La célula es el primer mapa operativo | CONCEPTUAL |
| 7 | El desempaquetado de vida es gradual | CONCEPTUAL |
| 9 | Existen picos locales, no un pico evolutivo universal | CONCEPTUAL |
| 11 | El planeta ajusta sus filtros | CONCEPTUAL |
| 12 | La tela de incertidumbre precede a la forma (con la extensión «cimática del colapso») | CONCEPTUAL (enlazado al Axioma 0) |

Los Axiomas 8 y 10 siguen a continuación, en su lugar.

## Axioma 8: La historia de exposición importa
**Estatus: INFRAESTRUCTURA (Dominio G).**

Se incorpora explícitamente la diferencia entre simulantes y muestras reales. Un simulante reproduce parcialmente composición y textura, pero no la trayectoria real de exposición del material en el espacio, incluyendo radiación, impactos, polvo, temperaturas y tiempos.[cite:336][cite:339][cite:340]

Esta distinción es clave porque el marco ya no trabaja solo con estados finales, sino con trayectorias. Un material no vale únicamente por lo que contiene, sino por el camino que lo llevó hasta ahí. Por eso la historia de exposición se vuelve una variable estructural del modelo.[cite:340][cite:343]

**Agregado v33.** El puente empírico más limpio para este axioma ya está publicado, aunque todavía no ajustable. En las muestras de Ryugu, la diferencia de concentración de uracilo entre A0106 (superficie, primer touchdown) y C0107 (material subsuperficial, cerca del cráter artificial) se atribuye tentativamente a distinto grado de alteración por partículas energéticas, UV y rayos cósmicos, con contaminación terrestre descartada por diseño de la misión. Es historia de exposición medida. Son dos puntos: n = 2 < 3, no ajustable. El Dominio G registra este caso y define, para cada uno de sus cinco casos, el campo exacto que habría que extraer de la literatura para poblar t/R sin inventar.

**Actualización 2026-09-10 (SNT v2.5.2).** G03 (Bennu) alcanzó n = 3 con una serie real del mismo cuerpo y mismo protocolo: tres piedras de distinta litología (angular, hummocky, mottled), t = ΣC1-alquilnaftalenos/fenantreno como proxy de alteración acuosa, R = fracción de α-aminoácidos proteicos detectados (Mojarro et al. 2025, PNAS, Table 2). Ajuste: b = -1.371, R² = 0.931, p = 0.123. El signo coincide con la lectura de los autores y con el modo "regulado" de ACO-A. Con n mínimo, un grado de libertad, R como conteo y una medición por piedra, la regla metodológica 3 se cumple en su umbral literal, no en su espíritu: la etiqueta de este axioma se mantiene en INFRAESTRUCTURA hasta decisión explícita del autor.

## Axioma 10: Cuando una rama cae, el hueco puede persistir
**Estatus: CASO (n = 1).** *(Enmienda 2026-12-09, decisión del autor; antes: ANCLADO.)*

La desaparición de una especie, civilización o forma de organización no implica que desaparezca la posición funcional que ocupaba. La ecología y la evolución muestran que extinciones y vacíos pueden ser seguidos por recolonización de nichos y por convergencias funcionales de otros linajes.[cite:363][cite:364]

Esta versión adopta que ciertas posiciones del morphospace permanecen como huecos potenciales, aun cuando la rama concreta que las ocupaba desaparezca. Si el sistema sigue recibiendo paquetes y mantiene bandas de habitabilidad, otras trayectorias pueden moverse hacia esos valles o picos funcionales.[cite:345][cite:353][cite:374]

**Anclaje v33.** ACO-A ya formula este axioma con sus propias palabras: una sucesión de variantes es colapso orbital con captura de nicho, y ese enunciado alimenta directamente al SNT Genomic Topologic Analyzer. El barrido Delta→Ómicron es el Axioma 10 en acción: el hub (Delta) colapsa, el nicho (huésped susceptible) no desaparece, y Ómicron lo ocupa con dinámica logística, k = 0.218 por día, R² = 0.79, modo "barrido logístico" de la taxonomía. Es el anclaje más literal de los doce.

**Enmienda 2026-12-09.** El Axioma 10 pasa de ANCLADO a CASO: la correspondencia entre su enunciado y el de ACO-A es literal, pero lo medido es un solo barrido (Delta→Ómicron, k = 0.218 por día, R² = 0.79), es decir n = 1. «Es el anclaje más literal de los doce» se conserva como estaba en la v33 y se lee como descripción de esa correspondencia, no como anclaje estadístico. El estatus sigue el criterio del glosario para «caso»: medido en un solo caso, sin generalizar.

## Enmienda 2026-12-09 — reclasificación de los Axiomas 4, 5 y 10 y separación de los axiomas conceptuales

**Decisión del autor.** Tipo de cambio: reclasificación y reubicación. No se borra ni se reescribe ningún axioma (cláusula 9): cambian tres etiquetas y el lugar donde viven nueve axiomas. La versión del marco no sube (precedente: la decisión del 2026-10-26 sobre el Axioma 5); si el autor la quiere numerar v35, este texto sirve tal cual.

1. **Axioma 4:** ANCLADO → CONCEPTUAL. El anclaje identifica la «banda soportable» con el Principio de Mínima Fricción de ACO-A por nombre, y ese principio se formula sobre `φ`, postulado y no medido (Axioma 0.1).
2. **Axioma 5:** ANCLADO PARCIAL → CONCEPTUAL, con el anclaje local declarado en su texto: fricción → Δ con n = 6 en un dominio, y fricción física astronómica (física conocida). Fricción → b sigue NO MEDIDA.
3. **Axioma 10:** ANCLADO → CASO (n = 1): un solo barrido, Delta→Ómicron.
4. **Etiqueta nueva CASO:** un solo caso verificado del corpus (n = 1), con cifras publicadas; no generaliza y no se cita como evidencia estadística. Es el «caso» del glosario (`docs/GLOSARIO_SNT.md`, §1). La etiqueta ANCLADO queda definida y hoy sin ningún axioma.
5. **Separación:** los axiomas CONCEPTUALES (2, 3, 4, 5, 6, 7, 9, 11 y 12) y la extensión «cimática del colapso» del Axioma 12 pasan, con su texto íntegro, a [`marco_axiomas_conceptuales.md`](marco_axiomas_conceptuales.md) (el Anexo conceptual). En este documento quedan el Axioma 0 y sus corolarios 0.1 y 0.2, los Axiomas 1 y 8 (INFRAESTRUCTURA) y el 10 (CASO). El Anexo conceptual es parte del marco, no un documento distinto en el sentido de la cláusula 4, que separa el marco del paper empírico de SNT.
6. **Lectura de los cierres.** Las líneas de encabezado («Tipo de cambio: aditivo»), los «Cierre de versión» de la v33 y la v34 y el párrafo «En términos de SNT» de la estructura operativa describen el estado al integrar cada versión. El estado vigente de las etiquetas es el de la tabla de estatus y el de esta Enmienda.
7. **Cláusula 1.** Donde dice que la correspondencia con SNT «solo aplica hoy a los Axiomas 4, 5 y 10», hoy aplica solo al Axioma 10, como caso.

## Nota de integración 2026-12-14 — dominios nuevos y postura de evidencia (release 2.8.0)

**Tipo de cambio: aditivo.** Ningún axioma cambia de texto ni de etiqueta; la versión del marco sigue siendo v34. Esta nota registra qué aporta al marco la evidencia que entra en el release 2.8.0. Las cifras empíricas viven en el repositorio de SNT y se verifican contra sus CSV con `reconstruction_real/claims.yaml`; aquí solo se citan.

**1. Fricción → b (Axioma 5, en el Anexo conceptual).** La postura vigente tiene cuatro piezas y se cita completa o no se cita:

| Nivel | Resultado | Lectura |
|---|---|---|
| Por caso (n = 714: los 721 sin D ni F) | ρ = −0.678 | Descriptivo del agrupamiento por dominio; las filas no son observaciones independientes |
| Por caso sin E3 (n = 480) | ρ = −0.116 | La correlación por caso depende casi entera del polo E3 |
| Por dominio (6: A, B, C, E1, E2, E3) | ρ = −0.555, p = 0.252 | No concluyente |
| Nulo preregistrado con dominios nuevos sin COVID (7 dominios) | ρ = −0.131, permutación exacta p = 0.39 | No respaldada |
| Polo sin fricción (E3, series crudas de OWID) | Robusto a la autocorrelación | Se describe; no rescata una ley general fricción → b |

Fuentes: `reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md`, `MODELO_JERARQUICO_B_2026-10-26.md`, `FRICCION_POR_CASO_NPM_2026-10-26.md`. Fricción → b sigue **NO MEDIDA**; `φ` sigue postulado por dominio.

**2. Disparadores abruptos.** La prueba preregistrada con disparadores codificados a ciegas (traslados de capital y Zonas Económicas Especiales de 1980) dio que el retador abrupto gana terreno más rápido que ciudades con la misma razón inicial en 8 de 8 casos (Wilcoxon unilateral p = 0.0039, que es el mínimo alcanzable con n = 8). En el mismo bloque preregistrado (2026-09-27) también se respaldaron la ortogonalidad b ⊥ Δ y el hazard positivo; no se respaldaron el hub variable ni la fricción con dominios nuevos. El resultado de disparadores es estrecho (ciudades ≥ 300 000 habitantes, sesgo de supervivencia de la fuente) y no ancla ningún axioma.

**3. Dominios nuevos.** Estado (Paraguay), Finanzas—BIS, Finanzas-mundo (Banco Mundial), Energía (generación eléctrica por país) y Ueno (un caso) se aplicaron después de cerrar el corpus; Medios y Salud no tienen análisis. **Ninguno ancla un axioma ni cambia una etiqueta:**

- Ninguno tiene resultado confirmatorio a favor. Las dos hipótesis predictivas corridas (el signo de `b` congelado frente a la dirección futura) quedaron por debajo de la línea base: H3-BIS retro, 44.2 % de acierto en 206 contrapartes frente a 66.5 % de la clase mayoritaria y 51.5 % de la persistencia; H3-E (Energía, 2026-12-14) no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6; persistencia 60.9 %). Ambas dan, por la regla, «no concluyente — por debajo de la línea base». Estado H3 (release DNCP 2026 completo), H3-BIS-P (BIS 2026-Q4) y H3-E-P (OWID 2026) siguen pendientes.
- Estado H1/H2 son exploratorias sobre años ya vistos; Finanzas-mundo es descriptivo y todo «visto»; Ueno es n = 1 y su umbral Roche-R es circular. Equivalen, en la convención de este marco, a infraestructura o caso, no a anclaje.
- En los dominios nuevos `R` es casi siempre un **R-análogo** (cuota de una unidad contra el resto del sistema). Ahí `b < 0` aparece por construcción cuando el total se ensancha o pocas unidades crecen; no se lee como «el nodo gana terreno» ni como leapfrog. Cualquier lectura de compatibilidad con los Axiomas 4, 5 o 10 que use esos `b` debe declararlo.
- El preregistro de Energía se selló el 2026-12-14; su panel principal se corrigió por adenda antes de leer valores (el sellado tenía 1 país). Su resultado es un fallo predictivo frente a las líneas base, no un anclaje.

**4. Qué no cambia.** El Axioma 10 sigue como CASO (n = 1); los Axiomas 1 y 8 siguen en INFRAESTRUCTURA; ANCLADO sigue sin axiomas. El siguiente paso concreto sigue siendo poblar, no proponer.

## Nota por agregación 2026-12-14 — conmensurabilidad del polo

**Tipo de cambio: por agregación.** Ningún axioma cambia de texto ni de etiqueta; la versión del marco sigue siendo v34. Esta nota corrige la lectura de la fila «Polo sin fricción» de la nota de integración anterior; esa nota no se reescribe y queda como registro del estado a esa fecha.

La prueba exploratoria de conmensurabilidad ([resultados](../reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)) preguntó si el polo sin fricción de E3/E4 sobrevive con una medición comparable a la de los dominios institucionales. Veredicto de la regla fijada antes de calcular: **mixto**.

- El polo aparece solo al medir casos **acumulados** en la ventana de arranque: E3 +0.820 y después +0.006; E4 +0.292 y después +0.003.
- Medidas con su incidencia en ventanas sobre toda la serie, las epidemias no tienen la firma.
- La firma aparece en cualquier nivel medido en su tramo de crecimiento (B, A2, EFIPEM deflactado).

**Lectura:** el polo es un efecto de medición, no un régimen. Para el Axioma 5 (Anexo conceptual) esto significa que la fricción `φ` queda **sin soporte empírico**: el polo E3 era casi todo su apoyo (sin E3, la correlación por caso cae a ρ = −0.116). `φ` sigue postulado por dominio y fricción → b sigue **NO MEDIDA**; ninguna etiqueta cambia porque `φ` nunca estuvo anclado.

## Regla metodológica
La versión 33 conserva la regla de v32: el marco crece por agregación estructurada y no por sustitución impulsiva. En modelado de sistemas complejos y ecológicos, los marcos útiles suelen fortalecerse integrando nuevas capas causales, no eliminando su arquitectura central cada vez que aparece una nueva observación.[cite:386][cite:387][cite:394]

Por eso, toda nueva intuición deberá evaluarse primero como posible módulo, variable, eje o condición de borde antes de considerarse una razón para cambiar el sistema completo. Esta regla protege la continuidad del modelo y permite aumentar resolución sin perder identidad.[cite:390][cite:394] El Axioma 0 es el ejemplo de la regla aplicada: se agregó por debajo, no se cambió nada por encima.

**Cláusulas agregadas en v33.**

1. *Metáfora frente a validación.* Toda correspondencia entre este marco y SNT se escribe como "lectura de compatibilidad" salvo que exista cadena matemática o caso verificado en el corpus. Lo segundo solo aplica hoy a los Axiomas 4, 5 y 10. *[Enmienda 2026-12-09: hoy solo al Axioma 10, como caso (n = 1).]* La distinción se aprendió con φ y no se vuelve a pagar.
2. *Etiquetas visibles.* El estatus de cada axioma se muestra en el encabezado del axioma, no en un párrafo de salvedades al final. Un lector debe poder ver en un vistazo qué está anclado, qué es infraestructura y qué es conceptual.
3. *Infraestructura no es evidencia.* El Dominio G no se cita como respaldo empírico de ningún axioma hasta que al menos un caso alcance n ≥ 3 puntos reales. Mientras tanto se cita como puente construido.
4. *Documentos separados.* Este marco y el paper empírico de SNT siguen siendo documentos distintos, como recomendó la revisión crítica de mayo de 2026. El marco puede citar al corpus; el paper no carga con el marco.
5. *Capa humana fuera del cuerpo axiomático.* Las aplicaciones a escala individual o relacional, saturación de un lóbulo, órbitas afectivas, no entran como axiomas ni como ejemplos canónicos. Se tratan como casos de aplicación aparte, igual que los dominios de SNT son casos del mismo corpus y no axiomas distintos. El gancho legítimo existe (Axioma 4 atraviesa todas las escalas), pero el registro del documento se mantiene cosmológico, geofísico y evolutivo.

**Cláusulas agregadas en v34.**

6. *Marco de medición obligatorio.* Toda figura, sombra o volumen que aparezca en este marco lleva su `θ` completo `(B, V, ρ, W, λ)` en el pie. Una sombra sin `θ` no es un dato: es una ilustración, y no se cita como evidencia. La regla vale también para las figuras ya existentes en `figures/`.

7. *Protocolo ciego con pre-registro.* Ninguna comparación entre morfología y modos de ACO-A se reporta si las etiquetas de modo estuvieron visibles durante la extracción de descriptores o el agrupamiento. Los descriptores se calculan sobre la serie cruda `t/R`, nunca sobre `b`, `Δ` ni sobre la fricción: esas tres son insumos definicionales del modo, y calcular desde ellas recupera la taxonomía por construcción — medir la clasificación contra sí misma con otro nombre. Las hipótesis morfológicas se escriben y fechan antes de correr. Sin pre-registro, la comparación no es prueba: es lectura a posteriori.

9. *El alcance del marco no se encoge entre versiones.* El marco teórico es cosmológico, geofísico y evolutivo; SNT es uno de sus anclajes empíricos y está contenido en él. Una versión nueva no puede reducir el marco a SNT ni renombrarlo como documento de SNT: si un axioma pierde anclaje, cambia de etiqueta, no se borra ni se subordina. Ocho de los doce axiomas no tienen dominio en SNT y no lo necesitan para existir. Esta cláusula se agrega porque la reducción ya ocurrió en versiones anteriores, empezando por el propio subtítulo de la v33.

8. *No imputación de descriptores.* Los descriptores morfológicos no computables en un dominio se registran como faltantes, con motivo. No se sustituyen por proxies construidos para completar la tabla. Es la misma regla que rige las series vacías del Dominio G, aplicada a la capa de forma.

## Estructura operativa provisional
La versión 33 deja la siguiente cadena operativa provisional, renumerada desde cero:

0. La tela de incertidumbre es el fondo que nunca se apaga.
1. El universo envía paquetes.
2. El sistema receptor recorta el fondo como cavidad y filtra los paquetes con sus modos propios.
3. El ambiente y el ecosistema modulan su despliegue.
4. La célula inicia el primer mapa operativo de trayectorias.
5. La fricción delimita la banda de realidad soportable.
6. Las trayectorias viables se estabilizan; las inviables colapsan.
7. Cuando una rama desaparece, ciertas posiciones pueden seguir abiertas.
8. El modelo crece por agregación de capas, no por reemplazo total.

En términos de SNT: el paso 0 es lo que SNT presupone; los pasos 5, 6 y 7 son lo que SNT mide *(la frase nombra variables —b, Δ, h(τ)—, no el estatus de los axiomas; el estatus vigente es el de la tabla y la Enmienda 2026-12-09)*; los pasos 1 y 2 son lo que el Dominio G intenta poner al alcance de la medición; el resto es marco.


**Capa transversal agregada en v34.** La cadena de 0 a 8 describe qué ocurre. La capa de proyección describe cómo llega a nosotros, y atraviesa todos los pasos medibles:

```
datos heterogéneos
  → sombra 𝒮_θ  (con θ declarado)
    → secuencia {𝒮_t} bajo θ fijo
      → repetición bajo θ' independiente      ← prueba de invarianza
        → reconstrucción del volumen 𝒞        ← salida: conjunto ℛ, no un elemento
          → familias morfológicas de colapso  ← vía protocolo ciego
```

El orden importa y es el declarado: los números generan proyecciones; las proyecciones permiten ver formas; las formas sugieren familias; la matemática decide si esas familias son reales, estables y predictivas. La imagen nunca sustituye al número — le entrega un candidato que verificar.

## Cierre de versión
La versión 33 no vuelve el modelo más ancho; lo vuelve más honesto y le da suelo. La principal ganancia es haber puesto la tela de incertidumbre donde corresponde, debajo de todo y fuera de la obligación de probarse, y haber dejado escrito, axioma por axioma, qué sostiene a cada uno. Dos de los doce axiomas originales tienen anclaje numérico real en un corpus de 721 casos; dos tienen infraestructura construida; el resto sigue siendo propuesta. Eso no es una versión más débil que la 32. Es la misma versión, con etiquetas.

El siguiente horizonte no cambia: traducir estos axiomas a variables, ejes y dinámicas dentro de un espacio 3D donde puedan verse desempaquetado, filtros, resonancia, fricción, colapso y ocupación de nichos como partes de una sola gramática multiescala.[cite:295][cite:300][cite:374] Lo que sí cambia es el primer paso concreto: poblar un caso del Dominio G hasta n ≥ 3 para que el Axioma 1 o el 8 pasen de infraestructura a anclado.


---

## Cierre de versión 34

La v33 le puso suelo al marco y le puso etiquetas. La v34 le pone el espacio que ese suelo prometía y, sobre todo, le pone la capa que faltaba entre el espacio y el dato: nada se observa sin proyectar, y toda proyección descarta. Esa es la ganancia real, y es de honestidad antes que de alcance — obliga a declarar desde dónde se mira cada vez que se muestra una forma.

Lo que esta versión **no** consiguió, y queda escrito para que no se pierda: el eje `u` del cubo sigue sin definición operativa en ningún dominio; el campo de fricción `φ` sigue postulado y no medido, que es el pendiente prioritario que ACO-A ya se había puesto; y el piso sigue siendo factor y no variable, lo que acota la cimática del colapso al eje acelera / no acelera. Tres huecos declarados, ninguno rellenado con proxy.

Ningún axioma cambió de estatus en esta versión. Dos de los doce originales siguen con anclaje numérico, dos con infraestructura, el resto sigue siendo propuesta, y las dos capas nuevas nacen etiquetadas: una estructural, una observable. El siguiente paso concreto tampoco cambia de naturaleza — poblar, no proponer: definir `u` en dos dominios, u operacionalizar `φ` a lo largo de un camino, o cerrar el Dominio G hasta `n ≥ 3` con el criterio ya fijado.

---

## Apéndice especulativo — el cubo ontológico
**Estatus: ESPECULATIVO. Fuera del cuerpo axiomático. No citable como premisa de ningún resultado de este marco ni del paper empírico.**

Hay una lectura del volumen que no es la del Axioma 0.1. Sostiene que el cubo no es un espacio matemático que construimos para modelar, sino una estructura real y universal de posibilidades de la que todos los sistemas son proyecciones. Bajo esa lectura, "todo está colapsando al mismo tiempo" describe una operación continua de selección: en cada instante algunas posibilidades se realizan, otras quedan excluidas, unas rutas pierden viabilidad y otras ganan probabilidad, mientras sistemas locales se reorganizan y otros sostienen estabilidad. Las capas de coexistencia que propone — posible, probable, emergente, manifestado, colapsado, residual — no serían cajones aislados: un mismo sistema puede estar manifestado a una escala, emergente a otra y colapsando a una tercera.

Está aquí y no en el cuerpo por la misma razón por la que la capa humana quedó fuera en la v33: la afirmación es infalseable con el corpus actual y su costo de defensa es filosófico, no empírico. Se conserva porque es el origen de la intuición del marco, no porque lo sostenga. El error que este apéndice existe para prevenir es escribir en registro ontológico y después citarlo como si fuera modelo medible.
