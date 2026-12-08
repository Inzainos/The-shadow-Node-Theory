# Preregistro — dominio Finanzas, estadísticas bancarias del BIS (flujos entre países)

**Fecha:** 2026-12-07 · **Autor de la decisión:** el autor (eligió «deriva» como hipótesis) · **Sellado:** el commit git que fija este texto. Después, solo adendas (append-only). El sellado externo (Zenodo) queda pendiente. **Borrador de redacción de Claude; el autor lo sella al fusionar. Las elecciones de diseño marcadas «(elección)» se pueden cambiar antes de fusionar, no después.**

## 1. Qué datos ya se vieron

- **Banco Mundial (WDI + GFDD), 1960–2024:** todo visto en `docs/ueno-2026-11-07/finanzas-mundo-snt.md` (R-análogo sobre morosidad, 143 países). **No se usa aquí.** Este preregistro es sobre el BIS.
- **BIS, solo a nivel agregado** (de `bis-resumen.md`, SHA-256 `e401fb89076723edf2412022080954aad44ee67a7381c7b47bfa75546e159a14`): claims transfronterizos totales LBS (2000-Q1 USD 9,99 billones; 2010-Q1 29,19; 2020-Q1 34,65; 2024-Q4 40,79; 2026-Q2 49,47); top acreedores 2024-Q4 (GBR 5,60; FRA 5,04; JPN 4,67; DEU 3,85; USA 3,58); top deudores 2024-Q4 (USA 7,65; GBR 6,26; FRA 2,31; CYM 2,01; DEU 1,92); ratio mediana 0,987 (n = 2 841 pares); 17 declarantes sin detalle bilateral en LBS.
- **Sin ver:** el valor de cada par declarante–contraparte por trimestre, y por tanto la serie de cada contraparte. Nadie ha calculado R, b ni bandas sobre el BIS.
- **Fuga parcial, declarada:** los niveles 2024-Q4 de los cinco mayores deudores y los totales de cuatro trimestres informan, de lejos, el sentido del cambio de unas pocas contrapartes grandes. El contraste usa todas las contrapartes elegibles; los resultados se reportan también sin esas cinco (§3, sensibilidad).

## 2. Datos y verificación

- Fuente: BIS Data Portal, bulk oficial publicado el 29 oct 2026; limpiado por `finanzas/bis/limpiar_bis.py` (SHA-256 `8fb0acaa3856301d9e0c975ee2ea10dcc0927542e0a87b38736400824e873bae`). Archivos de entrada: `bis-lbs-transfronterizo.csv` (matriz declarante × contraparte) y, para la sensibilidad, `bis-lbs-por-pais.csv`. Sus SHA-256 están en `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`. Los datos no están en el repo (Drive restringido).
- Licencia del BIS: pendiente de revisión por indicador (el informe de licencias la deja como conflicto sin resolver). Uso interno, sin redistribución de datos crudos.
- Cada script comprueba el SHA-256 de cada entrada contra el manifiesto y aborta si no coincide; guarda los hashes junto a cada resultado y escribe log (hora, archivo, filas leídas, filas descartadas y por qué).
- Unidad: **país o jurisdicción contraparte**; cero personas y cero bancos individuales (el BIS no publica por banco).
- **Orden de trabajo:** (1) se sella este texto; (2) una **adenda 1** fija el mapeo de columnas y la lista de contrapartes excluidas mirando solo la **estructura** del archivo (nombres de columnas, códigos y etiquetas), sin calcular R ni b, y registra el SHA-256 del script de análisis; (3) solo entonces se corre el script, una vez. Si el script se cambia después de ver resultados, el cambio es una adenda y el resultado anterior se reporta igual.

## 3. Hipótesis confirmatoria única — H3-BIS

**Enunciado.** El signo de b del ajuste R(t) = a·t^b, congelado con la serie anual 2000–2019, predice la dirección del cambio de R entre 2019 y 2025.

**Construcción de R (elección).**
- X_c(t): claims transfronterizos (LBS, todos los sectores, USD millones) sobre la contraparte c, sumados sobre todos los declarantes distintos de c, con el stock del cuarto trimestre de cada año (evita estacionalidad).
- T(t): suma de X_c sobre todas las contrapartes que son un solo país o jurisdicción (se excluyen agregados regionales, organizaciones internacionales y «no asignado»; la lista concreta se fija en la adenda 1 por estructura).
- **R_c(t) = X_c(t) / (T(t) − X_c(t))**, misma forma parte/resto que Estado y Finanzas-mundo. Celdas suprimidas o vacías quedan vacías: no se interpola ni se imputa.
- Ajuste log-log R = a·t^b por mínimos cuadrados, t = año − 1999 (2000 → t = 1), solo valores > 0, **n ≥ 10 años** con dato en 2000–2019 para tener b.

