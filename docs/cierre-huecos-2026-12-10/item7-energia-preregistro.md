# Expediente de decisión — Energía: ¿preregistro solo a nivel país?

**Tarea 7 — Orden de cierre de huecos del Capitán (2026-12-10)**
**Fecha del expediente:** 2026-12-10 · **Estado:** expediente preparado para decisión del Capitán (la decisión final es suya)
**Regla aplicada:** solo recuperación e inventario; no se corrió análisis estadístico nuevo.

## 0. La pregunta

¿El preregistro de Energía se sella solo a nivel país, o también a nivel subnacional (por planta/región: ANDE, Itaipú, Yacyretá, Acaray)?

## 1. Qué es un preregistro en este proyecto (precedentes)

Un preregistro aquí es un texto sellado por el commit git que lo fija; después del sellado, solo adendas (append-only, sin tocar el texto original). El sellado externo (Zenodo) queda pendiente en todos los casos. Su contenido estándar, según los dos preregistros de dominio más recientes:

1. **Datos y procedencia** (fuentes, licencias, SHA-256 de cada entrada verificado por script antes de leer, logs).
2. **Unidad de análisis** (el nivel al que se miden las hipótesis).
3. **Reparto ya visto / sin ver** (lo visto es exploratorio; solo lo no visto puede ser confirmatorio).
4. **Hipótesis confirmatorias** (estadístico, criterio explícito de sostiene/falsa, líneas base obligatorias, IC).
5. **Exploratorio declarado** (sin valor de contraste).
6. **Fuera de alcance** (conceptos sin operacionalizar no entran como evidencia).
7. **Lo que se reporta pase lo que pase** (fallos con la misma prominencia que aciertos).

Precedentes verificados en disco:

| Preregistro | Unidad de análisis | Nivel |
|---|---|---|
| `reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md` (sellado 2026-12-05) | Entidad contratante (242 entidades); municipalidades como subgrupo (H2) | Subnacional dentro de Paraguay |
| `reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md` (sellado 2026-12-07) | País o jurisdicción contraparte | Solo país (el BIS no publica por banco) |
| Finanzas-mundo (`docs/ueno-2026-11-07/finanzas-mundo-snt.md`) | País (143 países) | Solo país |
| `reconstruction_real/preregistro/PREREGISTRO_2026-09-27.md` y demás de la carpeta | Casos del corpus / métodos | Según el objeto |

**La regla que emerge del precedente es que el nivel del preregistro sigue la unidad del dato en mano, no la ambición.** Estado pudo ir a subnacional porque su dato (DNCP) es por entidad. BIS/Finanzas-mundo se quedaron a nivel país porque su dato es por país y no existe el desglose por banco. Ningún preregistro del proyecto compromete hipótesis sobre un nivel cuyos datos no están en mano.

## 2. Estado de Energía hoy (lo verificado)

Fuente principal: `~/workspace/snt-taxonomia/energia-analisis-previos-2026-12-07.md` (2026-12-07), y la propuesta D-02 en `~/workspace/snt-taxonomia/drive-descargado-2026-12-04/propuesta-D01-D02-2026-11-12.md` (§4).

**No existe ningún análisis SNT previo de Energía.** No hay `energia-snt.md`, ni R(t) por nodo, ni b, ni bandas Roche, ni hubs medidos.

**Taxonomía (D-02, 2026-11-12): PROPUESTA, pendiente de verificación del Capitán.** Hub central propuesto: ANDE (distribuye activamente a todos los consumidores). Generadores Itaipú/Yacyretá/Acaray: Nivel 1, NO hub (concentran, no distribuyen a todos). Sombra propuesta: conexión clandestina ("enganchado"), minería no registrada, autogeneración no registrada; proxy propuesto: pérdidas no técnicas de la ANDE. Puente propuesto: comunicación de coordinación de despacho/intercambio entre dos nodos del mismo nivel, al inicio de un evento. D-02 dice explícitamente que no calcula R(t), ni b, ni bandas Roche.

**Datos en mano (verificados en esta sesión):**

