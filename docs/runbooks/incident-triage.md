# Runbook — Triage de incidentes

## 1. ¿Qué se puso en rojo?

| Rojo | Qué significa |
|---|---|
| **El validador (CI)** | El proyecto está roto: referencia colgada, variable sin declarar o secreto. **Nunca** es un problema de entorno. Se arregla en el commit. |
| **La suite (ejecución con Katalon)** | Puede ser un bug real, un entorno caído o un test frágil. |

## 2. Si falló la suite: clasificar

| Tipo | Señal | Acción |
|---|---|---|
| **Bug real** | Falla en los tres entornos con un mensaje de negocio coherente | **Bloquear el despliegue.** Es exactamente para esto que existe el smoke. |
| **Entorno caído** | `Cannot connect`, timeouts en todos los casos del canal | Levantar el SUT; no tocar el test. |
| **Contrato de testabilidad roto** | `Unable to find element` en un `data-testid` | La app quitó el atributo: es un cambio *breaking* para QA. |
| **Test frágil** | Intermitente | Prioridad alta: revisar la espera. Nunca subir `-retry`. |

## 3. Severidad

Un fallo del smoke es, por definición, **S1 o S2**: son journeys que, si no funcionan, no se
despliega. No hay smoke "de baja prioridad" — si un caso puede fallar sin consecuencias, no debería
estar en este repositorio (ver Definición de Listo).

## 4. Cierre

- Bug real → defecto reportado y, si corresponde, un caso de regresión **en el repo dueño de ese
  riesgo** (no acá).
- Test frágil → se arregla la espera y se documenta en `common-mistakes.md`.
