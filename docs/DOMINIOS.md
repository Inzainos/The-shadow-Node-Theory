# Desarrollo empírico por dominio — detalle

> Movido del README (2026-10-26). La tabla resumen vive arriba;
> aquí el detalle con auditorías y preregistros enlazados.

## Desarrollo empírico por dominio

El corpus consolidado contiene **721 casos**. La tela integrada contiene
**740 trayectorias**: **699 series reales versionadas** (B 446, E3 234, ACO 18,
G 1) y **41 sombras** para casos sin serie temporal cruda versionada. Son dos
conjuntos con propósitos distintos; las sombras no amplían el corpus de casos
reales. La tabla siguiente resume **cómo se desarrolló y qué sobrevivió en cada
dominio**, con enlaces a las auditorías y preregistros correspondientes.

### A — Ciudades

El corpus contiene cuatro comparaciones urbanas. La reconstrucción con World
Urbanization Prospects no recupera la receta publicada de forma consistente:
solo 1/4 coincide, y esa coincidencia usa una ventana de 69 observaciones
frente a las siete del caso publicado, por lo que se considera espuria. A no es
un dominio reproducible y no se calibra como tal en RC1.

Un análisis distinto, pre-registrado, contrastó ocho traslados o desarrollos
urbanos con controles de dinámica basal: los ocho mostraron una pendiente
mayor (`d > 0`; Wilcoxon unilateral `p = 0.0039`). El resultado es favorable a
esa pregunta estrecha, no una reparación de los cuatro casos del corpus. Con
`n = 8`, ese `p` es el **mínimo alcanzable** de la prueba unilateral
(1/2⁸ = 0.0039): 8 de 8 es el resultado más extremo posible, así que la
cifra habla de ausencia total de contraejemplos, no de la magnitud del
efecto. La
fuente solo incluye aglomeraciones de al menos 300.000 habitantes, lo que deja
un sesgo de selección/supervivencia y excluye ciudades pequeñas.

**Informes:** [RC1 en dominios restantes](../reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md) ·
[prueba pre-registrada de disparadores urbanos](../reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md) ·
[bloqueo de la fuente WUP para ciudades menores](../reconstruction_real/audits/RESULTADOS_DESBLOQUEOS_2026-10-18.md).

### B — Países y trayectoria hub–nodo

Las 446 pendientes se reconstruyen desde Maddison Project Database 2020. La
reproducción confirma la receta y los valores descriptivos; no resuelve la
inferencia: 445/446 series presentan autocorrelación severa, el `n_eff` mediano
es 2,2 y 290/446 no son estimables con el criterio aplicado. En la recalibración
pre-registrada de 200.000 simulaciones, la tasa de falsos positivos de la cota
AR(1) fue 7,962% (IC95 `[7,76%, 8,17%]`), fuera de la banda de admisión
`[2,5%, 7,5%]`; ninguno de los 12 métodos la superó. El valor puntual para B
queda **indecidible**.

También se probó si la asignación original del hub por PIB medio creaba parte
de la asociación. Con hubs derivados de comercio, la correlación entre
pendiente y brecha inicial fue `ρ = −0,153` (`p = 0,125`); frente a controles
con brecha comparable no hubo diferencia (mediana `d = −0,014`, Wilcoxon
`p = 0,78`). Esta reconstrucción alternativa no sustituye el corpus B: muestra
que cambiar la definición del hub cambia la pregunta y no recupera evidencia
de acoplamiento comercial.

La tela v2 sí integra las 446 series reales de B. Su pendiente temprana y la
dirección al cierre se asocian débilmente (`ρ = +0,224`, `p = 1,7×10⁻⁶`), pero
la autocorrelación, la selección de pares y la dependencia por dominio impiden
leerlo como predicción validada.

**Informes:** [recalibración B](../reconstruction_real/audits/RESULTADOS_RECALIBRACION_DOMINIO_B_2026-10-03.md) ·
[hub comercial](../reconstruction_real/audits/RECONSTRUCCION_DOMINIO_B_HUB_COMERCIO.md) ·
[dirección temprana en tela v2](../reconstruction_real/audits/TELA_EXOGENA_2026-10-21.md).

### C — Regiones y curva rango–tamaño

La reconstrucción temporal de los 23 casos del corpus reproduce las pendientes
con la receta pre-especificada. Sin embargo, la autocorrelación es incluso más
fuerte que en B (`ρ` AR(1) mediana 0,970); 12/23 casos tienen `n_eff < 3`.
La significancia nominal de las filas no debe interpretarse como evidencia
independiente.

