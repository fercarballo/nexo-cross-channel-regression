# nexo-cross-channel-regression

Smoke de **journeys de negocio cross-channel** del ecosistema **Nexo Finanzas**, construido con
**Katalon Studio**: un conjunto pequeño y deliberado de casos que atraviesan los tres canales
(**API**, **Web** y **Mobile**), más un **validador estático** que garantiza la integridad del
proyecto en cada commit.

![CI](https://github.com/fercarballo/nexo-cross-channel-regression/actions/workflows/ci.yml/badge.svg)
![Katalon](https://img.shields.io/badge/Katalon-Studio-4A9F45)
![Groovy](https://img.shields.io/badge/Groovy-scripts-4298B8?logo=apachegroovy&logoColor=white)

> ⚠️ **Datos ficticios.** Usuarios, cuentas y saldos son de demostración.

---

## 🔍 Estado de verificación (léase primero)

| Componente | Estado |
|---|---|
| **Integridad del proyecto** (suites→casos, scripts→objetos, variables, XML, secretos) | ✅ **Verificada** por un validador ejecutable (7 comprobaciones) |
| **Modo de fallo del validador** | ✅ **Verificado** (se rompe el proyecto a propósito y el gate falla) |
| **Ejecución de la suite con Katalon** | 🔴 **No ejecutada aquí** — Katalon Runtime Engine requiere **licencia comercial** y Studio es una app de escritorio. Los casos, scripts y objetos son reales; los pasos para ejecutarlos están en [`docs/runbooks/local-setup.md`](docs/runbooks/local-setup.md). |

No se afirma ninguna corrida que no haya ocurrido. Ver [`evidence/`](evidence/).

---

## ⏱️ En 5 minutos

**Qué es.** Tres journeys de negocio, uno por canal, que responden a la pregunta *"¿el producto
funciona de punta a punta ahora mismo?"* — no a *"¿cada regla está bien?"* (eso lo cubren los otros
repositorios).

```bash
python3 tools/validate_katalon.py    # valida la integridad del proyecto (exit 0/1)
```

Para ejecutar la suite hace falta Katalon (ver runbook):

```bash
katalonc -projectPath="$PWD/Nexo Cross Channel.prj" \
  -testSuitePath="Test Suites/Smoke Cross Channel" \
  -executionProfile="default" -browserType="Chrome" -apiKey="$KATALON_API_KEY"
```

---

## 🧭 Para desarrolladores y QA

### Por qué Katalon **no** duplica cobertura

Es la decisión de diseño central del ecosistema:

```mermaid
flowchart TB
    api["nexo-transfer-api<br/>reglas de negocio<br/>(unitarias + API + Postman)"]
    web["nexo-web-banking-e2e<br/>regresión WEB profunda<br/>(Selenium)"]
    mob["nexo-wallet-mobile<br/>regresión MOBILE profunda<br/>(Appium)"]
    kat["este repo<br/>SMOKE cross-channel<br/>(Katalon · 3 casos)"]
    api --- kat
    web --- kat
    mob --- kat
    style kat fill:#1a3a5c,color:#fff
```

Selenium es dueño de la regresión web. Appium, de la mobile. **Katalon es dueño de un smoke pequeño
que atraviesa los canales.** Si Katalon repitiera la regresión, tendríamos doble mantenimiento y
doble punto de fallo para el mismo riesgo.

### Los tres casos

| Caso | Canal | Qué verifica |
|---|---|---|
| `TC01 - Transferencia por API` | API | La transferencia se crea (`201`) y queda `POSTED` |
| `TC02 - Transferencia por Web` | Web | El usuario transfiere desde el portal y ve la confirmación |
| `TC03 - Saldo en Mobile` | Mobile | La billetera muestra el saldo del usuario autenticado |

### Estructura del proyecto Katalon

```
Nexo Cross Channel.prj        # proyecto
Test Cases/Cross Channel/     # definición de los casos (.tc)
Scripts/Cross Channel/        # implementación en Groovy (Script.groovy)
Object Repository/
├── Web/                      # objetos web (CSS por data-testid)
└── Mobile/                   # objetos mobile (accessibility id)
Test Suites/                  # Smoke Cross Channel.ts
Profiles/                     # default.glbl (local) · staging.glbl (todo por entorno)
tools/validate_katalon.py     # ⭐ gate de integridad, ejecutable sin licencia
```

### El validador (el corazón de este repo en CI)

Verifica, en cada commit y **sin licencia**: XML bien formados · suites que referencian casos
existentes · casos con su script · `findTestObject(...)` que resuelve · `GlobalVariable.x` declarada ·
sin URLs hardcodeadas · sin secretos. Son exactamente los errores que rompen los proyectos Katalon en
la práctica y que sólo aparecerían al ejecutar.

### Secretos

Ningún valor sensible se versiona: los perfiles los leen del entorno
(`System.getenv(...)`). Ver [`.env.example`](.env.example).

---

## 👔 Para líderes de proyecto y reclutadores

- **Qué demuestra:** criterio de **estrategia de pruebas** (qué automatizar con qué herramienta y,
  sobre todo, **qué NO duplicar**), dominio de la estructura de un proyecto Katalon real, y la
  capacidad de construir un **gate de calidad propio** cuando la herramienta comercial no puede
  ejecutarse en el pipeline.
- **Honestidad:** el repositorio separa con claridad lo verificado de lo no verificado.

### Mapa de documentación

| Necesito… | Ir a |
|---|---|
| Empezar de cero | [`docs/00-empezar-aqui.md`](docs/00-empezar-aqui.md) |
| Los journeys y su alcance | [`docs/01-journeys-y-alcance.md`](docs/01-journeys-y-alcance.md) |
| Arquitectura | [`docs/architecture/`](docs/architecture/) |
| Decisiones técnicas | [`docs/adr/`](docs/adr/) |
| Estrategia / riesgos / trazabilidad | [`docs/quality/`](docs/quality/) |
| Ejecutar con Katalon | [`docs/runbooks/local-setup.md`](docs/runbooks/local-setup.md) |
| Aprender los conceptos | [`docs/learning/`](docs/learning/) |

---

## Ecosistema Nexo Finanzas

Repositorio **4 de 7**. Atraviesa el núcleo [`nexo-transfer-api`](https://github.com/fercarballo/nexo-transfer-api),
el canal web [`nexo-web-banking-e2e`](https://github.com/fercarballo/nexo-web-banking-e2e) y el canal
mobile [`nexo-wallet-mobile`](https://github.com/fercarballo/nexo-wallet-mobile).

## Licencia

MIT — ver [`LICENSE`](LICENSE). (English: [`README.en.md`](README.en.md).)
