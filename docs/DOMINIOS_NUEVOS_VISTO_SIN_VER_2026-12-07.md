# Dominios nuevos: análisis previos y datos «vistos» vs «sin ver» (2026-12-07)

**Origen:** cuatro reportes de Muse (energía, finanzas, medios, salud), calculados contra archivos locales. Claude no recomputó los SHA-256 ni las cuentas: son la base para redactar los preregistros, no su sustituto. Cada preregistro deberá citar los SHA-256 de los archivos que declare «ya vistos» y se verificará contra `docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md`.

**Criterio (el de Estado):** «ya visto» = el contenido (valores o conteos) está citado en un documento o script del espacio de trabajo. El hash de un manifiesto lee bytes, no valores, y no cuenta como visto.

## Resumen

| Dominio | Archivos | Análisis SNT previo | Hipótesis contrastada | Sin ver | Condición para preregistrar |
|---|---|---|---|---|---|
| Energía | 4 | ninguno (solo propuesta de taxonomía D-02, sin R(t), b ni bandas) | ninguna | OWID Energy completo salvo Paraguay 2025 y dimensiones | Sin serie por nodo (ANDE/Itaipú/Yacyretá/Acaray no están separados); la base OLADE no está en mano. Un preregistro solo podría ser a nivel país. |
| Medios | 8 | ninguno (plantilla de nombres) | ninguna | contenido de las filas del único slot GDELT | Un slot de 15 min (2026-11-07 06:00 UTC) con Paraguay = 0 filas no es muestra. Hace falta una ventana mayor (más slots) o la DOC API (HTTP 429). |
| Salud | 43 | ninguno (propuesta D-01 de taxonomía) | ninguna | `salud/paho_iris.html` (completo); filas de las series BM, GHO, OWID, UNICEF | Los 6 CSV SICIAP originales no existen en mano; no hay serie por establecimiento ni por medicamento dentro de Paraguay. Universos de establecimientos discrepantes (1 577 / 1 510 / 1 322), sin resolver. |
| Finanzas | 100 | **sí**: `docs/ueno-2026-11-07/finanzas-mundo-snt.md` (descriptivo, Banco Mundial, 1960–2024) | ninguna con preregistro | BIS (12 archivos, preparados y verificados, sin medición SNT) y extracto PRY/WLD (2) | El Banco Mundial ya está visto: un contraste nuevo sobre él debe declarar todo Finanzas-mundo como visto. El candidato natural es el BIS. |

## Hallazgos que requieren acción

1. **Finanzas, hueco de reproducibilidad.** Cuatro productos que cita `finanzas-mundo-snt.md` no están en el espacio de trabajo de Muse: `aplicar_snt_finanzas_mundo.py`, `finanzas-mundo-snt-valores.csv`, `finanzas-mundo-snt-verificacion.json` y `banco-mundial-decaimiento-paises.md`. Sin ellos no se reproduce ni se re-verifica el análisis (b_deriva 42/42 declarado). Estaban en la máquina de Claude; en esta sesión no se han localizado todavía.
2. **Finanzas, copia de registro.** El repo tiene la copia del 2026-11-09 (SHA-256 `168e5048…dc27cb`); el original declarado es `b10a8989…56a978`. Difieren por la cabecera; el cuerpo no se comparó.
3. **Vocabulario retirado.** `finanzas-mundo-snt.md` usa «luz», «sombra», «puente» y «hub» con las definiciones anteriores a la depuración del glosario. No debe entrar como evidencia con esas lecturas; los números del documento no cambian.
4. **Salud, cita sin archivo.** El inventario cita `kaggle-snt/salida-snt/informe-salud.md`, que no existe en el espacio de trabajo.
5. **Estado vs Salud.** El MSPBS como comprador sí está en el análisis de Estado (27,71 % del licitado 2025); los archivos `siciap-alternativo/` no entraron en `aplicar_snt_estado.py` ni en `estado-snt.md`.

## Valores ya vistos que cada preregistro debe declarar

