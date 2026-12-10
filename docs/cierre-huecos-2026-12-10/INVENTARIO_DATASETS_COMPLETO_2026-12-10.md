# Inventario completo de datasets SNT — complemento de la verificación

Fecha de verificación: **2026-12-10 ~04:55 CST**.
Origen: petición del Capitán «Revisa en tu memoria para verificar si no están los datasets» (2026-12-10 ~04:33 CST), complementada con verificación en vivo en disco y en Drive.

## 1. La colección SÍ existe — verificada archivo por archivo

**Copia local:** `~/workspace/snt-taxonomia/datasets-nuevos-dominios/`

Verificación fresca de hoy contra el manifiesto `~/workspace/snt-repo/docs/DATASETS_DOMINIOS_NUEVOS_SHA256.md` (PR #112, sin fusionar; 316 filas):

- **OK: 316 / 316** (SHA-256 y tamaño coinciden)
- HASH distinto: 0 · TAMAÑO distinto: 0 · FALTAN: 0 · archivos en disco no listados en el manifiesto: 0

| Dominio | Archivos | Bytes (manifiesto) |
|---|---|---|
| estado | 161 | 2 350 826 351 |
| finanzas | 100 | 722 634 789 |
| salud | 43 | 48 329 257 |
| medios | 8 | 10 276 701 |
| energia | 4 | 9 081 888 (según `du`; el manifiesto suma 3 141 373 631 en total) |
| **Total** | **316** | **3 141 373 631** |

**Copia en Drive:** carpeta `datasets-dominios-nuevos-2026-12-04` (ID `1b5pisrGP9Zv6xBEDNtdrfhxrlMVySPsk`), subida 2026-12-04 21:08–21:40 CST, restringida (solo propietario). Verificada en vivo hoy 2026-12-10 04:50 CST por la API de Drive: 8 archivos, nombres y tamaños coinciden con la tabla del manifiesto.

| Archivo en Drive | Bytes | SHA-256 |
|---|---|---|
| `snt-datasets-energia-2026-12-04.zip` | 3 225 911 | `6a4908b9e9ac0a56749f765dd7ed1d2fa2a79b2a33d43e4e99bbb1dcc1bb7082` |
| `snt-datasets-estado-2026-12-04.zip.part-00` | 419 430 400 | `0a2f8b85445f24dbb12bd832d998c107e55cf659439bf5bfe1bf262210461097` |
| `snt-datasets-estado-2026-12-04.zip.part-01` | 419 430 400 | `b04f070c70076d89f8e40af14c963cbb17720a8775f9a159174db4d8e7f514f5` |
| `snt-datasets-estado-2026-12-04.zip.part-02` | 308 889 346 | `908f6ff25f6f8f33316465d4ed94fd78257e3e96898c5af6ca40d06f60ea2655` |
| `snt-datasets-finanzas-2026-12-04.zip` | 470 303 254 | `4e340cfe6816b47e89c4f1a7a9926373a3b70b995a0bd34487f1340255fca839` |
| `snt-datasets-medios-2026-12-04.zip` | 4 862 596 | `f44da4542d95f6d69d626f04a0a26f208fb43a71f3ef1dc4f18f08791881acc2` |
| `snt-datasets-salud-2026-12-04.zip` | 4 049 850 | `8905225b2c7069a9e5358e749b467efe944bd3f4ee6269e9290d606e17c3406e` |
| `LEEME_DATASETS_DOMINIOS_NUEVOS.md` | 2 503 | (sin SHA) |

Total comprimido en Drive: **1 630 191 757 B**. El manifiesto registra además una re-descarga verificada el 2026-12-07: los 7 contenedores coinciden en bytes y SHA-256, y la concatenación de las 3 partes de estado da `4639718044ee5def48e844206f0b00fe5f7b74fdd803ec3d6d5e7f0b1b004cce` (1 147 750 146 B).

## 2. Lo que falta — solo dos piezas

### 2.1 Los 6 CSV de SICIAP — NO están en ningún lado

- Local: 0 archivos SICIAP (salud/ tiene 43 archivos: Banco Mundial, GHO, OWID, UNICEF, DNCP, DIGIES; ninguno es CSV SICIAP).
- Drive: búsqueda por nombre `siciap` = 0 archivos.
- **Reintento de hoy 2026-12-10 04:54:48 CST (tercer chequeo del día):** `datos.gov.py/` HTTP 000 (timeout 25 s), API CKAN `status_show` HTTP 000, `digies.mspbs.gov.py/datos-abiertos/` HTTP 000. El portal sigue sin contestar nada. Las URLs exactas de los 6 CSV siguen sin estar registradas en ningún lado (único fragmento conocido: `/data/productos`, 404 en 2026-11-07).
- Qué lo completa: que el portal vuelva y descargar los 6 CSV (Productos, Establecimientos, Disponibilidad por Establecimiento, Disponibilidad histórica, Servicios, Disponibilidad de Servicios).

### 2.2 La base OLADE sieLAC — NO está en ningún lado

- Local: 0 archivos de la base (energia/ tiene 4 archivos: OWID + metadatos OLADE + 2 procedencias).
- Drive: búsqueda por nombre `sielac` / `olade` = 0 archivos.
- Bloqueo: registro obligatorio en `https://sielac.olade.org/` (redirige a `sielac.olacde.org`). El formulario quedó parcialmente llenado (nombre, correo, país) sin enviar. **Faltan los datos del Capitán: sexo, actividad (de la lista del formulario) y usuario deseado; el captcha lo resuelve él.** La contraseña ya está guardada en la Secure Vault.
- Decisión D-LIC-1 (2026-12-10 ~04:17 CST): aunque se obtenga, sieLAC es **solo consulta con cita** — no almacenar, no transformar, no distribuir.
- Qué lo completa: los 3 datos del Capitán + captcha, completar el registro, y consultar la base con cita.

## 3. Correcciones registradas en esta verificación

1. Mi afirmación de las 04:33 CST («no están los datasets») era **falsa** como afirmación general: la colección de 316 archivos existe en local y en Drive. Error: generalicé la ausencia de dos piezas a toda la colección.
2. Mi memoria que decía «no está en Drive» era de notas del 2026-11-22 al 2026-12-03, **antes** de la subida del 2026-12-04, y no la re-verifiqué en vivo. La subida sí ocurrió y quedó verificada el 2026-12-07.

## 4. Estado final

- Colección de 316 archivos: **completa y verificada** en local (316/316) y en Drive (contenedores con SHA-256, re-verificados 2026-12-07).
- Piezas faltantes: **2** (6 CSV SICIAP; base OLADE sieLAC). Ninguna está en local, en Drive ni en el repo.
- Siguiente acción por pieza: SICIAP, reintentar cuando el portal responda; OLADE, datos del Capitán + captcha.