En la prueba RC1, el error AIC para la banda `b ≥ 1` fue 22,6%, sobre el límite
pre-registrado de 20%, de modo que la banda queda **no interpretable por AIC**
para C. En una pregunta distinta —la curva rango–tamaño de las 32 entidades
mexicanas— la lognormal mejoró el AIC en 65,04 puntos; la prueba de Clauset
tuvo 96,4% de falsos “sobrevive” sobre datos lognormales simulados. La
interpretación de apego preferencial no está respaldada por ese ajuste. Una
réplica internacional encontró lognormal en cinco de seis niveles y potencia
en municipios de Brasil; la prueba de Clauset no alcanzó poder suficiente en
ninguno.

**Informes:** [RC1 y autocorrelación de C](../reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md) ·
[comparación lognormal en México](../reconstruction_real/audits/RESULTADOS_LOGNORMAL_2026-10-02.md) ·
[réplica internacional de rango–tamaño](../reconstruction_real/audits/RESULTADOS_RANGO_TAMANO_2026-10-02.md).

### D — Digital / HackerEarth

Los tres casos del corpus dependen de datos propietarios: D sigue
**no reproducible** desde el repositorio. La auditoría de un reporte posterior
encontró que sus AUC de 0,9994 y 1,0 eran circulares: la etiqueta de retención
se derivaba de la misma puntuación CSI_V3 que aparecía entre las variables de
entrada. Esas cifras no se citan como capacidad predictiva.

Con una etiqueta temporal externa —inactividad en los 30 días posteriores a
un corte—, la evaluación prospectiva sobre los datos disponibles obtuvo AUC
`0,836 ± 0,038` (`n = 2.058`) y `0,893 ± 0,041` para usuarios con antigüedad
de al menos siete días (`n = 137`). Es una medición de una cohorte y un corte,
con censura a la derecha; informa sobre esa evaluación de HackerEarth, no
reproduce ni valida los tres casos D del corpus SNT.

**Informe:** [auditoría y evaluación temporal de HackerEarth](../reconstruction_real/audits/REVISION_REPORTE_HACKEREARTH_2026-10-18.md).

### E1 — Expansión territorial

Los cuatro casos no se reproducen desde las series crudas con las
construcciones evaluadas. El resultado vigente es **no reproducible**, no una
confirmación de `R(t)`. La tela usa sombras para representar los casos donde no
hay series verificables; esas curvas son proyecciones del ajuste, no
observaciones territoriales. E1 queda fuera de las conclusiones de
reproducibilidad.

**Informes:** [RC1 en dominios restantes](../reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md) ·
[prueba pre-registrada de series COVID y E1](../reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md).

### E2 — Depredador–presa

De los dos casos, E2_01 reproduce `b`, `R²` y Durbin–Watson al decimal;
E2_02 no reproduce con ninguna de las cuatro recetas evaluadas. RC1 se aplica
solo a E2_01: la tasa de error AIC en la banda contrafactual `b ≥ 1` fue 94%.
Al ser un solo caso reproducible, no es una calibración representativa del
dominio ni autoriza generalización biológica.

**Informe:** [RC1 en dominios restantes](../reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md).

### E3 — Expansión epidemiológica

Los 234 casos corresponden a trayectorias de COVID seleccionadas por una
receta de crecimiento. Con OWID versionado, 233/234 pendientes se reproducen
dentro de ±0,01; la única excepción es E3_060, que permanece faltante donde
no se reproduce. De 234 series, 198 son estimables tras el ajuste por
autocorrelación; la cota AR(1) conservadora deja 176 casos significativos
(196 bajo la variante superior). A diferencia de B, la señal descriptiva de
crecimiento sobrevive la cota conservadora en esta cohorte seleccionada.

La calibración RC1 reporta error AIC de 80,3% en la banda `b ≥ 1`, así que
esa banda no clasifica un régimen en E3. En la tela integrada, 233/234 curvas
son series reales; la pendiente temprana y el destino se asocian fuertemente
(`ρ = +0,823`), pero la selección por fase de crecimiento hace que esta
asociación sea descriptiva, no una prueba prospectiva de predicción ni una
regla para otras epidemias.

