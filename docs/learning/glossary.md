# Glosario

- **Katalon Studio:** herramienta de automatización (aplicación de escritorio) que cubre API, web y
  mobile con un mismo proyecto.
- **KRE (Katalon Runtime Engine):** el ejecutor por consola (`katalonc`), pensado para CI. Requiere
  **licencia comercial** — por eso este repositorio no lo ejecuta.
- **Test Case (`.tc`):** la definición de un caso (nombre, tags, descripción).
- **Script (`Script.groovy`):** la implementación del caso, en Groovy, usando *keywords*.
- **Keyword:** una acción provista por Katalon: `WebUI.click`, `WS.sendRequest`, `Mobile.tap`.
- **Test Object (`.rs`):** un elemento con su localizador, guardado en el **Object Repository**.
- **Object Repository:** el catálogo central de localizadores. Cambiar un selector se hace en un solo lugar.
- **Test Suite (`.ts`):** el conjunto de casos que se ejecutan juntos.
- **Profile (`.glbl`):** las variables globales por entorno (URLs, usuarios, tokens).
- **GlobalVariable:** una variable definida en el perfil, accesible desde los scripts.
- **Smoke test:** un conjunto pequeño y rápido de casos que responde "¿lo esencial funciona?".
- **Contrato de testabilidad:** los atributos (`data-testid`, `content-desc`) que la app se
  compromete a mantener para que la automatización sea estable.
- **Validador estático:** un programa que revisa la **integridad** del proyecto sin ejecutarlo.
