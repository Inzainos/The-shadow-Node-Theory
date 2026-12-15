# Adenda 0 al preregistro b(t): sustitución de los tres dominios epidémicos

**Fecha:** 2026-12-14
**Responde a:** §3 de `PREREGISTRO_BT_2026-12-14.md` (sello `d6d5290`)
**Tipo:** append-only. Se escribe antes de descargar cualquier archivo de los dominios nuevos y antes de leer un valor de cualquier dominio de prueba.

## 1. Motivo

El preregistro pedía Zika 2015–2016, chikungunya 2014 y dengue 2023–2024 de la OPS, con series semanales por país. No se consiguieron.

- **Tableros actuales del portal de arbovirus.** El Capitán autorizó exportarlos a CSV. Solo dan un resumen por país del año en curso (2026): total de casos, confirmados, muertes, última semana reportada. No traen serie semanal.
- **Tablero histórico de chikungunya** (`ed_chikungunya_amro`): da casos **mensuales** por país de 2014 a 2017. Con 12 meses en 2014 no hay 3 ventanas válidas.
- **Tablero histórico de Zika** (`ed_zika_epicurve`): la exportación sale vacía.
- **PLISA** (`www3.paho.org/data`): error 502.
- **Otras vías:** el Drive y el disco local del Capitán no tienen copias. No se encontraron compilaciones públicas semanales por país.

**Decisión del Capitán (2026-12-14):** sustituir las tres epidemias por otros dominios no vistos con series semanales o diarias descargables.

**Lo que se vio al buscar, declarado:**
- De los tableros de la OPS: nombres de columnas y de medidas, el número de países y el rango de meses del tablero de chikungunya.
- **Un valor.** La exportación del tablero de dengue («Numeralia») traía una sola celda, el total regional de casos del año en curso, y se imprimió al inspeccionarla. No es de ningún dominio de prueba nuevo ni del periodo 2023–2024.
- Las exportaciones de la OPS se borraron sin usarse.

## 2. Dominios epidémicos nuevos

Sustituyen a los números 1–3 de la tabla de §3. Los números 4–7 (internet, móviles, PIB de EE.UU., PIB de Brasil) no cambian. Ninguno de los nuevos aparece en el repositorio: se buscó «ebola», «cholera», «cólera», «FluNet», «H1N1» e «influenza». Lo que hay de ébola es el caso histórico E3_05 «Ebola vs gorilas» (1990–2007, prevalencia en gorilas), que no es este dominio.

| # | Dominio | Nodo | Variable | Periodo (semanas ISO) | Fuente | Licencia |
|---|---|---|---|---|---|---|
| 1 | Gripe pandémica A(H1N1)pdm09 | país | muestras positivas a A(H1N1)pdm09 por semana (`AH1N12009`) | 2009-S01 a 2010-S52 | OMS, FluNet (`xmart-api-public.who.int/FLUMART/VIW_FNT`) | términos de datos de la OMS; **solo SHA en el repo** salvo que la adenda 1 encuentre una licencia que permita redistribuir |
| 2 | Ébola, África Occidental | distrito o prefectura (Guinea, Liberia, Sierra Leona) | casos nuevos por semana | 2014-S01 a 2016-S13 | HDX/OCHA ROWCA, «Sub-national time series data on Ebola cases and deaths» (`rowca-ebola-cases`) | CC0 (dominio público) |
| 3 | Cólera, Yemen | gobernación | casos sospechosos nuevos por semana | 2017-S14 a 2018-S52 | HDX, «Yemen: Cholera Outbreak Epidemiology Update Data» (OMS, datos por gobernación) | CC BY-IGO |

**Lo que se declara:**
- **Gripe.** Es una medida de laboratorio, no de casos: depende de cuántas muestras procesa cada país. Si FluNet trae varias filas por país y semana (una por origen de la muestra), se suman. La adenda 1 lo confirma por la estructura.
- **Ébola y cólera.** Las fuentes publican acumulados por fecha de informe, con fechas irregulares.

## 3. Reglas que se fijan aquí para los tres dominios epidémicos

- **Resolución.** Todo se lleva a **semanas ISO** (lunes a domingo) y se usan las ventanas semanales del preregistro: 9 semanas, paso 4, mínimo 7.
- **Fuentes con acumulado por fecha:**
  - Para cada nodo y semana se toma el **último acumulado informado** en esa semana.
  - La incidencia de la semana `w` es `acum(w) − acum(w−1)`, solo si ambas semanas tienen informe. Si falta alguna, es dato faltante. **No se interpola.**
  - Una diferencia negativa (revisión) cuenta como faltante (preregistro §1.1).
- **Fuentes con conteo por semana (FluNet):** el conteo de la semana es el nivel.
- **Nacimiento:** igual que en el preregistro (§1.2). Es la primera semana en la que el acumulado del periodo llega a ≥ 100; en ella la incidencia es > 0. En FluNet el acumulado es el de muestras positivas.
- **Calendario.** «Primera semana del periodo» y «SE52» del preregistro se leen como las semanas ISO de la tabla de §2. Las semanas ISO 53 (2009 la tiene) se incluyen.

## 4. Lo que no cambia

H-bt1, H-bt2, las reglas de decisión (≥ 5 de 7; azar 1/7), la semilla, las réplicas, los dominios 4–7 y el orden de trabajo (§7). El desempate de H-bt2 sigue el orden de la tabla: 1 gripe, 2 ébola, 3 cólera, 4–7 como antes.

## 5. Declaraciones añadidas el 2026-12-14, antes del primer push

Se añaden por indicación del Capitán. No cambian ninguna regla de esta adenda.

- **Quién pidió y quién eligió.**
  - El Capitán pidió cambiar los tres dominios de la OPS porque no se tenían los datos: las series semanales por país no se podían descargar (§1).
  - Los sustitutos (FluNet A(H1N1)pdm09, ébola de HDX/OCHA y cólera de Yemen de HDX/OMS) los eligió Claude, el asistente de IA que ejecuta el trabajo. Los eligió por **disponibilidad**: que tuvieran una serie semanal o diaria descargable, licencia y un periodo con epidemia. No vio ningún valor de esas fuentes.
  - Para elegir solo se miraron catálogos, metadatos y nombres de columna.
- **FluNet mide muestras confirmadas por laboratorio, no casos.** El conteo de positivas a A(H1N1)pdm09 depende del esfuerzo de prueba de cada país: cuántas muestras procesa, cómo cambia eso en el tiempo y la mezcla de vigilancia centinela y no centinela. Su `b(t)` mezcla la dinámica de la epidemia con la de la vigilancia.
- **Ébola y cólera son nodos subnacionales:** distritos o prefecturas en el ébola, gobernaciones en el cólera. Los otros cinco dominios tienen nodos nacionales (gripe, internet, móvil) o estatales (PIB de EE.UU. y de Brasil). La escala del nodo no es la misma en los 7 dominios, y H-bt2 compara dominios que también difieren en eso.
