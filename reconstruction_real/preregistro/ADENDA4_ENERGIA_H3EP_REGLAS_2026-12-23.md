# Adenda 4 al preregistro del dominio Energía — reglas de H3-E-P

**Fecha:** 2026-12-23 · **Completa:** §4 de `PREREGISTRO_ENERGIA_2026-12-14.md`, §3 de la adenda 0 y §6 de la adenda 3. Append-only. Se escribe **antes de calcular los b de 2000–2025**; hasta aquí solo se contaron celdas. **Requiere el visto bueno del autor antes de sellarse.**

## 1. Por qué hace falta

1. La adenda 3 pide archivar los b «antes de que OWID o Ember publiquen los datos de 2026». Ember ya publica datos **mensuales** de 2026 ([Electricity Data Explorer](https://ember-energy.org/data/electricity-data-explorer/), actualizado el 2026-12-21).
2. [OWID](https://ourworldindata.org/datasets/energy/owid-energy) anuncia su próxima actualización para el 2027-09-10, después de la fecha límite del contraste (2027-06-30).
3. De los 193 países del panel 2000–2024, solo **89** tienen celda de 2025 en el archivo versionado (descargado el 2026-11-07, posterior a la actualización de OWID del 2026-09-10).

## 2. Qué se precisa

- **«Datos de 2026»** significa el **valor anual de 2026** por país. Es lo que mide el contraste y todavía no existe.
- **Lo ya publicado, declarado:** los meses de 2026 que Ember publica por país permitirían anticipar parte de las direcciones. Al preparar esta adenda no se abrió ni se descargó ningún dato mensual por país. Sí se vieron titulares agregados en una búsqueda web (peso de la solar en el mundo y en la UE en la primera mitad de 2026). Desde hoy y hasta el contraste no se consultan datos de 2026 por país.
- **No se espera más cobertura de 2025.** El panel del contraste sale de los 89 países (Paraguay incluido).

## 3. Reglas

- **Panel y b:** P₂₅ = países con celda en todos los años 2000–2025. R_c(t) = X_c(t) / (T(t) − X_c(t)) sobre P₂₅; ajuste log-log 2000–2025, t = año − 1999. Es un R-análogo con otro denominador que el de H3-E, así que estos b no se comparan uno a uno con aquellos.
- **Predicción:** b > 0, R sube de 2025 a 2026; b < 0, R baja.
- **Archivo del contraste, en este orden:**
  1. OWID, si al 2027-06-30 ya trae el año 2026.
  2. Si no, Ember, *Yearly Electricity Data* (CC BY 4.0), generación total por país. Antes de leer valores, una adenda registra su SHA-256 y la conversión al formato de `energia_h3ep.py`.
  3. Si ninguno llega al mínimo de cobertura, el contraste pasa al **2027-10-31** con el archivo de OWID de septiembre.
- **Mismo archivo para todo:** R₂₀₂₄, R₂₀₂₅ y R₂₀₂₆ salen del archivo del contraste, no del versionado hoy, para que una revisión de datos no se confunda con un cambio de dirección. Los b no se recalculan.
- **Países que falten:** el panel del contraste son los de P₂₅ con celda en todos los años 2000–2026 y el denominador se calcula sobre ellos. Se listan los perdidos. **Mínimo: 60 países.** Con menos no se corre.
- **Sin cambios:** líneas base (mayoría; persistencia R₂₀₂₅ − R₂₀₂₄), nulo AR(1) de un paso, IC95, semilla 20261210 y criterio, con la etiqueta «no concluyente — por debajo de la línea base».
- **Sensibilidades (no deciden):** sin Paraguay, sin los cinco mayores generadores de 2025 y ponderada por X_c(2025).
- **Una sola corrida.**

## 4. Qué puede decir con 89 países

Con una tasa de acierto cercana al 60 %, el IC95 mide unos ±10 puntos (±7 con 193). Para «sostenerse», el signo de b tendría que superar a la mejor línea base por unos 10 puntos. Un resultado «falsa» puede deberse a falta de potencia, y así se reportará. Los 89 países no son una muestra al azar: son los que reportan pronto.

## 5. Script y estructura

- `reconstruction_real/code/energia_h3ep.py`, **SHA-256 `f750cda714750988ad4114f0aa395d4eba2e72db4b333567c0ae6355ed1a6ae6`**. Reutiliza `energia_h3e_prueba.py` sin modificarlo.
- Panel: `reconstruction_real/data/energia/h3ep/estructura_2026-12-23_panel.csv`, **SHA-256 `97d94c7a9bfeeed844ef367cb5a9ce872b789f3c3dfced8e522f5c00e0116c6d`** (`valores_leidos=0` en el log).
- Pruebas sobre el archivo real: `reconstruction_real/tests/test_energia_h3ep.py`.

## 6. Orden de trabajo

1. Este commit: reglas, script y estructura.
2. Adenda 5: b congelados y su SHA-256.
3. Ensayo exploratorio un año atrás (b con 2000–2024, dirección 2024→2025), después del congelamiento. Comprueba la maquinaria y no cambia ninguna regla.
4. Release en Zenodo que contenga las adendas 4 y 5, **antes** de abrir cualquier archivo con el año 2026. Ese DOI es el sello externo.
5. Contraste, una sola vez.
