# Adenda 5 al preregistro del dominio Energía — b congelados de H3-E-P

**Fecha:** 2026-12-23 · **Responde a:** §6 (paso 2) de `ADENDA4_ENERGIA_H3EP_REGLAS_2026-12-23.md`. Append-only.

## 1. Archivo congelado

- `reconstruction_real/data/energia/h3ep/congelar_2026-12-23_b_congelados.csv`, **SHA-256 `8524c0471cdf5a8b3b1c62cd676b8be5cc62b3acc42414cd9bcc690984443929`**.
- Generado con el script de la adenda 4 (SHA-256 `f750cda7…1a6ae6`) sobre `owid_energy.csv` (SHA-256 `9d8efc4a…6de`). Una segunda ejecución dio el mismo SHA-256.

## 2. Contenido

- 89 países, 26 años cada uno (2000–2025): **32 con b > 0 y 57 con b < 0**. Ninguno con b ≥ 1.
- Cinco mayores generadores de 2025: CHN, IND, JPN, RUS, USA.

## 3. Qué se vio y qué no

- Se leyeron 5 387 celdas de 2000–2025, las de todos los países ISO del archivo. En H3-E ya se había leído hasta 2024; lo nuevo es 2025.
- **No se vio ningún valor anual ni mensual de 2026 por país.** El archivo termina en 2025.

## 4. Sello

El orden de los commits lo acredita solo la historia de git. El sello externo será el DOI del release que contenga las adendas 4 y 5. Hasta que exista, H3-E-P **no está sellada**.

## 5. Comando del contraste

`python reconstruction_real/code/energia_h3ep.py probar --salida reconstruction_real/data/energia/h3ep/contraste --b reconstruction_real/data/energia/h3ep/congelar_2026-12-23_b_congelados.csv --sha-b 8524c0471cdf5a8b3b1c62cd676b8be5cc62b3acc42414cd9bcc690984443929 --contraste <archivo> --sha-contraste <SHA-256 registrado por adenda>`
