# Auditoría de la teoría con la evidencia nueva (2026-12-08)

**Estatus: propuesta para decisión del autor. Este documento no cambia el README, el marco v34, `claims.yaml` ni ningún dato.** Cada fila lleva una acción propuesta (MANTENER, CORREGIR, RETIRAR o VERIFICAR) que el autor acepta, cambia o rechaza antes de tocar nada.

**Qué se leyó:** `README.md`, `reconstruction_real/claims.yaml`, `papers/marco_teorico.md` (v34), `docs/GLOSARIO_SNT.md`, `docs/ESTADO_EXPLORATORIO_H1_H2_2026-12-05.md`, `docs/HISTORIA.md` (cierre) y la adenda 3 del BIS. **Qué no:** los CSV y auditorías de `reconstruction_real/audits/` no se re-corrieron; las cifras previas a hoy se toman como las registran el README y el marco. El Genomic Topologic Analyzer vive fuera del repo y no se audita aquí. Los documentos de Drive no se verificaron.

## 1. Criterio

Los cuatro filtros del glosario (§1), más uno para esta auditoría: **una afirmación predictiva entra al cuerpo solo si superó, o está registrada para enfrentar, una línea base trivial sobre datos no vistos.** Lo que no cumple pasa a B (propuesta) o C (analogía), o sale.

## 2. Qué cambia la evidencia nueva

1. **La única hipótesis predictiva puesta a prueba falló.** H3-BIS retro (adenda 3): el signo de b congelado (2000–2019) acertó la dirección de ΔR 2019→2025 en 44.2 % de 206 contrapartes; mayoría 66.5 %, persistencia 51.5 %; IC95 0.374–0.510, por debajo de la mayoría en las cuatro variantes. Veredicto de la regla: no concluyente. Estado H3 y H3-BIS-P (2026-Q4) siguen pendientes: no hay hoy ninguna confirmación predictiva de b.
2. **La lectura «b < 0 = el nodo gana terreno» no transfiere a los R-análogo.** En BIS, R_c es la cuota de una contraparte contra el resto del sistema; cuando unas pocas contrapartes crecen (USA R 0.096→0.216→0.273; CYM 0.028→0.060→0.069), casi todas las demás bajan por construcción (137 de 206 bajaron). `docs/estado-snt.md` ya lo dice para Estado («casi todas las cuotas caen por construcción»). La tabla de lectura de b del README no lo dice.
3. **Estándares desiguales de «ANCLADO».** El Axioma 8 exige n ≥ 6 para anclarse (criterio del autor); el Axioma 10 está ANCLADO con un solo barrido (Delta→Ómicron, n = 1), y el Axioma 4 con una identificación de nombre.
4. **Las cifras de cabecera que el propio repo ya desmintió siguen vivas en algunos textos** (ρ = −0.68 con p = 2.5×10⁻⁹⁷ en el «Anclaje v33» del Axioma 5; LOO de tono 66.2 % sin su base en la tabla del Módulo 2; el Muro como «pico en ~5 eventos» en el Módulo 0).

## 3. Tabla de afirmaciones