- **Energía:** OWID Energy, 19 494 filas × 130 columnas; Paraguay 46 filas (1980–2025); Paraguay 2025: generación 45,35 TWh, hidro 45,11 TWh, demanda 29,65 TWh, importaciones netas −15,7 TWh, 6 466 kWh per cápita.
- **Medios:** slot GDELT 20261107060000: export 510, mentions 1 768, GKG 573 filas; Paraguay 0 filas.
- **Salud:** conteos por fuente (BM 72 237 filas, GHO 67 567, OWID 40 400, UNICEF 56 888); valores Paraguay del extracto BM (esperanza de vida 73,98 en 2024, camas 1,04/10 000 en 2022, gasto 8,36 % del PIB en 2023, médicos 3,893/1 000 en 2022); MSPBS 2025: 615 procesos, Gs 8 747 391 460 383 adjudicados, 412 proveedores; 2026 parcial: 582 procesos; DIGIES 1 577 / 1 510 establecimientos.
- **Finanzas:** todo Finanzas-mundo (143 países con R-análogo, b<0 en 81, etc.) y, en verificación, los totales de `bis-resumen.md` y los valores PRY 2024 (crédito privado 57,03 % del PIB, sucursales 8,87/100 000, mora 2,27 %).

## Actualización 2026-12-10 — qué hay en Drive

El autor indica que los archivos que faltan **no están en Drive** entre los documentos que pasó Muse. Comprobación hecha aquí con el conector de Drive (búsqueda por título y por texto) y con el manifiesto de 316 archivos de [`DATASETS_DOMINIOS_NUEVOS_SHA256.md`](DATASETS_DOMINIOS_NUEVOS_SHA256.md):

| Faltante | Resultado |
|---|---|
| 6 CSV SICIAP originales (Salud) | Ningún archivo de Drive tiene «siciap» en el título. El zip de salud trae solo `salud/siciap-alternativo/` (DNCP–MSPBS y DIGIES). El `informe-salud.md` de Drive dice que SICIAP estaba bloqueado (portal en mantenimiento) y que los 6 CSV no están en ninguna fuente alternativa verificada. |
| Base OLADE (Energía) | Ningún archivo de Drive tiene «olade» en el título. El zip de energía (4 archivos) trae `PROCEDENCIA-hubenergia-olade.md`, la ficha PDF de HubEnergía, `PROCEDENCIA-owid-energy.md` y `owid_energy.csv`: ningún dato de OLADE. |
| `finanzas-mundo-snt.md` original declarado (`b10a8989…56a978`) | Drive tiene una sola copia de ese nombre (37 516 B, la «Drive» de [`FINANZAS_MUNDO_ORIGEN_2026-12-07.md`](FINANZAS_MUNDO_ORIGEN_2026-12-07.md)). El original declarado no aparece **en Drive**; sí se recuperó por reconstrucción verificada (SHA-256 y MD5 declarados coinciden): ver [`cierre-huecos-2026-12-10/item1-finanzas-mundo-original.md`](cierre-huecos-2026-12-10/item1-finanzas-mundo-original.md). |

**Corrección al hallazgo 4.** `informe-salud.md` **sí está en Drive** (`kaggle-snt/salida-snt/`, 2 139 B, subido el 2026-11-22); no estaba en el espacio de trabajo de Muse. Es un informe generado por el agente (Agente SNT v1.0.0) y su resultado es «DATOS INSUFICIENTES»: hub y sombra de Salud sin definir por el autor, sin serie por establecimiento ni medicamento, sin par parte/resto para un R-análogo; solo existen las series por país del Banco Mundial (72 237 valores). Se leyó por el conector; no se descargó, así que no se registra su SHA-256.

**Consecuencia.** Los tres huecos no se pueden cerrar desde Drive. Siguen abiertos hasta que el autor o Muse consigan los originales por otra vía, o hasta que se declare que no existen. Los preregistros de estos dominios siguen bloqueados por las mismas condiciones de la tabla de arriba.

### Comprobación adicional 2026-12-10 (tarde)

El autor señaló que las fuentes de Salud sí estaban en Drive. Se descargó y abrió `snt-datasets-salud-2026-12-04.zip` (4 049 850 B, SHA-256 `8905225b2c7069a9e5358e749b467efe944bd3f4ee6269e9290d606e17c3406e`). Contiene: datasets de Banco Mundial (Paraguay y multipaís), GHO, OWID y UNICEF con sus `PROCEDENCIA-*.md`; el PDF de establecimientos DIGIES 2025; y `siciap-alternativo/` (procura DNCP–MSPBS 2025 y 2026, establecimientos georreferenciados DIGIES en KML y CSV, `siciap-fuentes-informe.md`). **No contiene los 6 CSV originales de SICIAP** (Productos, Establecimientos, Disponibilidad por establecimiento, Disponibilidad histórica, Servicios, Disponibilidad de servicios). Por tanto, Salud no está sin fuentes: tiene esas, pero no tiene disponibilidad por establecimiento. `snt-part1-core.zip` (21 622 436 B) coincide con la búsqueda de texto «siciap» pero no se pudo descargar (límite de 10 MB del conector); su contenido no se comprobó.
