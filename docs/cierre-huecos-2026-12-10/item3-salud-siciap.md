# Ítem 3 — Salud: reintento SICIAP (datos.gov.py) + aclaración de universos

**Orden de cierre de huecos del Capitán, 2026-12-10. Solo recuperación e inventario. Sin análisis SNT nuevo.**
**Fecha del reintento: 2026-12-10, 03:55–03:56 CST (America/Mexico_City).**
**Ejecutor: subagente (tarea 3 de 5).**

## 1. Resultado del reintento: EL PORTAL SIGUE EN MANTENIMIENTO — 0 CSV descargados

`datos.gov.py` / `datos.mspbs.gov.py` sirven la misma página HTML de mantenimiento
para **todas** las rutas probadas, incluida la API CKAN. La página es la misma
de 2026-11-07 (2.638 bytes entonces, 2.638 bytes ahora; pie ahora dice "2026").
**Ninguno de los 6 CSV SICIAP se pudo descargar.**

Evidencia guardada:
`~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/siciap/datos.gov.py-mantenimiento-2026-12-10.html`
— 2.638 bytes, SHA-256 `af469b6c6b695497e1e164250204f693fdde02b946d88b87b3e869abe011acdd`
(copia de la home de `www.datos.gov.py` descargada 2026-12-10 ~03:55 CST).

### Intentos (curl, timeout 30 s por llamada, 2 intentos en las rutas clave)

| # | Hora (CST) | URL / endpoint | Resultado |
|---|---|---|---|
| 1 | 03:55:27 | `https://datos.gov.py/` | HTTP 301, 166 bytes (redirección) |
| 2 | 03:55:27 | `https://www.datos.gov.py/` | HTTP 200, 2.638 bytes, página "Sitio en Mantenimiento", SHA-256 `af469b6c…` |
| 3 | 03:55:27 | `https://datos.gov.py/api/3/action/status_show` | HTTP 301, 166 bytes |
| 4 | 03:55:27 | `https://www.datos.gov.py/api/3/action/status_show` | HTTP 200, 2.638 bytes, **misma página de mantenimiento** (SHA-256 `af469b6c…`), no JSON — API CKAN muerta |
| 5 | 03:55:40 | `https://datos.mspbs.gov.py/` | HTTP 302, 0 bytes |
| 5b | 03:55:49 | `https://datos.mspbs.gov.py/` (con redirects) | HTTP 200, 2.638 bytes, destino final `https://www.datos.gov.py/group/ministerio-de-salud-p%C3%BAblica-y-bienestar-social-mspybs`, **misma página de mantenimiento** (SHA-256 `af469b6c…`) |
| 6 | 03:55:40 | `https://api.datos.gov.py/api/3/action/status_show` | **HTTP 000, no conecta** (curl sin respuesta; archivo ni siquiera creado) |
| 7 | 03:55:40 | `https://www.datos.gov.py/api/3/action/package_search?q=siciap` | HTTP 200, 2.638 bytes, misma página de mantenimiento (SHA-256 `af469b6c…`) |
| 8 | 03:55:40 | `https://www.datos.gov.py/api/3/action/package_list` | HTTP 200, 2.638 bytes, misma página de mantenimiento (SHA-256 `af469b6c…`) |
| 2 (reintento 2/2) | 03:55:49 | `https://www.datos.gov.py/` | HTTP 200, 2.638 bytes, misma página (SHA-256 `af469b6c…`) |
| 7 (reintento 2/2) | 03:55:49 | `https://www.datos.gov.py/api/3/action/package_search?q=siciap` | HTTP 200, 2.638 bytes, misma página (SHA-256 `af469b6c…`) |
| extra | 03:56:04 | `https://digies.mspbs.gov.py/datos-abiertos/` | HTTP 200, 174.937 bytes, **0 menciones de "siciap"** en el cuerpo — sigue sin publicar SICIAP |

Contenido de la página de mantenimiento (verificado): `<title>Mantenimiento</title>`,
"Sitio en Mantenimiento", "Estamos trabajando..", "Disculpe las molestias ocasionadas.",
pie "2026".

### Los 6 CSV (estado: NO descargados)

| # | CSV | Nombre de archivo | URL | Bytes | SHA-256 | Fecha de descarga |
|---|---|---|---|---|---|---|
| 1 | Productos | no encontrado | no encontrado | — | — | no descargado |
| 2 | Establecimientos | no encontrado | no encontrado | — | — | no descargado |
| 3 | Disponibilidad por Establecimiento | no encontrado | no encontrado | — | — | no descargado |
| 4 | Disponibilidad histórica | no encontrado | no encontrado | — | — | no descargado |
| 5 | Servicios | no encontrado | no encontrado | — | — | no descargado |
| 6 | Disponibilidad de Servicios | no encontrado | no encontrado | — | — | no descargado |

**URLs exactas de los 6 CSV: no encontrado.** Búsqueda realizada:
- `grep -rhoE` de URLs con `siciap` o `datos.gov.py` en todos los `.md` de
  `~/workspace/snt-taxonomia/`, `~/workspace/snt-repo/docs/` y `~/memory/*.md`:
  **0 resultados**.
- Búsqueda amplia previa (2026-11-07, `siciap-fuentes-informe.md` §1–§2): tampoco
  localizó URLs de los CSV (portal interactivo; CKAN muerta; Wayback sin snapshots).
- Único fragmento de URL registrado en el historial: `/data/productos` (404 en
  2026-11-07; `~/memory/2026-11-07.md:89` y `:138`). No es una URL completa
  descargable y el portal hoy no sirve ni esa ruta (toda ruta devuelve
  mantenimiento).

