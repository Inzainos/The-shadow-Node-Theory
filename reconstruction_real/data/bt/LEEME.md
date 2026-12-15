# bt — insumos del preregistro b(t) («b como variable de estado»)

- **Preregistro:** [`PREREGISTRO_BT_2026-12-14.md`](../../preregistro/PREREGISTRO_BT_2026-12-14.md).
- **Adenda 0:** [`ADENDA0_BT_DOMINIOS_EPIDEMICOS_2026-12-14.md`](../../preregistro/ADENDA0_BT_DOMINIOS_EPIDEMICOS_2026-12-14.md), que sustituye los dominios epidémicos.
- **Adenda 1:** [`ADENDA1_BT_ESTRUCTURA_Y_SCRIPT_2026-12-14.md`](../../preregistro/ADENDA1_BT_ESTRUCTURA_Y_SCRIPT_2026-12-14.md), con la estructura, las licencias y el SHA del script.
- **Adenda 1b:** [`ADENDA1B_BT_PRUEBAS_Y_CALIBRACION_2026-12-14.md`](../../preregistro/ADENDA1B_BT_PRUEBAS_Y_CALIBRACION_2026-12-14.md), con las pruebas sobre datos reales de entrenamiento y la simulación de calibración aparte.
- **Adenda 1c:** [`ADENDA1C_BT_UMBRAL_CALIBRADO_2026-12-15.md`](../../preregistro/ADENDA1C_BT_UMBRAL_CALIBRADO_2026-12-15.md), con el umbral α* por dominio de H-bt1.
- **Adenda 2:** [`ADENDA2_BT_RESULTADO_2026-12-15.md`](../../preregistro/ADENDA2_BT_RESULTADO_2026-12-15.md), con el resultado.
- **Script:** `reconstruction_real/code/bt_prueba.py`.

## Contenido

- `fuentes/`: un archivo por fuente, con el SHA-256 en `bt_prueba.ENTRADAS` y en la Adenda 1 §1.
  - Ébola (HDX/OCHA ROWCA, CC0).
  - Cólera Yemen (HDX/OMS, CC BY-IGO).
  - Banco Mundial/UIT (CC BY-4.0).
  - BEA (dominio público).
  - IBGE (datos abiertos, con cita).
- `fuentes/flunet/` **no se versiona**. Los términos de datos de la OMS limitan la redistribución, así que solo se registran el SHA y la consulta (`bt_prueba.SOLO_SHA`; Adenda 1 §2). Para la corrida hay que descargarlo con esa consulta; si el SHA no coincide, el script se detiene.
- `estructura/`: salida del modo `estructura`, que solo registra disponibilidad (`valores_leidos: 0`), y su log con el SHA del script.
- `calibracion_alfa/`: salida de `bt_calibracion_alfa.py` (α*, rechazo del nulo, potencia y sensibilidad). Es calibración del método con series simuladas sobre la disponibilidad real; no es dato ni resultado.
- `corrida/`: salida de la corrida única (DOI 10.5281/zenodo.25228211).
- `exploratorio/`: salida de `bt_exploratorio.py`, posterior a la corrida. No cambia los veredictos.
