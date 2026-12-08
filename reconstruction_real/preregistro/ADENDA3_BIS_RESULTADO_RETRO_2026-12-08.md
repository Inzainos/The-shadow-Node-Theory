# Adenda 3 — Resultado de H3-BIS, perfil retro (2026-12-08)

Registro del resultado de correr `probar --perfil retro` **una sola vez**, tal como lo ordenó la adenda 2. No cambia hipótesis, estadístico, líneas base, criterio ni script.

## 1. Qué se corrió y con qué

- Correspondió a Muse la corrida (2026-12-08, 03:08 hora local, según su log), con el script de `main` (SHA-256 `653ccf322b0dcac66f738915ce343a47b181356f87001c5034d371b21bf74a65` en el repo; **el log no registra el SHA del script usado**, de modo que ese dato es el esperado y no una verificación de la corrida).
- Matriz verificada por el propio script: `bd8b7206519bd78df51ef62bbfb6cf849b96a8c9c68718b8463a3587afc629e3`. b congelados: `76fe604d…397cd8` (aparece en el JSON).
- Lectura (del log): 680 583 filas; 371 367 no-claims; 232 580 no-Q4; 147 agregados; 0 vacías; 0 autorreferencia; 4 515 break; 76 489 usadas (71 974 en la sensibilidad sin filas break).
- Archivos entregados sin edición, en `reconstruction_real/data/bis_finanzas/`:

| Archivo | SHA-256 |
|---|---|
| `resultado_retro_2026-12-08_resultado.json` | `ba714d9c7e53cd3f92870504f2768fc3fe8e96d54d7eaa3f1ce9312800a9dcaa` |
| `resultado_retro_2026-12-08_log.txt` | `75216ef704d74826c38cb0628157eca7b2e07f00e3379b8b6012b4bce86b4f19` |
| `…_detalle_primaria.csv` | `5bb4e218e37ac589495c2bd7a8cd10aa8b9649a250127fa71458cf27bbe40751` |
| `…_detalle_sin_top5.csv` | `24f90511a6fdb18437c1ef3577de0269c73667a2b0f84525024f624cc041305e` |
| `…_detalle_declarantes_constantes.csv` | `776485eeb1d01b70f432e3483b3414a224d1b365461a9a8aae6c53c71635c77b` |
| `…_detalle_sin_filas_break.csv` | `8b8cf91e19a9fc6b806aa492a85a3f5c28d7c4647d6b3bc15b718df53c8e2cbb` |

## 2. Resultado

**Veredicto de la población primaria: no concluyente.**

| Población | n | Sube/Baja | Exactitud | Base (i) mayoría | Base (ii) persistencia | IC95 exactitud | p AR(1) | Veredicto |
|---|---|---|---|---|---|---|---|---|
| Primaria | 206 | 69/137 | 0.442 | 0.665 | 0.515 | 0.374–0.510 | 0.015 | no concluyente |
| Sin top5 | 201 | 65/136 | 0.443 | 0.677 | 0.517 | 0.373–0.512 | 0.020 | no concluyente |
| Declarantes constantes | 205 | 66/139 | 0.463 | 0.678 | 0.546 | 0.395–0.532 | 0.0065 | no concluyente |
| Sin filas break | 206 | 63/143 | 0.442 | 0.694 | 0.515 | 0.374–0.510 | 0.0075 | no concluyente |

Primaria, además: exactitud balanceada 0.472; ponderada por X_base 0.437; IC95 de la diferencia contra (i) −0.325 a −0.121; contra (ii) −0.160 a +0.015; nulo AR(1) con acierto medio 0.373.

La exactitud se recalculó desde los CSV de detalle (signo de b contra obs) y coincide con el JSON en las cuatro poblaciones.

## 3. Lectura (sin suavizar)

1. **Fallo:** el signo de b no supera ninguna línea base. Frente a la mayoría («baja» siempre) pierde por unos 22 puntos y el IC95 de la diferencia está entero bajo cero en las cuatro poblaciones. Frente a la persistencia, el IC95 de la diferencia incluye el cero en la primaria.
2. **Por qué «no concluyente» y no «falsa»:** el criterio preregistrado da «falsa» solo si el IC95 de la exactitud contiene la mejor línea base. Aquí el IC queda por debajo de ella, y no la contiene. La regla no distingue «indistinguible de la línea base» de «claramente peor»; se registra el veredicto que da la regla y, junto a él, los números.
3. **Único dato a favor:** p AR(1) < 0.05 en las cuatro poblaciones (la exactitud 0.442 supera la media 0.373 del nulo). No satisface «sostiene», que exige superar también las líneas base.
4. **Inconsistencia menor, sin explicar:** en `sin_filas_break` el nulo AR(1) reporta n = 205 y exactitud observada 0.439, mientras la población tiene n = 206 y exactitud 0.442. No cambia ningún veredicto; queda para revisar con Muse (posible exclusión de una contraparte en el nulo por falta de serie en esa población).
5. En `declarantes_constantes` se excluyó KGZ (sin R en 2019 o 2025), como figura en el detalle.

## 4. Qué no se afirma

- Este resultado es solo del perfil **retro** (ajuste 2000–2019, prueba 2025). No dice nada de la replicación prospectiva H3-BIS-P, que necesita su propia adenda antes de descargar 2026-Q4.
- No se prueba que la ley de potencias de R sea falsa en general; se muestra que el signo de b ajustado en 2000–2019 no predice la dirección de ΔR 2019→2025 mejor que las líneas base en esta matriz.
- Los países de la población ya habían sido vistos en agregado (bis-resumen.md); la prueba se corrió sobre datos de 2020–2025 que no se habían abierto a nivel de pareja, conforme a la adenda 2.
