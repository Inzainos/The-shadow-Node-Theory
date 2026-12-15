# Simulación de calibración del método b(t) — no es dato ni resultado

**Fecha:** 2026-12-14
**Qué es:** una simulación con series construidas, para ver cómo se comporta la maquinaria de `reconstruction_real/code/bt_prueba.py` antes de la corrida única del preregistro b(t).
**Qué no es:**
- No es dato, ni resultado de SNT, ni evidencia a favor o en contra de H-bt1 o H-bt2.
- No entra en `claims.yaml`, ni en `docs/DOMINIOS.md`, ni en los resultados de ninguna adenda.
- No lee ningún archivo de datos.

**Script:** `reconstruction_real/code/bt_calibracion_simulada.py`. Usa la semilla 20261214 y da la misma salida en dos corridas. Se corre con `python reconstruction_real/code/bt_calibracion_simulada.py`.

## 1. Comprobaciones de método

Usan una serie de 40 semanas.

| Serie construida | `d` |
|---|---|
| Ley de potencia exacta, `log y = 0.3 + 1.7·log t` | −2·10⁻¹⁴ (cero numérico) |
| Exponente local que decae, `log y = 3·log t − 0.03·t·log t` | −0.595 (negativo, como debe) |

## 2. Calibración del nulo de H-bt1 (por dominio)

**Diseño:**
- Cada escenario tiene 200 dominios simulados de 15 nodos.
- Cada nodo es `log y = 1 + 1.3·log t + e`, con `e` un AR(1) de coeficiente `φ` y ruido gaussiano. No hay decaimiento de `b`: H-bt1 es falsa por construcción.
- Para cada dominio se calcula la `p` de H-bt1 tal como la define el preregistro, con 400 réplicas de bloques en lugar de 2000.
- Un nulo bien calibrado da `p < 0.05` en ≈ 5 % de los dominios.

| Ventanas | Puntos por nodo | `φ` | `p < 0.05` | `p < 0.10` | Media de `p` |
|---|---:|---:|---:|---:|---:|
| semanal (9/4/7) | 60 | 0.5 | 6.0 % | 13.0 % | 0.516 |
| semanal (9/4/7) | 60 | 0.0 | 6.0 % | 13.5 % | 0.494 |
| anual (10/5/7) | 22 | 0.5 | 13.5 % | 18.5 % | 0.495 |
| anual (10/5/7) | 30 | 0.5 | 14.0 % | 21.0 % | 0.473 |
| anual (10/5/7) | 60 | 0.5 | 7.5 % | 12.0 % | 0.481 |
| anual (10/5/7) | 30 | 0.0 | 6.5 % | 13.0 % | 0.487 |

Con 200 dominios, el error estándar de una tasa de 5 % es ≈ 1.5 puntos.

## 3. Lectura (solo del método)

- **Series semanales de 60 puntos:** el nulo está cerca de lo nominal (6 %).
- **Series anuales cortas con autocorrelación** (22–30 puntos, `φ = 0.5`): el nulo de bloques es **liberal**. Rechaza ≈ 14 % de los dominios a nivel 0.05, casi tres veces lo nominal.
  - Con 60 puntos baja a 7.5 %; sin autocorrelación queda en 6.5 %.
  - La causa probable: con pocos puntos el bloque es corto (L = 3), los bloques móviles no conservan toda la dependencia y los residuos del ajuste completo subestiman la variabilidad de `d`.
- **Los dominios anuales de prueba tienen estos largos:**

  | Dominio | Calendario | Puntos |
  |---|---|---:|
  | PIB Brasil | 2002–2023 | 22 |
  | PIB EE.UU. | 1997–2025 | 29 |
  | Internet | 1990–2025 | hasta 36 |
  | Móvil | 1960–2024 | hasta 65 |

  Un `p < 0.05` de H-bt1 en un dominio anual corto pesa menos de lo que dice su nivel nominal.
- **Esto se declara antes de la corrida.** El método sellado no cambia; cambiarlo exige una adenda antes de la corrida. Al leer el resultado de H-bt1 (Adenda 2) se citará esta limitación junto al número de dominios con `p < 0.05`.
- **H-bt2 no depende de este nulo.** Es una permutación de etiquetas, no un bootstrap.

## 4. Nota del 2026-12-15: corregido en la Adenda 1c

- El sesgo descrito aquí se corrige con un umbral α* por dominio: [`ADENDA1C_BT_UMBRAL_CALIBRADO_2026-12-15.md`](../reconstruction_real/preregistro/ADENDA1C_BT_UMBRAL_CALIBRADO_2026-12-15.md). Donde §3 dice que el método sellado no cambia, vale la Adenda 1c.
- Con la estructura real de los dominios, el sesgo también aparece en los semanales. «Cerca de lo nominal» vale solo para 60 puntos sin huecos y φ ≤ 0.5.
