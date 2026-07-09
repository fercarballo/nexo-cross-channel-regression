# Cómo contribuir

## Flujo

1. Rama desde `main`.
2. Cambio + validación + documentación.
3. `python3 tools/validate_katalon.py` **debe pasar** antes del PR.

## Regla de oro de este repositorio

**Katalon no reimplementa la regresión de otros canales.** Si vas a agregar un caso, preguntate:
*¿este riesgo ya lo cubre Selenium, Appium o las pruebas de la API?* Si la respuesta es sí, no va acá.
Este repo es un **smoke pequeño** de journeys de negocio; su valor está en mantenerse chico y rápido.

## Al agregar un caso

- Creá el `.tc` en `Test Cases/`, el `Script.groovy` en `Scripts/<misma ruta>/`.
- Referencialo desde la suite (`Test Suites/*.ts`).
- Los objetos van al `Object Repository/` (web: CSS por `data-testid`; mobile: accessibility id).
- **Nunca** hardcodees URLs, usuarios ni tokens: declará una `GlobalVariable` en los perfiles.
- Corré el validador: detecta referencias colgadas, variables sin declarar y secretos.

## Reglas de oro

- Nunca afirmar que la suite se ejecutó si no se ejecutó (requiere licencia de KRE).
- No versionar APKs, reportes ni secretos.

Definición de Hecho completa: [`docs/quality/definition-of-done.md`](docs/quality/definition-of-done.md).
