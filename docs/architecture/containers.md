# Arquitectura — Estructura del proyecto Katalon (C4 nivel 2)

```mermaid
flowchart TB
    prj["Nexo Cross Channel.prj"]
    subgraph proj["Proyecto Katalon"]
        tc["Test Cases/ (.tc)<br/>definición"]
        sc["Scripts/ (Script.groovy)<br/>implementación"]
        orp["Object Repository/<br/>Web (.rs) · Mobile (.rs)"]
        ts["Test Suites/ (.ts)<br/>orquestación"]
        pf["Profiles/ (.glbl)<br/>variables por entorno"]
    end
    val["tools/validate_katalon.py<br/>⭐ gate de integridad"]

    prj --> proj
    ts --> tc --> sc --> orp
    sc --> pf
    val -.verifica.-> proj
    style val fill:#1e7a4f,color:#fff
```

## Componentes

| Componente | Responsabilidad |
|---|---|
| **Test Cases (`.tc`)** | Metadatos del caso (nombre, tags, descripción). |
| **Scripts (`Script.groovy`)** | La implementación: keywords `WS`, `WebUI`, `Mobile`. |
| **Object Repository (`.rs`)** | Los localizadores. Web por CSS (`data-testid`); mobile por accessibility id. |
| **Test Suites (`.ts`)** | Qué casos corren y en qué orden. |
| **Profiles (`.glbl`)** | URLs, usuarios y tokens — **siempre desde el entorno**. |
| **Validador** | El único componente ejecutable sin licencia. Es el gate de CI. |

## Por qué los objetos usan los mismos selectores que los otros repos

Web: los mismos `data-testid` que `nexo-web-banking-e2e`. Mobile: los mismos accessibility ids que
`nexo-wallet-mobile`. El **contrato de testabilidad** es único para todo el ecosistema: si la app lo
rompe, se rompe una sola vez y en un solo lugar.
