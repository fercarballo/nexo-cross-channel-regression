# ADR-001 — Katalon es dueño de un smoke pequeño, no de la regresión

- **Estado:** Aceptada · **Fecha:** 2026-07-09

## Contexto

Katalon puede automatizar API, web y mobile. Esa versatilidad es una **trampa**: es tentador usarlo
para todo y terminar con dos suites que prueban lo mismo (Selenium y Katalon sobre la web), con doble
mantenimiento y doble punto de fallo.

## Decisión

Katalon es dueño **exclusivamente** de un conjunto pequeño de **smoke journeys cross-channel** (3
casos). La regresión web profunda es de Selenium; la mobile, de Appium; las reglas de negocio, de las
pruebas de la API.

## Alternativas consideradas

| Alternativa | Por qué se descartó |
|---|---|
| **Katalon como única herramienta E2E** | Se pierde el framework mantenible en Java (Selenium/Appium) que pide el rol, y se ata la estrategia a una licencia comercial. |
| **Katalon replicando la regresión web** | Duplica cobertura: mismo riesgo, doble costo de mantenimiento. Rompe el principio del ecosistema. |
| **No usar Katalon** | El rol lo pide explícitamente; además aporta valor real como smoke unificado multicanal. |

## Consecuencias

- (+) Suite chica y rápida: se corre de verdad, antes de cada despliegue.
- (+) Cada herramienta tiene un dueño claro de su riesgo.
- (−) Katalon no "luce" todo su poder. Es el precio de una estrategia de pruebas sana.

## Cómo se verifica

El validador cuenta los casos; el `CONTRIBUTING.md` y la plantilla de PR obligan a justificar que un
caso nuevo no duplica cobertura.
