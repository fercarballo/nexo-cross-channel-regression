# Arquitectura — Flujos

## El smoke cross-channel

```mermaid
sequenceDiagram
    participant S as Suite (Katalon)
    participant A as API
    participant W as Portal web
    participant M as Billetera mobile

    S->>A: TC01 · POST /api/v1/transfers
    A-->>S: 201 · status POSTED
    S->>W: TC02 · login + transferir
    W-->>S: mensaje de confirmación
    S->>M: TC03 · login + ver saldo
    M-->>S: saldo visible
    Note over S: Señal agregada: "el producto funciona"
```

## El gate que sí corre en CI

```mermaid
flowchart LR
    commit["commit / PR"] --> val["validate_katalon.py"]
    val -->|"íntegro"| ok["✓ merge permitido"]
    val -->|"referencia colgada,<br/>variable sin declarar,<br/>secreto hardcodeado"| bad["❌ bloquea"]
    style ok fill:#1e7a4f,color:#fff
    style bad fill:#c0392b,color:#fff
```

## Reparto de responsabilidades (no duplicar)

```mermaid
flowchart LR
    r["Riesgo"] --> d{"¿Qué tipo?"}
    d -->|"regla de negocio"| a["Pruebas de la API"]
    d -->|"regresión web"| s["Selenium"]
    d -->|"regresión mobile"| ap["Appium"]
    d -->|"¿funciona todo junto?"| k["Katalon (este repo)"]
    style k fill:#1a3a5c,color:#fff
```
