# Runbook — Resolución de problemas

## El validador

| Síntoma | Causa | Solución |
|---|---|---|
| `findTestObject('X') no existe` | Se renombró o borró un objeto del Object Repository | Restaurar el objeto o actualizar el script. |
| `Referencia colgada en <suite>` | La suite apunta a un caso inexistente | Corregir el `testCaseId` en el `.ts`. |
| `GlobalVariable.x no está declarada` | Se usa una variable que no existe en `Profiles/default.glbl` | Declararla en **todos** los perfiles. |
| `URL hardcodeada` | Un script escribe `http://...` | Reemplazar por una `GlobalVariable`. |
| `Posible secreto hardcodeado` | Un token o contraseña literal | Moverlo a una variable de entorno. |
| `XML mal formado` | Edición manual con un error | Abrir el archivo y corregir; el mensaje indica la línea. |

## Ejecución con Katalon

| Síntoma | Causa | Solución |
|---|---|---|
| `Invalid API key` | Licencia de KRE ausente o vencida | Exportar `KATALON_API_KEY` válida. |
| `Cannot connect to <url>` | La API o el portal web no están arriba | Levantar los SUT (ver local-setup). |
| `Unable to find element` (web) | La app cambió el `data-testid` | Contrato de testabilidad roto: coordinar con desarrollo (ADR-003). |
| `No devices connected` (mobile) | Sin emulador | `adb devices`; arrancar el emulador. |
| Variables vacías con el perfil `staging` | Ese perfil no tiene fallbacks (a propósito) | Exportar todas las variables de entorno. |
