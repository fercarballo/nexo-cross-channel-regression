# Runbook — Setup local

## A) Validar el proyecto (sin Katalon, sin licencia)

| Herramienta | Versión |
|---|---|
| Python | 3.8+ (sin dependencias) |

```bash
python3 tools/validate_katalon.py     # exit 0 si el proyecto está íntegro
```

Esto es lo que corre el CI.

## B) Ejecutar la suite con Katalon

> Esta ejecución **no se realizó** en el entorno donde se construyó el repositorio: Katalon Runtime
> Engine requiere licencia comercial. Los pasos siguientes son la guía precisa para correrla.

### 1. Levantar los sistemas bajo prueba

```bash
# API (repo 1)
cd ../nexo-transfer-api && docker compose up -d          # http://localhost:8080

# Portal web (repo 2)
cd ../nexo-web-banking-e2e && python3 -m http.server --directory web 8000

# Billetera mobile (repo 3): emulador Android + Appium (ver su runbook)
```

### 2. Configurar el entorno

```bash
cp .env.example .env      # ajustar URLs, usuario, cuentas
export $(grep -v '^#' .env | xargs)
export KATALON_API_KEY="<tu-licencia>"      # no versionar
```

### 3. Ejecutar

**Con Katalon Studio (GUI):** abrir `Nexo Cross Channel.prj`, seleccionar la suite
`Smoke Cross Channel` y el perfil `default`, y ejecutar.

**Con Katalon Runtime Engine (consola, requiere licencia):**

```bash
katalonc \
  -projectPath="$PWD/Nexo Cross Channel.prj" \
  -retry=0 \
  -testSuitePath="Test Suites/Smoke Cross Channel" \
  -executionProfile="default" \
  -browserType="Chrome" \
  -apiKey="$KATALON_API_KEY"
```

Los reportes quedan en `Reports/` (no se versionan).

### 4. Perfiles

- `default` — entorno local; trae fallbacks no secretos.
- `staging` — **sin fallbacks**: todas las variables deben venir del entorno.

```bash
katalonc ... -executionProfile="staging"
```