**Congelamiento.** Los b por contraparte se calculan una sola vez con 2000–2019 y se guardan en un CSV con su SHA-256 en la adenda 1, **antes de calcular cualquier valor de 2020–2025**. Si el CSV no se registra antes, H3-BIS no es confirmatoria.

**Resultado por contraparte.** Dirección observada = signo de (R₂₀₂₅ − R₂₀₁₉). Entran las contrapartes con b congelado y R > 0 en 2019 y 2025; las excluidas se listan con su motivo.

**Estadístico.** Tasa de acierto del signo de b y acierto balanceado (promedio por clase), porque la clase mayoritaria puede dominar.

**Líneas base obligatorias.**
- (i) Clase mayoritaria de la dirección observada en esa población.
- (ii) Persistencia: se repite la dirección de (R₂₀₁₉ − R₂₀₁₃) (seis años previos, misma longitud).
- (iii) Nulo AR(1) sobre log₁₀ R: parámetros ajustados con 2000–2019, seis pasos simulados hasta 2025, φ acotado a [0; 0,995], 2 000 réplicas, semilla 20261208, p = P(acierto nulo ≥ acierto observado). Mismo procedimiento que `estado_h3_prueba.py` (SHA-256 `nulo_ar1` en esa versión del repo), con el paso de 2025→2026 sustituido por 2019→2025.
- IC95 por bootstrap sobre contrapartes (10 000 réplicas), no sobre observaciones.

**Criterio.** Se **sostiene** si el límite inferior del IC95 de la tasa de acierto de b supera la mejor de las líneas base (i) y (ii) y p(AR1) < 0,05. Se **falsa** si el IC95 incluye la mejor línea base. Si no, es **no concluyente**. Un acierto sobre el 50 % que no supere las bases no cuenta a favor de la teoría. No se ajusta ningún umbral después de ver datos.

**Sensibilidades declaradas (se reportan, no deciden).**
- Sin las cinco contrapartes de §1 (USA, GBR, FRA, CYM, DEU).
- Solo con declarantes presentes en todos los años 2000–2025 (la lista de declarantes del BIS cambia en el tiempo; esto la mantiene constante). El criterio de «presente» se fija en la adenda 1 por estructura.
- Valor ponderado: acierto ponderado por X_c(2019).

**Salvedades que viajan con el resultado.** R está autocorrelacionada; la ventana 2000–2019 contiene la crisis de 2008, y 2020–2025 contiene la pandemia y el aumento de tasas: un cambio de régimen entre ventanas reduce el acierto de cualquier signo congelado, no solo el de b. Las celdas suprimidas (~15 % en LBS) y los declarantes que entran o salen pueden mover X_c sin que cambie la economía real. Los b ≥ 1 son banda descriptiva, no prueba de superlinealidad.

## 4. Réplica prospectiva — H3-BIS-P

- **Qué se congela:** los b ajustados con 2000–2025 (stock del 4.º trimestre de cada año). El CSV con su SHA-256 se registra por adenda **antes** de descargar el 2026-Q4.
- **Qué se predice:** el signo de (R₂₀₂₆ − R₂₀₂₅), con el stock de 2026-Q4.
- **Cuándo:** después de que el BIS publique 2026-Q4 (esperado en 2027); se registra la fecha de corte y el SHA-256 del archivo. Si no está disponible el 2027-06-30, adenda.
- **Mismas líneas base, mismo criterio que §3.**
- Los trimestres 2026-Q1 y 2026-Q2 ya están en el archivo (solo se vieron como total); no se usan como contraste.

## 5. Exploratorio (declarado, sin valor de contraste)

- Concentración por cuota de claims (índice de Herfindahl y cuota de los cinco mayores por año).
- Matriz declarante × contraparte par por par; acreedor vs deudor; consolidado (CBS) vs locacional (LBS); sector.
- Hindcast de H3-BIS con otras ventanas (por ejemplo, 2000–2014 contra 2014–2025).
- Cualquier hallazgo nuevo aquí es una hipótesis para un preregistro posterior, no un resultado.

## 6. Fuera de alcance

Luz, hub distribuidor, sombra por fórmula (retirada), puente, disonancia, fractura, breach, switchover y semáforo del autor: sin operacionalización (glosario §4–§5, §8; D-03 y D-04 pendientes). No entran como evidencia. El hub por cuota de claims queda como exploración de concentración, no como definición de hub del marco.

## 7. Lo que se reporta pase lo que pase

H3-BIS con n, exclusiones, IC95 y las tres líneas base; los fallos con la misma prominencia que los aciertos; los hashes de entrada; el log. Si H3-BIS no supera las bases, el estudio lo dice en el resumen.

## 8. Qué cambia después de sellar

Nada de §3 y §4 (hipótesis, estadístico, líneas base, criterio). Todo cambio = adenda con fecha y motivo, sin tocar el texto original.