| # | Afirmación | Dónde | Evidencia hoy | Acción propuesta |
|---|---|---|---|---|
| 1 | `R(t) = a·t^b` como descriptor de deriva relativa | README capa 1 | Descriptivo, reproducible; autocorrelación severa en B (n efectivo mediano 2.2; 290/446 no estimables) | **MANTENER** con las salvedades que ya trae |
| 2 | Tabla de lectura de b con «Estado estacionario / Satelización gradual / Satelización activa» | README Módulo 0 | Etiquetas con sentido dinámico; H3 retro no respalda que b prediga dirección; la tabla neutra de «La idea y sus límites» sí es descriptiva | **CORREGIR:** sustituir por la tabla neutra |
| 3 | «b < 0 = convergencia / leapfrog / el nodo gana terreno» | README capa 1 y Módulo 0; glosario (Leapfrog) | Para R-análogo (Estado, BIS, Finanzas-mundo) b < 0 sale por ensanchamiento del total | **CORREGIR:** acotar la lectura a R hub/nodo de pares; para R-análogo, nota de cuota |
| 4 | `b ≥ 1` como banda descriptiva, no superlinealidad | README | RC1: error de selección AIC 22.6 %–96.8 % | **MANTENER** |
| 5 | `b` de B como equilibrio de largo plazo | README | No confirmado (93.3 % I(1); 12.3 % cointegrado) | **MANTENER** la salvedad |
| 6 | El signo de b predice la dirección futura (H3) | Preregistros Estado y BIS | BIS retro: por debajo de las bases; Estado y BIS-P pendientes | **CORREGIR:** añadir al README «Lo que no se presenta como hallazgo» y registrar el resultado BIS con sus cifras |
| 7 | «Utilidad: … detección de cambios de régimen» | README capa 1 | No encontré una prueba que lo respalde en lo leído | **VERIFICAR**; si no existe, **RETIRAR** la frase |
| 8 | «Umbral de activación 10–15 %. Trigger abrupto vs gradual» | README Módulo 0 | `claims.yaml` registra `aco_trigger_p` = 0,101 (no significativo al 0,05) | **VERIFICAR** contra la auditoría ACO; probable **CORREGIR** o **RETIRAR** |
| 9 | ASI = δH·α/F, «umbral ASI > 1 define soberanía» | README capa y Módulo 0 | Sin validación independiente; umbral 1 vs 0.167 sin resolver; el Módulo 0 omite la salvedad que sí tiene la capa | **CORREGIR:** repetir la salvedad en el Módulo 0; decidir el umbral |
| 10 | ASI en Ueno (0/5, 0/4, 0/5) | docs de Ueno | Conteo documental de condiciones, no la fórmula | **MANTENER** con la nota «no es δH·α/F» que ya tienen |
| 11 | Tela de incertidumbre: 740 trayectorias (699 reales + 41 sombras) | README capa 4 | Inventario reproducible | **MANTENER** como visualización con receta declarada |
| 12 | «La forma identifica el dominio» | README | LOO 50.7 % < base 60.5 %; balanceada 55.6 % | **MANTENER** la formulación acotada que ya tiene el README |
| 13 | LOO del tono φ 66.2 % | README «Números clave» y Módulo 2 | Base 63.8 %; balanceada 36.4 % vs 33.3 % azar (p = 0,13); el tono es el dominio por construcción | **CORREGIR:** poner la base al lado en el Módulo 2 y no listarlo como hallazgo |
| 14 | Capa 5 «Tela simática» / cimática del colapso | README capas, marco Axioma 12 | Analogía de forma; sin clasificador validado | **RETIRAR** de la lista de capas; dejar como visualización/analogía (C) |
| 15 | Campo de fricción φ como Capa 3 | README capa 3 y figura `campo_phi` | Postulado por dominio, no medido (README «no se presenta») | **CORREGIR:** rotular «postulado» junto a la capa y la figura |
| 16 | Fricción → b (ρ = −0.68, p = 2.5×10⁻⁹⁷) | Marco Axioma 5 «Anclaje v33» | Artefacto de independencia: p_perm = 0,053; MixedLM p = 0,57; dominios nuevos p = 0,39; por caso, ρ = +0,09 | **CORREGIR:** quitar la cifra como anclaje; conservar la nota de auditoría |
| 17 | Axioma 4 «ANCLADO» | Marco | El anclaje identifica «banda soportable» con el Principio de Mínima Fricción «por nombre»; depende de φ postulada; la prueba prospectiva de ACO-A no ha corrido | **CORREGIR** a CONCEPTUAL |
| 18 | Axioma 5 «ANCLADO PARCIAL» | Marco | Fricción → Δ con n = 6 en un dominio (ρ = −1.000 con n = 6); lo astronómico es física conocida, no prueba de SNT | **CORREGIR** a CONCEPTUAL con anclaje local declarado |
| 19 | Axioma 10 «ANCLADO» («el anclaje más literal de los doce») | Marco | Un solo barrido (Delta→Ómicron, k = 0.218/día, R² = 0.79) | **CORREGIR** a caso (n = 1), con el mismo criterio que el Axioma 8 |
| 20 | Convergencia descriptiva de ACO-A | README | p = 0,013 contra AR(1), ligada a ventanas acabadas en evento; las de B no convergen | **MANTENER** con la salvedad que ya trae |
| 21 | Cinco modos de colapso ACO-A | README Módulo 1 | Taxonomía descriptiva de 18 casos | **MANTENER** como descriptiva, sin lectura predictiva |
| 22 | Backcast P1a/P2 «respaldadas», P3 inconcluso | README | Retrospectivo; prueba prospectiva 2026-09-30 → 2027-09-30 pendiente | **MANTENER** rotulado «no confirmatorio» |
| 23 | Muro de los 5 eventos | README, Módulo 0 | Medición posterior: gradiente sin acantilado (<5 tipos: 97.4 %; ≥5: 86.2 %; tasa base 92.7 %, que vacía el «>90 %»); vive en Drive sin versionar | **RETIRAR** como umbral y la frase «pico de churn en ~5 eventos»; conservar el gradiente cuando se versione |
| 24 | Taxonomía de cinco niveles (N0–N3, E) y niveles de hub por cuota de reservas | README Módulo 0; Finanzas-mundo | Hub y sombra «no medido» (glosario); los cortes 10 %/3 %/1 % son arbitrarios | **RETIRAR** del cuerpo; pasar a B (propuesta) |
| 25 | Vocabulario retirado (luz, puente, hub distribuidor, fractura, breach, switchover, semáforo) | Docs de Ueno y Finanzas | Sin operacionalización | **MANTENER fuera de alcance**; no citar como evidencia |
| 26 | EFIPEM: 62 ajustes, b media −0.049, «convergencia fiscal dominante» | README Módulo 0 | R es cuota Nacional/Estado; no se vio control de autocorrelación ni n efectivo | **VERIFICAR** con el mismo control que B; añadir la nota de cuota |
| 27 | Estado H1/H2 | `ESTADO_EXPLORATORIO` | τ 0.34–0.56; porción municipal 0.06 %–18 %; exploratorio, sin veredicto | **MANTENER** exploratorio; no citar 5.35 % como valor típico |
| 28 | Axiomas 0, 0.1, 0.2 y CONCEPTUALES sin dominio (2, 3, 6, 7, 9, 11, 12) | Marco v34 | No falsables hoy; el propio marco dice que no es el marco de SNT | **SEPARAR:** documento aparte «marco conceptual (especulativo)», fuera del cuerpo del repo y del README; sin borrar |

