# Journeys y alcance

## Qué problema resuelve este repositorio

Responde una sola pregunta, rápido: **"¿el producto funciona de punta a punta ahora mismo, en los
tres canales?"**. Es el smoke que se corre antes de un despliegue o al abrir la mañana.

No responde *"¿cada regla de negocio está bien?"* — eso lo cubren las pruebas de `nexo-transfer-api`,
la regresión web de Selenium y la regresión mobile de Appium.

## Los tres journeys

| Caso | Canal | Journey | Aserción principal |
|---|---|---|---|
| TC01 | API | Crear una transferencia | `201` + `status = POSTED` |
| TC02 | Web | Ingresar y transferir desde el portal | Mensaje de confirmación visible |
| TC03 | Mobile | Ingresar y ver el saldo | El saldo de la cuenta existe |

## Qué NO cubre (a propósito)

- Casos negativos exhaustivos (fondos, autorización, idempotencia) → los cubre la API.
- Regresión web profunda → Selenium (`nexo-web-banking-e2e`).
- Regresión mobile profunda → Appium (`nexo-wallet-mobile`).
- Rendimiento → JMeter (`nexo-performance-lab`).

**Mantener este repo chico es una decisión, no una carencia.** Un smoke que tarda 30 minutos deja de
correrse.

## Datos ficticios

Usuario `ana` / `ana123`, cuentas `acc-ana-001` → `acc-luis-001`. Los mismos que el resto del
ecosistema, de modo que los tres canales cuenten la misma historia.

## Dependencias de entorno

TC01 necesita la API corriendo; TC02, el portal web; TC03, un emulador con la app. Las URLs y
credenciales se inyectan por perfil (`Profiles/*.glbl`) desde variables de entorno.
