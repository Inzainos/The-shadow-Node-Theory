# Adenda 1b al preregistro b(t) — pruebas con datos reales de entrenamiento y simulación de calibración aparte

**Responde a:** la Adenda 1 (`2d4d19e`), §5.
**Fecha:** 2026-12-14. Se escribe antes del primer push, del manifiesto del release v2.9.0 y de cualquier cálculo en los dominios de prueba.
**Por qué:** el Capitán pidió tres cambios antes del push:
- que la prueba de punta a punta del script use datos reales de entrenamiento ya vistos, sin series construidas;
- que la calibración con series construidas quede solo como simulación del método, en un documento aparte;
- que se registre el SHA nuevo y el diff de lo que cambió.

## 1. El script sellado no cambió

`reconstruction_real/code/bt_prueba.py` es idéntico al de la Adenda 1, con SHA-256 **`4404600fe56a0c4c40fcf5740da504c6ce1fe8eb11e52913369fc8295aff95cb`**, y su diff contra `2d4d19e` está vacío. La prueba con datos reales corrió con el script tal como estaba.

## 2. Lo que cambió: la prueba de maquinaria

`reconstruction_real/tests/test_bt_maquinaria.py`:

| | SHA-256 | Bytes |
|---|---|---|
| Antes (Adenda 1) | `1c55a91364a37a6bf7673d1f26fb999fa9cd2e7962292f871f60ec8aa4dbccdd` | |
| Ahora | **`419cb20532c6c02d504099b5c1b35fc32d2959b9a62ede1fb361713052b2402d`** | 9 134 |

El diff contra `2d4d19e` está en `ADENDA1B_BT_diff_pruebas_2026-12-14.patch` (317 líneas, SHA-256 `e80de0f9269c5db2b42da32cd5ce6ad8e8bce87fa379db564a1c4a2abeea907f`).

**Lo que se quitó:** todas las pruebas con series construidas:
- ventanas sobre `log t`;
- `d = 0` en una ley de potencia exacta y `d < 0` con exponente que decae;
- `b_k` sobre `√t`;
- la corrida de punta a punta con tres dominios construidos.

**Lo que entra:**
- **Corrida de punta a punta con datos reales de entrenamiento** (preregistro §2, ya vistos), con los lectores sustituidos y 100 réplicas y permutaciones:

  | Dominio | Fuente | SHA-256 | Tratamiento |
  |---|---|---|---|
  | E3 | `data/owid_covid_casos_totales.csv.gz` | `21869b75…` | Acumulado diario por país, llevado a semanas ISO 2020-SE01 a 2022-SE52 con la regla de fuentes acumuladas. Fuera los agregados `OWID_…` |
  | B | `data/maddison_mpd2020.csv` | `1c0b15ae…` | PIB per cápita por país, 1950–2018 |

  Comprueba la mecánica:
  - dos corridas con resultados y tablas idénticos;
  - incluidos más excluidos igual a leídos;
  - un hub por dominio;
  - agregados fuera;
  - todo nodo incluido con ≥ 3 ventanas y `d`, `β` finitos.
- **Cuatro nodos reales** (E3 México e Italia; B México y Brasil). Comprueba:
  - el nacimiento (primera semana con incidencia > 0 y acumulado ≥ 100, sin otra antes);
  - las ventanas válidas, contadas de forma independiente;
  - `b_k` igual a la pendiente de `np.polyfit` en los puntos válidos de su ventana;
  - el centrado del nulo: el `d` del ajuste de potencia constante es 0.
- **Se quedan** solo las pruebas con vectores explícitos de pocos elementos, que no son series: la prueba de signos exacta, el desempate del centroide, los índices de bloques móviles y las celdas no numéricas.

**La prueba no guarda ni reporta ningún `d` ni veredicto de entrenamiento.** El exploratorio de entrenamiento (§5.3) sigue para la Adenda 2, declarado como visto.

`test_bt_prueba.py` no cambió: SHA-256 `4fe6301829c9074638f1d1450bc7456b5673f277b3ac473c8c825db05eed252d`.

## 3. Simulación de calibración del método (aparte)

**Archivos:**
- documento: `docs/SIMULACION_CALIBRACION_BT_2026-12-14.md`;
- script: `reconstruction_real/code/bt_calibracion_simulada.py`, SHA-256 `1789e8e534116e1292d9660bd43398988f564aa5a04a25c25e0ffef5e66bd792`, 3 174 bytes.

**Es una simulación con series construidas:**
- no es dato ni resultado;
- está fuera de `claims.yaml` y de los resultados;
- no lee ningún archivo de datos.

Sustituye a la «comprobación de calibración» de la Adenda 1 §5, que era un cálculo suelto no versionado. Los números de la Adenda 1 (6 % / 11,5 % / 0,51) venían de ese cálculo, con otra semilla; los que valen son los del documento.

**Limitación del método que se declara antes de la corrida.** El nulo de bloques de H-bt1:
- está cerca de lo nominal en series semanales de 60 puntos (6 % con `p < 0.05`);
- es **liberal** en series anuales cortas con autocorrelación: ≈ 14 % con 22–30 puntos y `φ = 0.5`, y 7.5 % con 60 puntos.

El método sellado no cambia. En la Adenda 2 esta limitación se cita junto al número de dominios anuales con `p < 0.05`.

## 4. Adenda 0

Se le añade un §5 al final, sin cambiar sus reglas:
- el Capitán pidió el cambio porque no se tenían los datos de la OPS;
- Claude eligió los sustitutos por disponibilidad, sin ver valores;
- FluNet cuenta muestras confirmadas por laboratorio, que dependen del esfuerzo de prueba de cada país;
- ébola y cólera tienen nodos subnacionales.

## 5. Lo que no cambia

El script, su SHA, las reglas de la Adenda 1, las hipótesis, las reglas de decisión, la semilla, las réplicas, los dominios y el orden de trabajo. El siguiente paso sigue siendo el release v2.9.0; la corrida única va después de confirmar el registro de Zenodo.