**Informes:** [reconstrucción y corrección por autocorrelación](../reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md) ·
[RC1 por dominio](../reconstruction_real/audits/RESULTADOS_RC1_SUPERLINEAL_2026-10-02.md) ·
[series reales de la tela](../reconstruction_real/audits/TELA_EXOGENA_2026-10-21.md) ·
[r² crudo actualizado](../reconstruction_real/audits/RESULTADOS_DESBLOQUEOS_2026-10-18.md).

### F — Sistemas físicos

Los cuatro registros F1–F3 describen relaciones de masa u órbita, no
trayectorias temporales `R(t)` comparables con las de B o E3. Por esa
diferencia de objeto no se calibran en RC1 como series temporales. En la tela,
sus trayectorias son sombras del modelo y no series físicas observadas; no se
extraen conclusiones de dominio a partir de su forma.

**Referencia:** [RC1 en dominios restantes](../reconstruction_real/audits/RESULTADOS_RC1_DOMINIOS_RESTANTES_2026-10-17.md).

### G — Geoquímica de Bennu

G cuenta con un caso y tres puntos versionados para un proxy geoquímico. Es una
trayectoria exploratoria, insuficiente para estimar variabilidad del dominio,
validar una ley de escala o generalizar a otros cuerpos menores. La tela la
incluye como una serie real de un solo caso, no como réplica de una población.

**Referencia:** [capa exógena de la tela v2](../reconstruction_real/audits/TELA_EXOGENA_2026-10-21.md).

### ACO-A — Colapso y absorción

ACO-A es un eje complementario a la satelización, no otro nombre para `b ≥ 1`.
Sus 18 casos tienen trayectorias crudas versionadas. En esta muestra,
`|log₁₀ m|` mediano cae de 0,292 a 0,071 desde el inicio hasta el final:
descripción compatible con convergencia hacia `m≈1`, no prueba de atractor
universal. La diferencia entre disparadores abruptos y graduales tampoco fue
concluyente (`p = 0,101`; permutación intra-dominio `p = 0,938`).

La aplicación externa pre-registrada a 450 paquetes npm encontró asociación
pequeña entre `b` y `Δ` (`ρ = +0,114`, IC95 `[+0,016, +0,209]`), compatible con
el criterio de equivalencia de esa prueba. El hazard observado decrece con
edad (`ρ = −0,716`, `p = 0,013`, dos colas), con advertencias por censura y
mezcla edad-periodo-cohorte. No se generaliza desde npm a todos los sistemas.

**Informes:** [ACO-A en npm](../reconstruction_real/audits/RESULTADOS_NPM_2026-10-02.md) ·
[cohorte original y hazard](../reconstruction_real/audits/RESULTADOS_PREREGISTRO_2026-09-27.md) ·
[tela integrada](../reconstruction_real/audits/TELA_V2_INTEGRADA_2026-10-21.md).

### Comparación visual de las trayectorias

La placa y las medianas por dominio resumen la **tela integrada**: las series
reales se incluyen donde existen y las sombras permanecen visibles como
reconstrucciones del modelo. La placa no identifica por sí sola mecanismo,
dominio ni fricción. La figura de tonos es una descripción espectral; `φ`
sigue siendo categórica/postulada, no una variable física medida.

<p align="center">
  <img src="../figures/fig_tela_cimatica_chladni.png" alt="Densidad y trayectorias medianas por dominio en la tela integrada" width="100%">
  <br>
  <img src="../figures/fig_tela_cimatica_tonos.png" alt="Espectros medianos por dominio en la tela integrada" width="85%">
</p>

En la prueba leave-one-out por centroide, la tela integrada obtiene 50,7% de
clasificación por dominio y 66,2% por tono nominal. La línea base
mayoritaria es 60,5% (dominio) y 63,8% (tono): en dominio la tela queda por
debajo de la base. Es una evaluación exploratoria sin calibración de
clasificador. El origen único en `m=1` de la
primera versión se retiró: era consecuencia de las sombras, que se construían
con ese punto inicial. En v2 las 699 series reales nacen en escalas distintas;
las 41 sombras mantienen su etiqueta de modelo.

**Informes de las figuras y resultados:** [integración v2](../reconstruction_real/audits/TELA_V2_INTEGRADA_2026-10-21.md) ·
[capa cimática](../reconstruction_real/audits/TELA_CIMATICA_2026-10-21.md) ·
[proyección y datos](../reconstruction_real/audits/TELA_DE_INCERTIDUMBRE_2026-10-21.md).


## Dominios nuevos (fuera del corpus de 721 casos)

