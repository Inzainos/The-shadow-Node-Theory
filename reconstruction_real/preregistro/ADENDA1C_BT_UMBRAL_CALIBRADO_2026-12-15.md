# Adenda 1c al preregistro b(t) — umbral calibrado por dominio (α*) para H-bt1

**Responde a:** §4 de `PREREGISTRO_BT_2026-12-14.md` (sello `d6d5290`), condición (i) de H-bt1, y a la limitación declarada en la Adenda 1b §3.
**Fecha:** 2026-12-15. Se escribe antes del merge, del release v2.9.0 y de cualquier cálculo en los dominios de prueba.
**Valores leídos de los dominios de prueba:** ninguno. La calibración usa solo la disponibilidad (celdas vacías o llenas) y un guardia aborta si algo convierte un valor.

## 1. Motivo

La simulación de la Adenda 1b mostró que el nulo de bloques de H-bt1 es liberal en series anuales cortas con autocorrelación. H-bt1 exige 5 de 7 dominios y 4 son anuales, así que el sesgo favorecería confirmar la hipótesis. El Capitán decidió corregirlo, no solo declararlo.

Al simular con la estructura real de cada dominio, el sesgo resultó mayor y **afecta a los 7**, también a los semanales. La Adenda 1b decía que las semanales estaban cerca de lo nominal; eso vale para 60 puntos con φ ≤ 0.5, no para las series de ébola (mediana de 28 puntos) y cólera (33).

## 2. Regla nueva

- **Condición (i) de H-bt1:** `p < α*` del dominio en **≥ 5 de 7** dominios. Sustituye a `p < 0.05`.
- **Condición (ii):** la prueba de signos conjunta no cambia (`p < 0.05`).
- H-bt1 está respaldada solo si se cumplen las dos.
- H-bt2 no cambia. «Crecimiento que acelera» tampoco.

## 3. Cómo se calcula α*

- **Nodos:** los de la tabla de estructura de la Adenda 1 con ≥ 3 ventanas posibles.
- **Series:** cada una con su largo y su patrón de huecos, desde su primer periodo con dato.
- **Nulo:** ley de potencia constante más ruido AR(1), con φ ∈ {0.3, 0.5, 0.8}. La `p` no depende de `a`, `b` ni σ, porque `d` y sus réplicas son lineales en el ruido.
- **Método:** las mismas funciones que usa la corrida, con las mismas ventanas, el mismo bootstrap de bloques (2000 réplicas) y la misma `p` por dominio.
- **Simulaciones:** 2000 dominios por cada φ. Semilla 20261214, con un generador por tarea.
- **α\*:** el mayor valor de la rejilla {0.0005, 0.0010, …, 0.0500} con rechazo ≤ 5 % en el peor φ. Nunca puede superar 0.05.

## 4. Tabla de α*

| # | Dominio | Nodos | Puntos (mediana) | Rechazo a 0.05, φ = 0.3 / 0.5 / 0.8 | **α\*** | Rechazo a α\*, φ = 0.3 / 0.5 / 0.8 |
|---|---|---:|---:|---|---:|---|
| 1 | Gripe | 110 | 79.5 | 6.8 / 8.3 / 11.1 % | **0.0130** | 2.0 / 3.0 / 4.9 % |
| 2 | Ébola | 54 | 28 | 9.4 / 12.3 / 16.4 % | **0.0035** | 1.1 / 2.3 / 4.9 % |
| 3 | Cólera | 22 | 33 | 9.8 / 11.1 / 14.5 % | **0.0040** | 1.1 / 2.2 / 4.8 % |
| 4 | Internet | 201 | 31 | 9.2 / 12.1 / 18.1 % | **0.0015** | 1.0 / 1.3 / 4.6 % |
| 5 | Móvil | 210 | 53 | 8.0 / 9.6 / 14.1 % | **0.0040** | 1.4 / 2.0 / 4.9 % |
| 6 | PIB EE.UU. | 51 | 29 | 9.8 / 11.1 / 18.5 % | **0.0010** | 0.5 / 1.2 / 4.3 % |
| 7 | PIB Brasil | 27 | 22 | 11.3 / 14.1 / 18.8 % | **0.0015** | 1.3 / 1.9 / 4.7 % |

**Resolución.** Con 2000 réplicas la `p` va en pasos de 0.0005. `p < 0.0010` significa que como mucho 1 réplica de 2000 queda por debajo de la mediana observada; `p < 0.0015`, como mucho 2. En esos dominios el umbral es sensible al azar del bootstrap. Las réplicas y la semilla no cambian.

## 5. Potencia, declarada antes de la corrida

Alternativa simulada: el exponente local baja linealmente de 1.0 a 0.5 entre el primer y el último dato, con ruido AR(1) de φ = 0.5 y desviación σ en log. Son 200 dominios simulados por celda. Cada celda da la potencia con α\* y, entre paréntesis, con 0.05.

| Dominio | σ = 0.05 | σ = 0.1 | σ = 0.2 | σ = 0.4 |
|---|---|---|---|---|
| Gripe | 100 % (100) | 100 % (100) | 94 % (100) | 40 % (60) |
| Ébola | 100 % (100) | 100 % (100) | 64 % (84) | 15 % (45) |
| Cólera | 94 % (99) | 55 % (86) | 18 % (45) | 5 % (22) |
| Internet | 100 % (100) | 100 % (100) | 98 % (100) | 56 % (85) |
| Móvil | 100 % (100) | 100 % (100) | 74 % (94) | 25 % (51) |
| PIB EE.UU. | 100 % (100) | 99 % (100) | 49 % (86) | 11 % (53) |
| PIB Brasil | 100 % (100) | 96 % (100) | 43 % (79) | 17 % (48) |
| **≥ 5 de 7** (dominios independientes) | 100 % (100) | 100 % (100) | **46 % (94)** | **0.5 % (24)** |

