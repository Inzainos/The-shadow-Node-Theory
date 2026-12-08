# Adenda 4 — Nota sobre el retro (`sin_filas_break`) y regla de muestra emparejada para H3-BIS-P

**Fecha:** 2026-12-08 · Append-only: no modifica el preregistro ni las adendas 1–3.

## 1. Nota sobre el resultado retro (adenda 3, punto 4)

En `sin_filas_break` el nulo AR(1) se calculó sobre n = 205 y la población tiene n = 206. Revisión de Muse (anexo `anexos/REVISION_MUSE_H3_BIS_SIN_FILAS_BREAK_2026-12-08.md`, SHA-256 `723a1ad59c75295192c8499f686729af1e61a070b3d98e074ff2ee401d158f6a`):

- La contraparte que cae solo del nulo es **CUW**: su punto de 2010 existe solo por filas «B: Break» (GBR, GGY, NLD); sin ellas la serie queda en 9 puntos (< N_MIN = 10) y el nulo la excluye. La población la conserva porque solo exige R en 2019 y 2025. CUW es un fallo del modelo (b = −3.799, predijo baja y subió).
- **Verificado aquí desde los CSV:** CUW con b = −3.799 y R de 0.000308 a 0.000437; 91/206 = 0.4417 y 91/205 = 0.4439 (CUW excluida es un fallo, los aciertos no cambian).
- **Reportado por Muse, no recalculado aquí** (requiere la matriz): serie de CUW de 9 puntos sin breaks; réplica exacta del análisis original (n = 206, nulo 205, p = 0.0075); p corregido a n = 206 de 0.006 (media del nulo 0.3618), diferencia de 0.0015 dentro del ruido Monte Carlo.
- **Decisión:** el retro no se vuelve a correr. El veredicto sigue siendo **no concluyente** en las cuatro variantes; el p reportado (0.0075) es, según Muse, ligeramente conservador.

## 2. Regla de muestra emparejada para H3-BIS-P (se fija antes de descargar 2026-Q4)

Para cada variante, la población excluye toda contraparte con **menos de 10 puntos (R > 0) en su serie de ajuste (2000–2025) en esa variante**, o con R_base ≤ 0. Así la población y el nulo AR(1) son el mismo conjunto. Las exclusiones se listan en el detalle con su motivo.

- Elegida la opción A de la revisión de Muse. En el retro habría dado `sin_filas_break` con n = 205, acc_b = 0.4439 y p = 0.0075 (cálculo de Muse; la aritmética de n y acc_b coincide con el JSON).
- **Precisión:** la opción A sí exige cambiar el código, en `poblacion`, no en el nulo. Por eso cambia el script (§3).
- Todo informe debe dar n_pob y n_nulo juntos; si difieren, la adenda correspondiente explica la contraparte y el motivo. El script ahora los escribe juntos en el log y avisa con una advertencia si difieren.
- Los b siguen siendo los congelados con la serie primaria; no se reajustan por variante.

## 3. Script

- Cambio en `reconstruction_real/code/bis_h3_prueba.py`: la regla se activa con la clave `muestra_emparejada` del perfil, **solo en `prosp`**. El perfil `retro` no cambia (su resultado queda como está registrado); lo cubre una prueba. Dos pruebas nuevas; 65 pruebas pasan y flake8 limpio.
- **SHA-256 del script de esta adenda: `73ebac4dcae6578dde8810b9eb700835b663490e0a8603003efb82904ff15021`** (sustituye al de la adenda 1 para el perfil prosp; el SHA anterior `653ccf32…74a65` es el del retro ya corrido).

## 4. Qué falta antes de descargar 2026-Q4

1. Adenda 5: congelar los b del perfil prosp (ajuste 2000–2025) con `congelar --perfil prosp` y registrar el SHA-256 del CSV. Solo con datos hasta 2025.
2. Registrar la fecha de corte y el SHA-256 del archivo con 2026-Q4 cuando el BIS lo publique (esperado 2027; si no está el 2027-06-30, adenda).
3. Correr `probar --perfil prosp` una sola vez.

## 5. Qué no cambia

Hipótesis, estadístico, líneas base, criterio, semilla, réplicas y el resultado del retro.