Estos dominios se aplicaron después de cerrar el corpus. **No suman a los 721 casos ni a las 740 trayectorias de la tela** (699 series reales y 41 sombras) y no forman parte de las comparaciones de la sección anterior. Ninguno tiene hoy un resultado confirmatorio. Cada uno lleva su preregistro, con los datos «ya vistos» declarados antes de la prueba.

### Estado (Paraguay)

- **Datos:** DNCP (OCDS) y MEF API v1; el nodo es la entidad compradora. Documento base: [`estado-snt.md`](estado-snt.md); valores congelados: [`estado-snt-valores.csv`](estado-snt-valores.csv).
- **Preregistro:** [`PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md`](../reconstruction_real/preregistro/PREREGISTRO_ESTADO_PARAGUAY_2026-12-05.md), con las adendas [1](../reconstruction_real/preregistro/ADENDA1_ESTADO_CONGELAMIENTO_B_2026-12-05.md) (congelamiento de `b`) y [2](../reconstruction_real/preregistro/ADENDA2_ESTADO_POBLACION_H3_2026-12-05.md) (población de H3).
- **Unidad y tamaño:** el CSV de valores congelados cubre 372 entidades compradoras (ventana de ajuste 2012–2025).
- **H1 y H2:** exploratorias, sobre años ya vistos (2012–2025); no tienen valor de contraste ni veredicto. Resultados y su estatus en [`ESTADO_EXPLORATORIO_H1_H2_2026-12-05.md`](ESTADO_EXPLORATORIO_H1_H2_2026-12-05.md); las tablas se regeneran byte a byte desde la tabla DNCP versionada ([`estado_exploratorio_h1.csv`](../reconstruction_real/data/estado_paraguay/estado_exploratorio_h1.csv), [`estado_exploratorio_h2.csv`](../reconstruction_real/data/estado_paraguay/estado_exploratorio_h2.csv); prueba `test_estado_h1_h2_real.py`). Si alguna pasa a confirmatoria, el criterio se fija por adenda antes de mirar 2026.
  - **H1 (estabilidad del núcleo):** τ de Kendall entre años consecutivos va de 0.34 a 0.56 y nunca llega a 0.70; el top-3 es el mismo conjunto en 8 pares consecutivos (2017-2018 a 2024-2025) y cambia antes.
  - **H2 (porción municipal del licitado):** 5.73 % en 2025 (232 municipalidades con licitado), pero la serie no es estable: 18.05 % en 2013 y 0.06 % en 2012, con cobertura parcial en los años tempranos. El valor de 2025 es un punto de la serie, no un valor típico.
- **H3 (única confirmatoria):** el signo de `b` congelado con 2012–2025 contra la dirección del cambio en 2026. Pendiente: se corre con el release completo de 2026 posterior al 2027-01-31, con las tres líneas base y los fallos reportados con la misma prominencia que los aciertos.

### Finanzas — BIS (flujos entre países)

- **Datos:** estadísticas bancarias del BIS (claims transfronterizos), unidad país o jurisdicción contraparte; licencia pendiente de revisión por indicador (uso interno, sin redistribución de datos crudos).
- **Preregistro:** [`PREREGISTRO_BIS_FINANZAS_2026-12-07.md`](../reconstruction_real/preregistro/PREREGISTRO_BIS_FINANZAS_2026-12-07.md) y adendas [1](../reconstruction_real/preregistro/ADENDA1_BIS_MAPEO_Y_SCRIPT_2026-12-08.md) a [5](../reconstruction_real/preregistro/ADENDA5_BIS_CONGELAMIENTO_B_PROSP_2026-12-08.md).
- **H3-BIS, perfil retro (corrido una vez, 2026-12-08): no concluyente.** Con `b` congelado sobre 2000–2019, el signo acertó la dirección de ΔR 2019→2025 en 44.2 % de 206 contrapartes, frente a 66.5 % de la clase mayoritaria y 51.5 % de la persistencia. Las cuatro variantes dan «no concluyente». Resultado en la [adenda 3](../reconstruction_real/preregistro/ADENDA3_BIS_RESULTADO_RETRO_2026-12-08.md); la regla de muestra emparejada del perfil prospectivo, en la [adenda 4](../reconstruction_real/preregistro/ADENDA4_BIS_NOTA_RETRO_Y_REGLA_PROSPECTIVA_2026-12-08.md).
- **H3-BIS-P (prospectivo):** `b` congelados en la adenda 5; pendiente de la publicación del BIS 2026-Q4.
- **Lectura de `b`:** en R-análogo (cuota de una contraparte frente al resto del sistema), `b < 0` aparece por construcción cuando el total se ensancha o pocas contrapartes crecen; no se lee como «el nodo gana terreno».

