# Estrategia de pruebas

## Objetivo

Dar una **señal agregada y rápida** de que el producto funciona de punta a punta en los tres canales,
sin duplicar la cobertura que ya proveen los repositorios especializados.

## Reparto de responsabilidades del ecosistema

| Riesgo | Dueño | Herramienta |
|---|---|---|
| Reglas de negocio (fondos, titularidad, idempotencia) | `nexo-transfer-api` | JUnit + REST-assured + Cucumber + Postman |
| Regresión **web** profunda | `nexo-web-banking-e2e` | Selenium + Cucumber |
| Regresión **mobile** profunda | `nexo-wallet-mobile` | Appium + Cucumber |
| **Smoke cross-channel** | **este repo** | **Katalon** |
| Rendimiento | `nexo-performance-lab` | JMeter |

**Regla:** si un riesgo ya tiene dueño, no se automatiza acá.

## Qué se verifica en CI (sin licencia)

La **integridad del proyecto** con `tools/validate_katalon.py` (ver ADR-002). Es un gate real: falla
el pipeline si el proyecto está roto.

## Qué se verifica ejecutando (con licencia)

Los tres journeys, contra entornos reales, con el perfil correspondiente (`default` local,
`staging`). Se corre antes de un despliegue.

## Criterio de entrada al smoke

Un caso entra sólo si: (a) representa un **journey de negocio** completo, (b) su fallo significaría
"no desplegar", y (c) **ningún otro repositorio ya lo cubre**.

## Fuera de alcance

Casos negativos, validaciones de campo, rendimiento, accesibilidad y cross-browser.
