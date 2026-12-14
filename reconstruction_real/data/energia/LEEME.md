# Datos del dominio Energía

| Archivo | Bytes | SHA-256 | Licencia |
|---|---|---|---|
| `owid_energy.csv` | 9081888 | `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` | CC BY 4.0 (compilación de Our World in Data) |

- **Fuente:** Our World in Data, *Energy dataset*, `https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv`, descargado el 2026-11-07 (procedencia original en [`PROCEDENCIA-owid-energy.md`](PROCEDENCIA-owid-energy.md), copiada sin edición).
- **Cita:** Our World in Data (2026), *Energy dataset*, a partir de Energy Institute — Statistical Review of World Energy (2026), Ember — Yearly Electricity Data (2026), U.S. EIA y Maddison Project Database. Se usa y se redistribuye solo la compilación de OWID (CC BY 4.0); las series crudas de los proveedores subyacentes no se republican (D-LIC-3, decisión del 2026-12-14).
- **Cómo llegó al repo:** copia byte a byte del archivo dentro de `snt-datasets-energia-2026-12-04.zip` (Drive, carpeta `datasets-dominios-nuevos-2026-12-04`; SHA-256 del zip `6a4908b9…7082`, coincide con su LEEME). Versionado el 2026-12-14, **antes** del sellado del preregistro de Energía, sin leer ningún valor.
- **Uso:** entrada única de H3-E (`reconstruction_real/preregistro/PREREGISTRO_ENERGIA_2026-12-14.md`). El script de análisis verifica este SHA-256 antes de leer y aborta si no coincide. `.gitattributes` marca el CSV como `-text` para que git no altere sus bytes.
- **Lo ya visto (declarado en el preregistro, §1):** solo la fila Paraguay 2025 y las dimensiones del archivo.