- **Con ruido bajo (σ ≤ 0.1) la regla conserva la potencia**, salvo en cólera.
- **Con σ = 0.2 la potencia es baja** en cólera, PIB de Brasil y PIB de EE.UU., y la regla conjunta cae a 46 %.
- **Con σ = 0.4 es muy baja en casi todos** y la regla conjunta casi no puede cumplirse.
- El ruido real no se conoce, porque exige leer valores.
- **Lectura obligada en la Adenda 2:** si H-bt1 no queda respaldada, no se lee como evidencia de que `b` sea constante. Se reportará la desviación de los residuos por dominio junto a esta tabla.

## 6. Límites de la calibración

- **Nacimiento más tardío que el primer dato.** El nacimiento real exige valores (acumulado ≥ 100, o primer valor > 0), así que las series reales pueden ser más cortas que las simuladas. Se midió quitando el primer 25 % o 50 % del tramo con datos en los dominios 1–5, con φ = 0.8:

  | Dominio | Rechazo a α\*, sin el primer 25 % | sin el primer 50 % |
  |---|---:|---:|
  | Gripe | 6.4 % | 9.0 % |
  | Ébola | 7.2 % | 8.3 % |
  | Cólera | 3.1 % | ningún nodo llega a 3 ventanas |
  | Internet | 5.5 % | ningún nodo llega a 3 ventanas |
  | Móvil | 4.0 % | 6.0 % |

  Si el nacimiento es tardío, el control del 5 % no es exacto y el rechazo puede llegar a ≈ 9 %. Es menos que el 12–21 % que daría el umbral 0.05 en esos mismos recortes. α\* no se ajusta por esto.
- **Solo AR(1) con φ ≤ 0.8.** Con más persistencia, o con nodos correlacionados entre sí (una crisis o una ola común), el rechazo puede ser mayor. La simulación trata los nodos como independientes.
- **La prueba de signos** también supone nodos independientes; esta adenda no la calibra.
- **Error de simulación:** ≈ 0.5 puntos en una tasa de 5 % con 2000 dominios.

## 7. Scripts y salidas

| Archivo | SHA-256 | Bytes |
|---|---|---:|
| `reconstruction_real/code/bt_prueba.py` (**nuevo sello**) | `4aa229417874002e639673a6cb9ab835ee5af7d2a8962e76f740345cdb52f0e2` | 35 908 |
| `reconstruction_real/code/bt_calibracion_alfa.py` | `4e4c74fb48c32c2cf0a94013893ba2d43107d8a84859142bbeeaff53ddf45347` | 10 584 |
| `ADENDA1C_BT_diff_script_2026-12-15.patch` | `6742b424d8d721101118a0d8b2affd6b5df8bc3dc99c638b972205eeace8e61c` | |

El SHA anterior de `bt_prueba.py` era `4404600fe56a0c4c40fcf5740da504c6ce1fe8eb11e52913369fc8295aff95cb`.

**Qué cambia en `bt_prueba.py`:**
- `ALFA_DOMINIO`, con la tabla de §4, y su uso en la condición (i). El α\* de cada dominio sale en `resumen_dominios.csv` y `resultado.json`.
- Tres funciones que antes eran código suelto (`d_y_nulo`, `p_dominio`, `disponibilidad`), para que la calibración use el mismo cálculo que la corrida. La aritmética y el orden de los sorteos no cambian.

**Comprobado:** con los datos reales de entrenamiento (E3 y B), el script anterior y el nuevo dan `por_nodo.csv` y `por_ventana.csv` idénticos byte a byte; en `resultado.json` solo difieren el umbral y el texto de la regla. El modo `estructura` da la misma tabla que en la Adenda 1.

**Salidas**, en `reconstruction_real/data/bt/calibracion_alfa/`:
- `alfa_estrella.json`, `rechazo_nulo.csv`, `potencia.csv`, `sensibilidad_nacimiento.csv` y `calibracion_log.txt`.
- La calibración se corrió completa dos veces. El nulo y los α\* salieron idénticos byte a byte.
- Entre las dos corridas se corrigió el script: la alternativa de potencia usaba el largo del calendario y no el del tramo con datos, lo que subestimaba la potencia en ébola y cólera. También se añadió la sensibilidad de §6. Nada de eso interviene en α\*. Los números de esta adenda son los de la segunda corrida.

**Pruebas:** `test_bt_prueba.py` comprueba ahora que los α\* del script son los de `alfa_estrella.json`, que ninguno supera 0.05 y que la calibración aborta si intenta leer un valor. `test_bt_maquinaria.py` solo añade un umbral para sus dos dominios de entrenamiento.

Es calibración del método, como la de `docs/SIMULACION_CALIBRACION_BT_2026-12-14.md`: no es dato ni resultado y está fuera de `claims.yaml`.

## 8. Lo que no cambia

Las hipótesis, los dominios, las ventanas, `d`, el bootstrap, las réplicas, la semilla, la regla de 5 de 7, la prueba de signos, H-bt2 y el orden de trabajo. La corrida única va después de confirmar el registro de Zenodo.
