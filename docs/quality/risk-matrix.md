# Matriz de riesgos

Escala: Alto / Medio / Bajo.

## Riesgos del enfoque

| ID | Riesgo | Impacto | Prob. | Mitigación | Verificación |
|---|---|---|---|---|---|
| RT1 | **El proyecto se rompe en silencio** (referencia colgada, objeto renombrado) y sólo se descubre al ejecutar | Alto | Alta | Validador estático como gate en cada commit (ADR-002) | `validate_katalon.py` en CI |
| RT2 | **Duplicación de cobertura** con Selenium/Appium: doble mantenimiento | Alto | Alta | ADR-001 + criterio de entrada + revisión de PR | Plantilla de PR |
| RT3 | **Secretos hardcodeados** en scripts o perfiles | Alto | Media | Todo por `GlobalVariable` + `System.getenv`; el validador lo comprueba | Comprobación 7 del validador |
| RT4 | **Selectores divergentes** de los otros repos | Medio | Media | Contrato de testabilidad compartido (ADR-003) | Revisión de PR |
| RT5 | **La suite no puede correr en CI** (licencia) | Medio | Alta | Aceptado y declarado; se ejecuta bajo demanda con licencia | README + evidencia |
| RT6 | **El smoke crece y deja de correrse** | Medio | Media | Criterio de entrada estricto; el smoke debe seguir siendo chico | Conteo de casos |

## Riesgos de comunicación

| ID | Riesgo | Impacto | Prob. | Mitigación |
|---|---|---|---|---|
| RB1 | **Presentar la validación estática como si la suite hubiera pasado** | Alto | Media | Declaración explícita en README, `evidence/`, plantilla de PR y CI |

## Lectura

RT1 y RB1 dominan: el primero es la razón de existir del validador; el segundo es un riesgo de
honestidad, y se mitiga escribiendo con precisión qué se ejecutó.