### Finanzas-mundo (Banco Mundial)

- **Qué es:** aplicación descriptiva del R-análogo sobre indicadores bancarios del Banco Mundial (1960–2024). Sin preregistro: todo se declara «ya visto» en los preregistros posteriores y este dominio no se usa como contraste.
- **Reproducibilidad:** el script y los CSV de origen se recuperaron y verificaron ([`FINANZAS_MUNDO_ORIGEN_2026-12-07.md`](FINANZAS_MUNDO_ORIGEN_2026-12-07.md)): el CSV de valores se regenera byte a byte. **El texto original se recuperó y verificó el 2026-12-10** ([`item1-finanzas-mundo-original.md`](cierre-huecos-2026-12-10/item1-finanzas-mundo-original.md)): el cuerpo de las copias del 2026-11-09, sin la cabecera de registro de 8 líneas, produce exactamente el SHA-256 (`b10a8989…6a978`) y el MD5 (`f26ef328…f24b`) declarados; la reconstrucción verificada está en [`finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md`](cierre-huecos-2026-12-10/finanzas-mundo-snt-original-2026-11-07-RECONSTRUIDO.md) (34 188 B, 258 líneas). Ningún archivo íntegro con ese hash se encontró en disco ni en Drive (Drive conserva una sola copia, de 37 516 B).
- **Cifras (desde [`finanzas-mundo-snt-valores.csv`](../reconstruction_real/data/finanzas_mundo/finanzas-mundo-snt-valores.csv)):** R-análogo de morosidad `R_NPL = NPL/(100 − NPL)` en 143 países con serie suficiente (ventana 2010–último dato). Clasificación por `b`: 81 con `b < 0`, 58 con `0 ≤ b < 1` y 4 en la banda descriptiva `b ≥ 1` (máximo 1.597, Congo Rep.; no es prueba de superlinealidad). 66 países cruzan la banda de alerta (`R_NPL > 0.10`) y 25 la de crisis (`R_NPL > 0.25`) dentro de su ventana. Paraguay: `b_R = 0.217`, sin cruces. Como en todo R-análogo, `b < 0` describe una cuota que cae, no un «nodo que gana terreno».
- **Vocabulario:** el documento usa «luz», «sombra», «puente» y «hub» con definiciones anteriores a la depuración del glosario; los números no cambian, pero esas lecturas no entran como evidencia ([glosario](GLOSARIO_SNT.md)).

### Ueno (caso, Paraguay)

- Un solo caso del sistema financiero paraguayo, con bandas de Roche. Documentos en [`ueno-2026-11-07/`](ueno-2026-11-07/). Es descriptivo, n = 1, y no generaliza. El umbral de Roche-R se lee de la propia tabla, por lo que es circular (glosario, §3).
- **Cifras (desde [`tabla-maestra-ueno-mef.csv`](ueno-2026-11-07/tabla-maestra-ueno-mef.csv); verificador `verificar_v3.py`):** `R(t)` = fondos públicos en Ueno / fondos públicos en el resto del sistema (MEF). La tabla tiene 39 de 45 meses con PDF del MEF y 31 meses con `R(t)`. Primer mes con `R ≥ 0.10`: diciembre de 2024, R = 0.1021. Ajuste de la serie completa (origen feb 2024, t calendario): b = 0.8234, R² = 0.9108, n = 31. Es la trayectoria de un caso que ya terminó en resolución del BCP; no es una predicción ni calibra umbrales para otros sistemas.

### Energía (generación eléctrica por país, OWID) — H3-E