| Archivo | Bytes | SHA-256 | Nivel |
|---|---|---|---|
| `datasets-nuevos-dominios/energia/owid_energy.csv` | 9.081.888 | `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` (recalculado aquí; coincide con PROCEDENCIA y manifiesto) | **Solo país.** 19.494 filas × 130 columnas; Paraguay 46 filas, 1980–2025. NO distingue ANDE / Itaipú / Yacyretá / Acaray. |
| `datasets-nuevos-dominios/energia/hubenergia-metadatos-generacion-capacidad-consumo.pdf` | 221.501 | `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2` | Metadatos BID/OLADE sieLAC (10 pp, series 1991–2021, 27 países). **No es la base de datos.** |

**Ya visto (declarable en el preregistro):** la fila Paraguay 2025 de OWID (generación 45,35 TWh, hidro 45,11 TWh, demanda 29,65 TWh, importaciones netas −15,7 TWh, per cápita 6.466 kWh) y las dimensiones de los archivos. **Todo lo demás de la serie OWID está sin ver** (los demás países, años y columnas), por lo que un diseño confirmatorio a nivel país es posible.

**Gaps para el nivel subnacional (D-02 §4.7, textual):** (1) datos por unidad (ANDE / Itaipú / Yacyretá / Acaray) — OWID no los distingue; (2) pérdidas de la ANDE (técnicas vs no técnicas) — OWID no las trae (el balance anual cierra exacto: generación − demanda = exportaciones netas, sin término residual); (3) registros de despacho (ANDE/CND) — sin ellos no se mide el puente; (4) criptominería — sin dataset; (5) concesiones y tarifas por unidad — sin dataset.

**Pendientes que condicionan el preregistro, existan o no las series:** D-03 (operacionalizar la luz como energía liberada) sigue pendiente de decisión del Capitán; la luz no puede entrar como evidencia (como en Estado: fuera de alcance). La taxonomía D-02 aún no está verificada por el Capitán.

## 3. Opciones

### Opción (a) — Solo país

**Alcance:** preregistro con unidad = país (Paraguay y países de comparación por pares, R5). Hipótesis confirmatoria análoga a H3: el signo de b del ajuste R(t) = a·t^b, estimado en una ventana de entrenamiento, predice la dirección del cambio de R en una ventana de prueba no vista. R por país = valor del país / valor del resto (misma forma parte/resto que Estado y Finanzas-mundo; BIS la usa igual).

**Datos necesarios:** solo OWID (en mano, SHA verificado). No hace falta nada más.

**Qué contendría el preregistro:** procedencia OWID + licencia CC BY 4.0; unidad país; reparto ya visto (fila Paraguay 2025 + dimensiones) vs sin ver (resto de la serie); H3-análoga con ventana de entrenamiento/prueba declarada antes de calcular, líneas base obligatorias (clase mayoritaria, persistencia, nulos AR(1) y de permutación, lección del LOO: 50,7% contra base 60,5%), IC95 por bootstrap sobre países; exploratorio (concentración por niveles, pares por clase); fuera de alcance (luz, puente, hub distribuidor, sombra por fórmula); reporte pase lo que pase.

**Riesgos/limitaciones:**
- No responde nada sobre ANDE/Itaipú/Yacyretá/Acaray como nodos: el hub, la sombra y el puente quedan fuera (ya están fuera por falta de operacionalización y de datos; el preregistro no los pierde, los pospone).
- La ventana de prueba debe diseñarse con cuidado: Paraguay 2025 ya está visto, así que no puede entrar en la ventana de prueba para Paraguay (o se usa la ventana 2021–2025 de otros países, o una ventana prospectiva cuando OWID actualice). Es un punto de diseño que el texto sellado debe fijar, no un impedimento.
- La comparación por pares (R5) es por país, no por empresa (D-02 §4.3 lo registra así).

### Opción (b) — País + subnacional por planta/región en el mismo preregistro

**Alcance:** el mismo contenido de (a) más hipótesis confirmatorias a nivel de nodo: R(t) por planta (Itaipú, Yacyretá, Acaray), R de la ANDE como distribuidor, sombra por pérdidas no técnicas, puente por eventos de despacho.

**Datos necesarios:** series por planta (generación por central), pérdidas de la ANDE (técnicas vs no técnicas), registros de despacho ANDE/CND, y concesiones/tarifas por unidad. **Ninguno está en mano** (D-02 §4.7). OWID no los trae; OLADE sieLAC documenta series por fuente, no por planta; el resto no está ni localizado.

