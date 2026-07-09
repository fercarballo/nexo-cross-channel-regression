# Trazabilidad journey → caso → verificación

| Journey de negocio | Caso Katalon | Canal | Verificado por el validador | Ejecutado con Katalon |
|---|---|---|---|---|
| Crear una transferencia por API | `TC01 - Transferencia por API` | API | ✅ integridad | 🔴 requiere licencia |
| Transferir desde el portal web | `TC02 - Transferencia por Web` | Web | ✅ integridad | 🔴 |
| Consultar el saldo en la billetera | `TC03 - Saldo en Mobile` | Mobile | ✅ integridad | 🔴 |

✅ integridad = el caso existe, tiene script, sus objetos y variables resuelven, sin secretos.
🔴 = el código es real, pero la suite **no se ejecutó** en este entorno.

## Comprobaciones del validador → riesgo que cubren

| Comprobación | Riesgo |
|---|---|
| XML bien formados | Proyecto corrupto que Studio no abre |
| Suites → casos existentes | RT1 (referencia colgada) |
| Casos → `Script.groovy` | RT1 |
| `findTestObject(...)` resuelve | RT1 (objeto renombrado/borrado) |
| `GlobalVariable.x` declarada | Fallo en runtime por variable inexistente |
| Sin URLs hardcodeadas | Suite atada a un entorno |
| Sin secretos | RT3 |

## Cobertura por canal (del ecosistema completo)

Este repo aporta **1 journey por canal**. La cobertura profunda está en los repos especializados; ver
sus respectivos `traceability.md`.

## Huecos conocidos

- No hay journey que combine canales en una misma transacción (ej: transferir por web y verificar en
  mobile). Es el siguiente incremento natural.