- Preregistro sellado el 2026-12-14 ([`PREREGISTRO_ENERGIA_2026-12-14.md`](../reconstruction_real/preregistro/PREREGISTRO_ENERGIA_2026-12-14.md)) con sus adendas 0–3. Dato: `electricity_generation_twh` de la compilación OWID (CC BY 4.0), versionado en [`reconstruction_real/data/energia/`](../reconstruction_real/data/energia/) con su SHA-256. `R_c(t)` = generación del país / generación del resto del panel (R-análogo).
- **Panel (adenda 0):** el panel sellado (1980–2024) tenía 1 país, porque la variable solo tiene dato desde 1985 o 2000. El principal pasó a ser el panel 2000–2024, con 193 países (Paraguay incluido) y ajuste 2000–2019. La sensibilidad es el panel 1985–2024, con 75 países. Ambos se fijaron solo con la disponibilidad de celdas.
- **Resultado (corrida única, [adenda 3](../reconstruction_real/preregistro/ADENDA3_ENERGIA_RESULTADO_2026-12-14.md)): H3-E no respaldada: el signo de b predice peor que la clase mayoritaria (58.9 % vs 66.7 %, IC95 52.1–65.6).** Veredicto de la regla: no concluyente — por debajo de la línea base.
  - El signo de `b` congelado acertó la dirección de R 2019→2024 en el 58.9 % de 192 países; la clase mayoritaria («R baja») acierta el 66.7 % y la persistencia el 60.9 %.
  - Sí supera al nulo AR(1), con p < 0.0005, pero ese nulo revierte a la media.
  - Sensibilidades (no deciden): panel 1985, 62.7 % de 75 (falsa: el IC95 incluye la mayoría, 68.0 %); total con entradas, 59.8 % de 194 (falsa); sin el top-5 de 2019, 57.8 % de 187 (por debajo de la línea base). La ponderada por generación de 2019 está en la adenda 3.
  - El hindcast exploratorio (b hasta 2014) acierta entre 68 % y 73 %, sin separarse de la persistencia.
- **Incidente declarado:** en la corrida 1 una clave del JSON pisó el bloque de resultados del panel 1985. Se corrigió el nombre de la clave y la corrida 2 reprodujo byte a byte los CSV de detalle (adenda 3 §3).
- **H3-E-P (prospectiva), reglas y b listos el 2026-12-23, sin sellar todavía:** panel de 89 países con dato 2000–2025; 32 con b > 0 y 57 con b < 0 ([adenda 4](../reconstruction_real/preregistro/ADENDA4_ENERGIA_H3EP_REGLAS_2026-12-23.md), [adenda 5](../reconstruction_real/preregistro/ADENDA5_ENERGIA_H3EP_CONGELAMIENTO_B_2026-12-23.md)). El sello externo será el release que las contenga, antes de abrir datos anuales de 2026. Contraste: 2027-06-30, o 2027-10-31 si no hay cobertura.
  - Ensayo exploratorio un año atrás (b con 2000–2024, dirección 2024→2025; no es contraste): 65.2 % de 89 países, frente a 69.7 % de la clase mayoritaria y 61.8 % de la persistencia (IC95 55.1–75.3).
- **Orden del sellado de H3-E:** el sellado, las adendas y la corrida de H3-E ocurrieron el mismo día en commits locales: su orden se acredita solo con la historia de git (adenda 3 §5). La parte subnacional (ANDE, Itaipú, Yacyretá, Acaray) sigue exploratoria y PENDIENTE DEL DATO.

### Medios y Salud (y el inventario de Energía)

