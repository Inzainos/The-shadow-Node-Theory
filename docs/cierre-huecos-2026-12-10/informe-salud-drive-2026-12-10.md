# SNT — Salud

**Fractal Core Research** — Agente SNT v1.0.0 (snt_agent.py). Generado por el agente, no a mano.

**Fuentes:** Banco Mundial API v2, CC BY 4.0

## 1. La plantilla aplicada

| Elemento | Definición |
|---|---|
| **Flujo** | Pacientes, recetas, datos. |
| **Luz** | Protocolo, registro sanitario, trazabilidad del medicamento. |
| **Hub** | VACÍO — no definido por Elán todavía. Pregunta abierta: ¿hospital de referencia, aseguradora, ministerio? |
| **Sombra** | VACÍO — no definida todavía. |
| **Puente** | Farmacia. |

## DATOS INSUFICIENTES

Este dominio NO se puede someter completo a la SNT con los datos actuales. Esto es un resultado, no un error: el agente no fabrica hallazgos donde no hay datos.

### Lo que falta (exacto)

- hub sin definir (Elán no ha definido el hub de Salud: ¿hospital de referencia, aseguradora, ministerio?)

- sombra sin definir (Elán no ha definido la sombra de Salud)

- sin serie por establecimiento / medicamento (SICIAP bloqueado: el portal datos.gov.py está en mantenimiento; los 6 CSV no están en ninguna fuente alternativa verificada)

- sin proxy de luz por nodo (protocolo, registro sanitario y trazabilidad del medicamento no se miden en estos datos)

- puente (farmacia) sin medición

- sin par parte/resto para construir un R-análogo: el flujo de Salud (pacientes, recetas, datos) no está en estos datos

### Lo que sí existe

- 72237 valores en series temporales por país (3360 series país×indicador)

### Gaps registrados

- hub sin definir (Elán no ha definido el hub de Salud: ¿hospital de referencia, aseguradora, ministerio?)

- sombra sin definir (Elán no ha definido la sombra de Salud)

- sin serie por establecimiento / medicamento (SICIAP bloqueado: el portal datos.gov.py está en mantenimiento; los 6 CSV no están en ninguna fuente alternativa verificada)

- sin proxy de luz por nodo (protocolo, registro sanitario y trazabilidad del medicamento no se miden en estos datos)

- puente (farmacia) sin medición

- sin par parte/resto para construir un R-análogo: el flujo de Salud (pacientes, recetas, datos) no está en estos datos