**Qué contendría el preregistro:** lo mismo que (a) más las hipótesis por nodo — pero sin poder fijar la unidad, la ventana ni los umbrales, porque las series no existen para mirar ni su estructura.

**Riesgos/limitaciones (decisivos):**
- **No es ejecutable.** Un preregistro es un compromiso de contrastar hipótesis concretas sobre datos especificados. Comprometer hipótesis sobre series que no se han localizado ni verificado es una promesa, no un preregistro: no se puede sellar lo que no se puede correr.
- **Congelaría decisiones a ciegas.** Sin ver la estructura de los datos (qué columnas, qué cobertura, qué huecos) se fijarían unidades, ventanas y umbrales que luego habría que cambiar por adenda — lo contrario de lo que el preregistro protege.
- **Compromiso de adquisición con disponibilidad y licencia desconocidas.** Conseguir datos de la ANDE (empresa estatal) y del CND implica gestiones de acceso cuya viabilidad y licencia no están establecidas. La licencia de la base OLADE, además, está pendiente de revisión por indicador (tarea 4 en curso).
- **Precedente en contra.** Ningún preregistro del proyecto compromete un nivel sin dato en mano (BIS se quedó a nivel país por exactamente esta razón: el BIS no publica por banco).

### Opción (c) — País ahora; subnacional después, en preregistro separado

**Alcance:** se sella ahora el preregistro a nivel país (opción (a) completa) y se declara por escrito, dentro del mismo documento o en una nota, que el nivel subnacional (por planta/región) es objeto de un **segundo preregistro**, que solo se escribirá cuando las series por nodo estén en mano con procedencia y licencia verificadas. Es el mismo mecanismo que Estado usó para H1/H2: quedaron exploratorias y solo pasarían a confirmatorias con una adenda que fijara criterios **antes** de mirar los datos nuevos.

**Datos necesarios:** ahora, solo OWID. Después, las series por nodo (ver §5, disparador).

**Qué contendría el preregistro:** lo de (a), más una sección que declare el nivel subnacional como trabajo futuro declarado (qué series hacen falta, qué hipótesis se prevén: R por planta, sombra por pérdidas no técnicas, puente por eventos de despacho), sin comprometer estadísticos ni umbrales sobre datos inexistentes.

**Riesgos/limitaciones:**
- El trabajo subnacional queda condicionado a conseguir los datos (si no se consiguen, no hay segundo preregistro; eso se declara, no se esconde).
- Dos sellados en vez de uno (coste administrativo menor; es la práctica normal del proyecto: la carpeta `reconstruction_real/preregistro/` ya tiene adendas y preregistros múltiples por dominio).

## 4. Recomendación

**Recomendación: opción (c) — sellar ahora a nivel país; declarar el subnacional como segundo preregistro futuro, condicionado a tener las series en mano.**

**Motivos:**
1. **Es lo único ejecutable hoy.** El dato país está en mano, con SHA verificado, y casi toda la serie está sin ver: el diseño confirmatorio es posible ahora. El dato por nodo no existe: la opción (b) no se puede sellar.
2. **Sigue la regla del precedente.** El nivel sigue la unidad del dato (Estado: entidad porque DNCP es por entidad; BIS: país porque no hay dato por banco; Energía: país porque OWID es por país).
3. **No se pierde la pregunta por planta.** La opción (c) la deja declarada y con su disparador explícito, en vez de abandonarla (riesgo de la opción (a) pura) o de prometerla sin sustento (riesgo de la opción (b)).
4. **Protege el valor del preregistro.** Sellado un texto con hipótesis que no se pueden correr, el preregistro deja de ser un compromiso y pasa a ser una lista de deseos; la práctica de adendas del proyecto existe para cambiar lo sellado con fecha y motivo, no para rescatar textos insellables.
5. **Separa dos decisiones distintas.** La verificación de la taxonomía D-02 por el Capitán y la llegada de los datos por nodo son dos bloqueos independientes; la opción (c) permite avanzar el preregistro país sobre la maquinaria R/b/Roche (que no necesita la definición de hub) mientras esos dos bloqueos se resuelven.