## 4. Orden sugerido para aplicar

1. **PR A (texto del README y del marco):** filas 2, 3, 6, 9, 13, 14, 15, 16, 17, 18, 19, 23, 24 y las frases de 7 y 8 si el autor las confirma.
2. **PR B (`claims.yaml`):** al cambiar el README, mover los `readme`/`esperado` en el mismo PR, y añadir como claims el resultado BIS retro desde los CSV versionados de la adenda 3.
3. **Verificaciones previas:** filas 7, 8 y 26.
4. **Separación del marco (fila 28):** rama propia, solo mover archivos.

## 5. Qué decide el autor

Acepta, cambia o rechaza cada fila. Las acciones sobre axiomas (17–19, 28) cambian etiquetas del marco: la decisión es suya, como en el Axioma 5 (2026-10-26).

## 6. Ejecución (registro agregado el 2026-12-09)

Este documento queda como fue entregado; esta sección solo registra qué se ejecutó.

| Fila | Decisión del autor (2026-12-09) | Dónde quedó |
|---|---|---|
| 14 | Capa 5 «Tela simática» fuera de la lista de capas | `README.md` (capas, Módulo 2, enlace de Fuentes); glosario §5 (C). Scripts, datos y auditorías se conservan |
| 17 | Axioma 4 → CONCEPTUAL | `papers/marco_axiomas_conceptuales.md` |
| 18 | Axioma 5 → CONCEPTUAL, con anclaje local declarado | `papers/marco_axiomas_conceptuales.md` |
| 19 | Axioma 10 → caso (n = 1) | `papers/marco_teorico.md`, etiqueta nueva CASO |
| 24 | Taxonomía de cinco niveles → propuesta B | `docs/GLOSARIO_SNT.md` §4; el README deja un puntero |
| 28 | Separar los axiomas conceptuales | `papers/marco_axiomas_conceptuales.md`. Se movieron solo los de etiqueta CONCEPTUAL (2, 3, 4, 5, 6, 7, 9, 11, 12); los Axiomas 0, 0.1 y 0.2 siguen en el marco por llevar etiquetas propias (FUNDAMENTAL, ESTRUCTURAL, OBSERVABLE) |
