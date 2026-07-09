# ADR-003 — Contrato de testabilidad compartido con los otros canales

- **Estado:** Aceptada · **Fecha:** 2026-07-09

## Contexto

Tres repositorios distintos automatizan la misma web y la misma app mobile. Si cada uno inventa sus
propios selectores, un rediseño rompe tres suites y hay que arreglarlas por separado.

## Decisión

Los objetos del Object Repository usan **los mismos localizadores** que el resto del ecosistema:

- **Web:** CSS por `data-testid` (los mismos que usa `nexo-web-banking-e2e`).
- **Mobile:** accessibility id / `content-desc` (los mismos que usa `nexo-wallet-mobile`).

Esos atributos son un **contrato de testabilidad** que la aplicación se compromete a mantener.

## Alternativas consideradas

| Alternativa | Por qué se descartó |
|---|---|
| **XPath / selectores por texto** | Frágiles y no compartibles; el XPath además es lento en mobile. |
| **Selectores propios de Katalon** | Duplica el contrato y multiplica el costo de cada rediseño. |

## Consecuencias

- (+) Un rediseño rompe **un** contrato, no tres suites con criterios distintos.
- (+) Los `data-testid` y `content-desc` son visibles para desarrollo como parte del producto.
- (−) Requiere disciplina: quitar un `data-testid` es un cambio *breaking* para QA.