**Punto que el Capitán debe decidir junto con esto:** si el preregistro país se sella antes o después de verificar la taxonomía D-02. Mi criterio: se puede sellar antes sobre la maquinaria R/b/Roche a nivel país (como Finanzas-mundo y BIS, que no nombran hub distribuidor), dejando hub/sombra/puente fuera de alcance hasta que D-02 esté verificada y existan los datos. Si el Capitán prefiere que el preregistro nombre a la ANDE como hub, entonces hay que verificar D-02 primero.

## 5. Dependencias con el inventario de Energía en curso (tarea 4, en paralelo)

No se esperó a ese inventario para este expediente. Esto es lo que cambiaría mi recomendación según lo que traiga:

| Si la tarea 4 trae… | Efecto sobre la recomendación |
|---|---|
| **Base OLADE sieLAC descargada** (series 1991–2021 por fuente/capacidad/consumo) | **No cambia la recomendación.** sieLAC es por fuente y por país, no por planta: enriquece el preregistro país (segunda fuente, contraste cruzado con OWID) pero no habilita el subnacional por planta. Habría que declarar su licencia (los términos de uso de OLADE son parte de la tarea 4). |
| **Series de la ANDE con procedencia y licencia verificadas** (generación por planta, pérdidas técnicas vs no técnicas, registros de despacho) | **Cambia la recomendación: se habilita el segundo preregistro (subnacional).** Es el disparador de la opción (c): con esas series en mano se puede escribir el preregistro por nodo (R por planta, sombra por pérdidas no técnicas, puente por eventos de despacho). No reabre el preregistro país ya sellado; es un documento aparte. |
| **Nada nuevo obtenible** (series no accesibles sin registro/pago/solicitud, o sin licencia clara) | **La recomendación queda como está.** El preregistro país se sella igual; el subnacional queda declarado como futuro y condicionado. |
| **Términos de uso de OLADE restrictivos** (si prohíben redistribución o exigen condiciones) | Afecta al preregistro país solo si se usa sieLAC como segunda fuente: habría que declarar la restricción y limitar el uso a interno, como se hizo con la licencia del MEF en Estado. No afecta al uso de OWID (CC BY 4.0). |

**Disparador explícito para el segundo preregistro (subnacional):** series por nodo en mano con (i) procedencia documentada, (ii) SHA-256 registrado en el manifiesto, (iii) licencia revisada por indicador, y (iv) taxonomía D-02 verificada por el Capitán. Sin esas cuatro, no se escribe.

## 6. Fuentes citadas

- `~/workspace/snt-repo/reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md` — modelo de preregistro de dominio (sellado 2026-12-05; unidad entidad contratante; H3 única confirmatoria; adendas append-only).
- `~/workspace/snt-repo/reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md` — modelo más reciente (sellado 2026-12-07; unidad país/contraparte; H3-BIS; adenda 1 por estructura).
- `~/workspace/snt-repo/reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_BORRADOR_2026-12-05.md` — borrador previo al sellado (decisiones del autor antes de sellar, §0).
- `~/workspace/snt-taxonomia/energia-analisis-previos-2026-12-07.md` — estado de Energía: sin análisis SNT previo; archivos, hashes y "ya visto vs sin ver".
- `~/workspace/snt-taxonomia/drive-descargado-2026-12-04/propuesta-D01-D02-2026-11-12.md` — D-02 Energía (§4.1–§4.7): flujo, hub ANDE, sombra, puente, proxies y GAPs; D-04 (§5): proxies del puente por dominio.
- `~/workspace/snt-taxonomia/datasets-nuevos-dominios/energia/owid_energy.csv` — 9.081.888 B, SHA-256 `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` (recalculado en esta sesión; coincide con PROCEDENCIA y manifiesto).
- `~/workspace/snt-taxonomia/datasets-nuevos-dominios/energia/hubenergia-metadatos-generacion-capacidad-consumo.pdf` — 221.501 B, metadatos BID/OLADE sieLAC, no la base.
- `~/workspace/snt-repo/AGENTS.md` — reglas del repo (datos reales primero; sin valores fabricados; reproducibilidad y procedencia).
- Memoria: propuestas D-01/D-02 del 2026-11-12 (hub MSPBS/ANDE; Itaipú/Yacyretá generadores Nivel 1, no hub).

---

*Expediente preparado sin análisis estadístico nuevo y sin esperar al inventario de Energía en curso. La decisión final es del Capitán.*
