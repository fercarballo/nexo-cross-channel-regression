# Arquitectura — Contexto (C4 nivel 1)

```mermaid
flowchart TB
    qa["QA / Release manager"]
    subgraph nexo["Ecosistema Nexo Finanzas"]
        kat["nexo-cross-channel-regression<br/>(smoke cross-channel)<br/>este repositorio"]
        api["nexo-transfer-api"]
        web["nexo-web-banking-e2e<br/>(portal web)"]
        mob["nexo-wallet-mobile<br/>(billetera)"]
    end
    qa --> kat
    kat --> api
    kat --> web
    kat --> mob
    style kat fill:#1a3a5c,color:#fff
```

## Elementos

| Elemento | Rol |
|---|---|
| **QA / Release manager** | Corre el smoke antes de un despliegue o como chequeo diario. |
| **Este repositorio** | Tres journeys de negocio, uno por canal. |
| **API / Web / Mobile** | Los sistemas bajo prueba; cada uno tiene además su propia regresión profunda. |

## Decisión de contexto

Este repo es el único que **cruza** los canales. Su valor es la señal agregada ("todo funciona"), no
la profundidad. Por eso es deliberadamente pequeño.