- **Sin análisis SNT y sin resultado en Medios ni en Salud.** El inventario de archivos y de lo «visto» y «sin ver» está en [`DOMINIOS_NUEVOS_VISTO_SIN_VER_2026-12-07.md`](DOMINIOS_NUEVOS_VISTO_SIN_VER_2026-12-07.md). El cierre de huecos del 2026-12-10 ([`cierre-huecos-2026-12-10/`](cierre-huecos-2026-12-10/)) cambió el estado así (cifras reportadas por quien corrió la recuperación, salvo las comprobadas en la revisión: hashes de los archivos de Finanzas-mundo y del manifiesto GDELT):
  - **Energía:** series de ANDE, Itaipú y Yacyretá obtenidas solo en parte (Yacyretá hasta junio de 2012; Acaray no tiene serie propia); la base OLADE sieLAC no se obtuvo, y sus términos prohíben almacenar, transformar o distribuir sin autorización previa. El borrador de preregistro ([`PREREGISTRO_ENERGIA_BORRADOR_2026-12-10.md`](cierre-huecos-2026-12-10/PREREGISTRO_ENERGIA_BORRADOR_2026-12-10.md)) quedó como histórico: se selló el 2026-12-14 (sección anterior); la parte subnacional no congela ninguna hipótesis confirmatoria.
  - **Medios:** ventana de 30 días de GDELT (2026-11-10 → 2026-12-10) descargada, con manifiesto por slot; se midió solo cobertura. Corrección de método: Paraguay es `PA` (FIPS) en los campos geográficos y `PRY` en los de actor, no `PY`.
  - **Salud:** definición propuesta de hub (MSPBS) y de sombra (clínica informal; farmacia sin registro), **pendiente de confirmación del autor**. Los 6 CSV de SICIAP siguen sin descargarse (portal en mantenimiento).
  - **Decisiones del autor, 2026-12-10 (confirmadas en esta sesión):** Energía, un solo preregistro con país y subnacional (opción b del expediente, que recomendaba la c); sieLAC solo como consulta con cita, sin almacenar, transformar ni distribuir (D-LIC-1); Salud, hub = MSPBS y sombra = clínica informal y farmacia sin registro, como definición vigente (propuesta D-01 confirmada).
  - **Decisiones del autor, 2026-12-14:** Energía se sella sobre la maquinaria R/b/Roche sin nombrar hub (D-02, opción a); ANDE, Itaipú, EBY y el reporte OLADE, uso interno con cita y fecha de consulta, sin redistribuir (D-LIC-2); solo se declara la compilación OWID (D-LIC-3).
  - **Sigue abierto:** falta el criterio de licencia para DIGIES (dominio Salud); la sombra de Salud sigue sin dato medible. Ni la base OLADE ni los 6 CSV de SICIAP están en Drive (el autor lo confirmó el 2026-12-10; comprobado por título, contra el manifiesto de los zips y, el mismo día, abriendo `snt-datasets-salud-2026-12-04.zip`, que trae los datasets de Banco Mundial, GHO, OWID y UNICEF, el PDF de DIGIES y `siciap-alternativo/`, sin los 6 CSV; `snt-part1-core.zip`, de 21,6 MB, no se pudo abrir porque supera el límite de descarga del conector). El `informe-salud.md` de Drive concluye «datos insuficientes» ([actualización del 2026-12-10](DOMINIOS_NUEVOS_VISTO_SIN_VER_2026-12-07.md#actualización-2026-12-10--qué-hay-en-drive)).

### b(t) — `b` como variable de estado (7 dominios de prueba)

- **Pregunta:** si `b`, medido en ventanas sobre el nivel del nodo y con `t` absoluto, decae con la madurez (H-bt1), y si su ritmo `d` distingue dominios mejor que `b` (H-bt2). No usa `R(t)` ni mide fricción.
- **Sello:** [preregistro](../reconstruction_real/preregistro/PREREGISTRO_BT_2026-12-14.md) y adendas 0, 1, 1b y 1c, archivados en Zenodo con v2.9.0 ([10.5281/zenodo.25228211](https://doi.org/10.5281/zenodo.25228211)) 12 minutos antes de la corrida única del 2026-12-15. La segunda corrida salió idéntica ([adenda 2](../reconstruction_real/preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md)).
- **H-bt1: respaldada.** 6 de 7 dominios con `p` menor que su umbral calibrado α\*, y 446 de 588 nodos con `d < 0`. Medianas de `d`: gripe −0.729, ébola −0.688, cólera −0.499, internet −0.295, móvil −0.642, PIB de Brasil −0.059 y PIB de EE.UU. +0.064. EE.UU. no pasa: ahí `b` sube. Brasil pasa por poco.
- **H-bt2: no respaldada.** `d` clasifica mejor que el azar, pero peor que `b`.
- **Exploratorio (no cambia el veredicto):**
  - En los dominios ya vistos, `b` sube en B (mediana de `d` +0.159), A2 (+0.101) y Energía (+0.086), y baja en E3 (−0.236), E4 (−0.325) y EFIPEM (−0.127). **El decaimiento no es una propiedad general.**
  - Donde es fuerte, bastan explicaciones simples: la ola termina (epidemias) o la adopción se satura (el 82.2 % de los países prefiere la logística en móvil).
  - Con los nodos reales y autocorrelación de 0.8 a 0.95, 5 de 7 dominios siguen bajo 0.05, varios muy cerca del límite.
- **Desviación declarada:** 2 de 75 ventanas de ébola terminan después del último informe. Con el corte del texto sellado ningún veredicto cambia.
- **Salvedad principal:** los nodos comparten olas y crisis, y tanto la prueba de signos como la calibración los tratan como independientes.

## Corpus v7 (exploratorio, 2026-12-14)

**Exploratorio de punta a punta:** todos los `b` ya se habían visto y la fricción de Energía, EFIPEM, Finanzas-mundo y BIS se asignó después de verlos ([protocolo](PROTOCOLO_CORPUS_V7_2026-12-14.md), commiteado antes de calcular; [resultados](../reconstruction_real/audits/RESULTADOS_CORPUS_V7_2026-12-14.md)). El corpus de 721 casos sigue siendo la referencia publicada; v7 no lo reemplaza.

- **Composición:** 3 176 casos en 18 dominios ([`snt_corpus_v7.csv`](../reconstruction_real/data/snt_corpus_v7.csv)): los 721 de v6 más A2, B-comercio, D2 y E4 (prueba del 2026-09-27), Energía (192), EFIPEM (31), Finanzas-mundo (143) y BIS retro (206), cada uno con el `b` versionado y el SHA-256 de su fuente. Fuera: Estado-Paraguay y Ueno. Finanzas-mundo se re-descargó del Banco Mundial y reprodujo sus 143 `b` y las bandas 81 / 58 / 4.
- **Bandas:** 1 884 con `b < 0`, 1 157 con `0 ≤ b < 1` y 135 con `b ≥ 1` (v6: 187 / 432 / 102). Con serie que reproduce `b` hay 2 928 casos; la autocorrelación es alta en casi todos los dominios y con la cota AR(1) la significancia cae mucho (A2: 1 590 nominales, 32 estimables).
- **Fricción → b por dominio (15 dominios):** ρ = −0.275, permutación exacta p = 0.16 (una cola); con la mediana ρ = −0.370, p = 0.089; con EFIPEM = 3, ρ = −0.324. Lado a lado, en v6 (7 dominios), ρ = −0.356, p = 0.21; con la mediana ρ = −0.505, p = 0.13. Sin los dominios de fricción nula con `b` alto el signo se invierte (ρ = +0.142). Sin asociación detectable.
- **Fricción → b por caso (descriptivo):** ρ = +0.035 con los 3 172 casos con fricción, frente a −0.668 en v6 (n = 717); sin el polo E3/E4, ρ = +0.381 (sin E3 en v6, −0.029).
- **Forma → dominio (LOO):** 36.2 % de acierto, por debajo de la clase mayoritaria (57.4 %, A2); en v6, 53.4 % frente a 62.0 %.
- **Polo sin fricción:** E4 (mpox) se suma a E3 como polo robusto a la autocorrelación (34 a 41 de 41 estimables con la cota AR(1); E3: 176 a 196 de 197 estimables); fuera del polo no hay relación fricción → b. La prueba de conmensurabilidad (sección siguiente) indica que ese polo sale de medir acumulados en la ventana de arranque.

## Conmensurabilidad del polo E3/E4 (exploratoria, 2026-12-14)

**Exploratoria:** las series ya se habían visto; los `b` de estas construcciones no ([protocolo](PROTOCOLO_CONMENSURABILIDAD_POLO_2026-12-14.md), commiteado antes de calcular; [resultados](../reconstruction_real/audits/RESULTADOS_CONMENSURABILIDAD_POLO_2026-12-14.md)). Pregunta: el polo sin fricción de E3 y E4 usa casos acumulados en los 60 días de arranque (`b ≥ 0` por construcción); ¿sobrevive con una medición conmensurable con la de los demás dominios?

- **Veredicto de la regla: mixto.** Con el nivel de incidencia (casos nuevos, media de 7 días) en ventanas móviles sobre toda la serie, ninguna epidemia conserva la firma del polo (mediana de `b` ≥ 0.25 y como mucho 10 % de `b < 0`): E3 da mediana −0.037 con 52.7 % de `b < 0` y E4 −0.087 con 61.4 %. Con el nivel del nodo en ventanas, ningún dominio institucional tiene la firma (el más cercano, A2, mediana 0.240 con 3.0 % de `b < 0`).
- **El polo es la fase de arranque del acumulado:** en la ventana de arranque el acumulado da mediana +0.820 en E3 y +0.292 en E4, sin ningún `b < 0`; en las ventanas siguientes, +0.006 y +0.003. La incidencia ya tiene 36.3 % de `b < 0` en el arranque de E3.
- **La firma no es propia de las epidemias:** medidos en todo su período, los niveles de B (PIB per cápita, mediana +0.449), A2 (población, +0.730) y EFIPEM deflactado (+0.265) también la tienen.
- Con el hub fijo (China en COVID, Canadá en mpox) el cociente hub/nodo cae por construcción (97.8 % de `b < 0` en el arranque de E3); se reporta como descriptivo. Con umbral 1000 quedan 228 nodos en E3 y 26 de 57 en E4.
- Implicación: un preregistro de «dos regímenes» no puede apoyarse en el `b` de E3/E4 con acumulados en el arranque.