Consecuencia: sin el portal no hay forma de conocer las URLs de los recursos
CKAN ni de descargar los CSV. La ruta que queda es la ya registrada:
reintentar cuando el portal vuelva, o solicitud formal de acceso a la
información pública al MSPBS (trámite, no descarga).

## 2. Aclaración de los tres universos de establecimientos

**No mezclar.** Son tres universos distintos, con fuentes distintas.

### 1.577 — Total de establecimientos MSPBS 2025 (PDF DIGIES)

- **Fuente:** `establecimientos-salud-mspybs-2025.pdf`
  (`~/workspace/snt-taxonomia/datasets-nuevos-dominios/salud/establecimientos-salud-mspybs-2025.pdf`)
- **Origen:** MSPBS — DIGIES, URL
  `https://digies.mspbs.gov.py/wp-content/uploads/ESTABLECIMIENTOS-DE-SALUD-MSP-Y-BS.pdf`
- **Contenido verificado:** "NÚMERO DE ESTABLECIMIENTOS DE SALUD DEPENDIENTES DEL MSP Y BS.
  AÑO 2025 (*)", tabla por región sanitaria y tipo. Datos provisorios, procesados
  24/03/2025. **Total: 1.577.**
- **Bytes:** 476.552 — **SHA-256 verificado en disco hoy:
  `cb7d944085fa6ce4235ed5a3c17b85936bee0bd6f360d4dd0375c0052523da3e`** (coincide
  con el hash registrado en `PROCEDENCIA-digies-establecimientos.md`).
- **Fecha de descarga:** 2026-11-07.
- **Qué cubre:** inventario total de establecimientos del MSPBS por región y tipo,
  corte 2025. No cubre pacientes, disponibilidad ni stock.

### 1.510 — Establecimientos georreferenciados DIGIES (mapa Google My Maps)

- **Fuente:** exportación KML del mapa embebido en
  `https://digies.mspbs.gov.py/establecimientos-de-salud-georeferenciados/`
  (Google My Maps `mid=1mT8MlCyBbok-Ca-TVqYxaiZStvN9V5A`)
- **Archivos:**
  - `establecimientos-salud-georreferenciados-digies.kml` — 3.008.973 bytes —
    **SHA-256 verificado en disco hoy:
    `b09536a747058f2d2e29ed796f5454a21298afd7100cecaeaec69a229c5d3a62`**
    (coincide con el registrado).
  - `establecimientos-salud-georreferenciados-digies.csv` — 727.919 bytes,
    **1.510 filas + encabezado (1.511 líneas, verificado hoy con `wc -l`)** —
    **SHA-256 verificado en disco hoy:
    `f974a6f5ed89f62b5aa0b018904eea0587ea4c9c0638939db8514c54969b1c1d`**
    (coincide con el registrado).
- **Fecha de descarga:** 2026-11-07.
- **Contenido verificado:** 1.510 placemarks, todos estado Activo, todos con
  latitud/longitud, 0 sin nombre, 1.412 nombres únicos. Por tipo: USF-Estándar
  922, Puesto de Salud 315, Centro de Salud 85, Hospital Distrital 41, USF 22,
  IPS 21, Hospital Regional 15, Hospital Especializado 12, Hospital Materno
  Infantil 8, USF-Ampliada 8 (y otros menores).
- **Universo:** DIGIES = público + privado + IPS + Hospital Militar + Hospital
  de Policía. **NO es la serie SICIAP** (no trae disponibilidad, stock ni
  servicios por establecimiento).

### 1.322 — Universo HIS + SICIAP (Nota MSPBS, julio 2026)

- **Fuente citada:** "Nota MSPBS, julio 2026" — citada en
  `~/workspace/snt-taxonomia/datasets-nuevos-dominios/salud/PROCEDENCIA-digies-establecimientos.md:15`
  y en
  `~/workspace/snt-taxonomia/datasets-nuevos-dominios/salud/siciap-alternativo/PROCEDENCIA-establecimientos-digies.md:31`.
- **Documento fuente en disco: no encontrado.** Búsqueda realizada: `find` de
  archivos `*nota*` en `~/workspace/snt-taxonomia/` y `~/workspace/snt-repo/`
  (ninguno corresponde a una Nota MSPBS de julio 2026 sobre HIS+SICIAP) y
  búsqueda de archivos `*his*` en `~/workspace/snt-taxonomia/` (ninguno).
  La cifra 1.322 existe solo como cita en los dos archivos de procedencia;
  el documento de la Nota no está en mano.
- **Qué cubre (según la cita):** establecimientos donde operan HIS + SICIAP.
  Universo distinto al total DIGIES 1.577 y al mapa 1.510.

### Diferencia 1.577 − 1.510 = 67

Registrada en los archivos de procedencia como **no explicada, no resuelta**:
el PDF DIGIES 2025 registra 1.577 establecimientos y el mapa trae 1.510.
No se especula la causa.

## 3. Archivos de esta entrega

- Este reporte:
  `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/item3-salud-siciap.md`
- Evidencia del reintento:
  `~/workspace/snt-taxonomia/cierre-huecos-2026-12-10/siciap/datos.gov.py-mantenimiento-2026-12-10.html`
  (2.638 bytes, SHA-256 `af469b6c6b695497e1e164250204f693fdde02b946d88b87b3e869abe011acdd`)
- No se descargó ningún CSV SICIAP (el directorio `siciap/` contiene solo la
  evidencia de mantenimiento).

## 4. Pendiente

- Reintentar los 6 CSV cuando `datos.gov.py` vuelva de mantenimiento (sin
  fecha conocida; lleva en mantenimiento desde al menos 2026-11-07).
- Alternativa registrada (no ejecutada aquí): solicitud formal de acceso a la
  información pública al MSPBS.
- La Nota MSPBS de julio 2026 (fuente del universo 1.322) no está en disco;
  si existe en otro lado, falta localizarla.
