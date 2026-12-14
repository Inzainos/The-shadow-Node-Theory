# Manifiesto de evidencia — Energía (cierre de huecos 2026-12-10)

Archivos de evidencia del ítem 4 (Energía / OLADE) con bytes y SHA-256 **recomputados en local el 2026-12-10**
desde los archivos en `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/energia/`
(salvo OWID y el PDF de metadatos, que viven en `datasets-nuevos-dominios/energia/`).
Los PDFs no se suben al repo (binarios); este manifiesto es el respaldo de sus hashes, que antes solo
aparecían en el borrador de preregistro de Energía. Detalle y contexto en `item4-energia-olade.md`.

| Archivo | Bytes | SHA-256 | Origen |
|---|---|---|---|
| `ANDE-Compilacion-Estadistica-2005-2025.pdf` | 23,624,696 | `3b3b68e7513f441c88ce248bbc03ebce9a1dc84af7ef98c0cb0cf3f343bb5f41` | Listado ANDE https://www.ande.gov.py/contables.php?cat=3, obtenido por navegación en vivo el 2026-12-10 04:05; URL directa del archivo no registrada |
| `ANDE-Resumen-Estadistico-2021-2025.pdf` | 7,325,666 | `427cc98ccb564a226ec3f76ac96df352026709f4e1098e3c649599ba5ea65ffb` | Listado ANDE https://www.ande.gov.py/contables.php?cat=3, obtenido por navegación en vivo el 2026-12-10 04:05; URL directa del archivo no registrada |
| `ande-compilacion-estadistica-2001-2021.pdf` | 2,409,672 | `e8f628128bf233558656b1c32aa78e7a823a81e2134cef322cae62bc3bdf2bff` | https://www.ande.gov.py/finanzas/2.%20COMPILACION%20ESTADISTICA%202001-2021/ANDE%20-%20Compilacion%20Estadistica%202001-2021.pdf |
| `eby-yacyreta-energias-mensuales-desde-puesta-en-marcha.pdf` | 1,096,506 | `61ce683c5e04ca8d0c91cf02bfbade8aad6a7b65d5270c29271f014febf7d81d` | https://www.eby.gov.py/wp-content/uploads/2019/12/YacyretaEnergiasMensualesDesdePuestaenMarcha.pdf (página: https://www.eby.gov.py/generacion-de-energia/) |
| `eby-yacyreta-potencias-medias-mensuales-desde-puesta-en-marcha.pdf` | 1,094,764 | `912122ef1136241410e8714003d70e481d3a827544e0edd181bca244d6245c94` | Página de generación de la EBY https://www.eby.gov.py/generacion-de-energia/ (URL directa del PDF no registrada) |
| `itaipu-memoria-anual-2025.pdf` | 11,263,028 | `498e60e075cc6c03461dae432cec45a000f2d812dad8d34558cfd11f9bfd6184` | https://www.itaipu.gov.py/wp-content/uploads/2026/08/Memoria-Anual-2025_ES.pdf |
| `olade-reporte-generacion-electrica-alc-n10-datos-2025.pdf` | 12,177,467 | `955a1ed180ed226340b3c598a035348484dbc643ac44777701e1e510c6585ef2` | https://www.olade.org/wp-content/uploads/2026/01/Reporte-N10-Generacion-Electrica-ALC-Datos-2025.pdf |
| `hubenergia-metadatos-generacion-capacidad-consumo.pdf` | 221,501 | `f050d6dc45d8b66abf80d01d3fdbc2a19caf25c33769f1d3717a5fa9c4e6ebe2` | https://hubenergia.org/sites/default/files/2023-03/Metadatos_%20generaci%C3%B3n%2C%20capacidad%20y%20consumo%20de%20energ%C3%ADa_ES.pdf — vive en `datasets-nuevos-dominios/energia/` |
| `owid_energy.csv` | 9,081,888 | `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de` | https://catalog.ourworldindata.org/energy/owid_energy/owid_energy.csv — vive en `datasets-nuevos-dominios/energia/`; también en `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md` (manifiesto de los 316) |

Notas:

- La base de datos OLADE sieLAC **no** se almacena (decisión D-LIC-1: solo consulta con cita a OLADE como fuente oficial).
- Serie mensual de Itaipú en CSV/XLSX no localizada; serie de Yacyretá solo hasta junio de 2012; Acaray sin serie separada
  (solo dentro de ANDE). Ver `item4-energia-olade.md` §§2–4.
- El archivo `sielac-api-root.html` de esta carpeta trae redactado el token de ejemplo truncado que publica la
  página de ayuda de la API de sieLAC (era un ejemplo de la documentación pública, no una credencial; se redactó
  por la regla de no subir secretos al repo).
- **Este archivo ya no es byte-idéntico a la descarga original**, porque se le redactó esa línea. SHA-256 de la copia
  redactada que vive en el repo: `77c4e89ae43782ef8bbb263303b948818307ceab4bf136ff28ac3877c43c328d`. El SHA-256 de la
  descarga sin redactar no se registró antes de editarla; no se reconstruye aquí.

## Actualización 2026-12-14 — `owid_energy.csv` versionado en el repo

- `owid_energy.csv` (9,081,888 B, SHA-256 `9d8efc4a9b1cc2ffdfa7f7f6f1e171b2922e0be2d97c0edf2982e874357ed6de`, CC BY 4.0) vive ahora en `reconstruction_real/data/energia/owid_energy.csv`, con su procedencia y `LEEME.md`. Se obtuvo de `snt-datasets-energia-2026-12-04.zip` en Drive (SHA-256 del zip `6a4908b9e9ac0a56749f765dd7ed1d2fa2a79b2a33d43e4e99bbb1dcc1bb7082`, coincide con el LEEME de la carpeta); el SHA-256 del CSV extraído coincide con el de la tabla de arriba. Se versionó antes del sellado del preregistro de Energía y de cualquier cálculo.
- Este manifiesto es el de evidencia del preregistro de Energía: las adendas y la corrida citan este hash.
