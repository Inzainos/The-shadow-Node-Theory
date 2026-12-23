# Qué mide `b` en un par: el dominio B

**Fecha:** 2026-12-23 · **Script:** `reconstruction_real/code/aditividad_dominio_b.py` · **Salida:** `reconstruction_real/data/aditividad_dominio_b.csv` · **Prueba:** `test_aditividad_dominio_b.py`

## La identidad

`log R = log hub − log nodo`. La pendiente de mínimos cuadrados es lineal, así que si las dos series usan los mismos años:

> `b(par) = pendiente(hub) − pendiente(nodo)`

No es un resultado empírico, es álgebra. En los 446 pares de B se cumple con una diferencia máxima de 2×10⁻¹⁵.

## Qué implica en B

- Los 446 pares salen de **103 países**. Un solo número por país reproduce el **98.0 %** de la variación de los 446 `b` (93 parámetros independientes). El 2 % restante viene de que los pares usan ventanas distintas.
- **`b` no contiene información de la relación entre hub y nodo.** Dice que uno creció más rápido que el otro. Daría lo mismo para dos países que nunca se han tocado.
- Los 446 casos no son 446 observaciones. Cualquier prueba que los trate así exagera su `n`.
- La evidencia de relación hay que buscarla en otra parte. En B, la cointegración detectada es 12.3 %, apenas por encima del tamaño de la prueba.

## Qué no cambia

- Los `b` publicados siguen siendo correctos y reproducibles como descriptores.
- La prueba de decretos en ciudades (8 de 8) compara ciudades favorecidas con controles frente al mismo incumbente. Mide que crecieron más rápido, y eso se sostiene.
- Explica resultados previos: por qué el hub comercial no se distingue de un país cualquiera con la misma brecha (d mediana −0.014, p = 0.78).

## Alcance

La identidad vale para cualquier dominio donde `R` sea hub entre nodo y ambos se ajusten en los mismos años. No vale para los R-análogos (cuota contra el resto), donde el denominador es una suma. Aquí solo se midió en B.

## Consecuencia para las pruebas que vienen

Una variable propia del par, como la fricción bilateral, no puede explicar `b` una vez descontado cuánto creció cada país. Para probar una relación hace falta un diseño que compare nodos del mismo hub, o una medida que sí dependa del par.
