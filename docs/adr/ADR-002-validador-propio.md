# ADR-002 — Un validador estático propio como gate de CI

- **Estado:** Aceptada · **Fecha:** 2026-07-09

## Contexto

Katalon Runtime Engine (la ejecución por consola, `katalonc`) requiere **licencia comercial**, y
Katalon Studio es una aplicación de escritorio. Por lo tanto **la suite no puede ejecutarse en un
pipeline público**. Sin embargo, dejar el repositorio sin ninguna verificación automática lo
convertiría en código muerto que se pudre en silencio.

## Decisión

Construir un **validador estático** (`tools/validate_katalon.py`, sin dependencias) que verifica la
**integridad del proyecto** en cada commit, y usarlo como gate de CI.

Comprueba: XML bien formados · las suites referencian casos existentes · cada caso tiene su script ·
cada `findTestObject(...)` resuelve · cada `GlobalVariable.x` está declarada · no hay URLs
hardcodeadas · no hay secretos.

## Alternativas consideradas

| Alternativa | Por qué se descartó |
|---|---|
| **No verificar nada** | El proyecto se rompe en silencio (referencias colgadas, objetos renombrados) y sólo se descubre al ejecutar, meses después. |
| **Licencia de KRE en CI** | Requiere una licencia comercial y un secreto en el pipeline. Fuera del alcance de un portfolio público reproducible. |
| **Ejecutar Katalon Studio headless** | No está soportado; Studio es GUI. |

## Consecuencias

- (+) El repositorio tiene un gate **real y ejecutable**, sin licencia y sin costo.
- (+) Detecta exactamente los errores que rompen los proyectos Katalon en la práctica.
- (−) **No prueba que la suite pase**, sólo que el proyecto es íntegro. Esta limitación se declara
  explícitamente en el README y en `evidence/`.

## Cómo se verifica

Además de correr en verde sobre el proyecto, se verifica su **modo de fallo**: se rompe el proyecto a
propósito y se comprueba que el gate falla (exit 1). Ver `evidence/increment-1-validacion.md`.
