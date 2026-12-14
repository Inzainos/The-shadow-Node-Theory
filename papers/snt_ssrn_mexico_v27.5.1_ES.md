# Shadow Node Theory – Actualización Finanzas Públicas México v2.7.5.1

## Resumen
Actualización de SNT v2.7.5.1 con corpus INEGI EFIPEM 1989-2025. Primera capa R(t)=Nacional/Estado sigue R(t)=a·t^b. Media b = -0.049, mediana -0.074, 43/62 casos convergencia, 19/62 satelización leve, cero superlineal b≥1. No se identifican colapsos ACO calificables a nivel agregado.

## 1. Datos
EFIPEM estatal anual 1989-2025, Ingresos y Egresos totales por entidad.

## 2. Resultados primera capa
62 ajustes. Sin b≥1. Distribución consistente con convergencia relativa.

## 3. ACO-A
Sin extinción funcional + absorción identificable a nivel Nacional/Estado.

## 4. Conclusión
Los datos fiscales mexicanos refuerzan la narrativa descriptiva de satelización débil y convergencia relativa. No hay evidencia de superlinealidad.

## Referencias
SNT v2.7.5.1, papers/marco_teorico.md v34, reconstruction_real/claims.yaml.

---

## Nota de reproducción (2026-12-14, añadida sin reescribir el texto de arriba)

Las cifras de este texto (62 ajustes, media b = −0.049, mediana −0.074, 43/62 y 19/62, cero con b ≥ 1) se reproducen exactamente desde el crudo de INEGI versionado, con el script reconstruido `reconstruction_real/code/efipem_ajuste.py` ([`reconstruction_real/data/efipem/LEEME.md`](../reconstruction_real/data/efipem/LEEME.md)). La reproducción encontró tres salvedades que el texto no declara:

1. **Doble conteo:** la receta suma todos los niveles de desglose de INEGI (Tema, Capítulo, Concepto, Partida), así que cuenta cada peso varias veces.
2. **No son 62 casos independientes:** en el nivel «Tema», el total de ingresos es igual al de egresos en los 1 147 entidad-años, así que Ingresos y Egresos dan la misma serie por estado. La cifra de cabecera vigente es de **31 estados (sin la Ciudad de México): 23 convergencia leve / 8 satelización leve / 0 superlineal**. Con el control de autocorrelación del corpus son significativos entre 20 y 26 de 31 (cota AR(1)) y 24 de 31 con Newey-West.
3. **Nota de cuota:** R = total / estado incluye al propio estado en el total (R = 1 / cuota del estado) y excluye a la Ciudad de México.

Las cifras de 62 quedan como reproducción de lo publicado. Ver el `README.md` y el `CHANGELOG.md` (2.8.0).
