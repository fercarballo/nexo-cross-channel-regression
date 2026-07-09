# Errores frecuentes (y cómo evitarlos)

## 1. Usar Katalon para todo

Es la trampa de las herramientas versátiles. Si Katalon replica la regresión web que ya hace Selenium,
tenés **doble mantenimiento y dos suites que fallan por el mismo bug**. **Solución:** un dueño por
riesgo (ADR-001).

## 2. Confundir "el proyecto valida" con "la suite pasa"

El validador comprueba **integridad**, no comportamiento. Presentar un ✅ del validador como si fuera
una corrida verde de la suite es deshonesto y destruye la confianza en toda la evidencia.
**Solución:** declarar el alcance en cada evidencia, como hace este repositorio.

## 3. Hardcodear URLs, usuarios o tokens en los scripts

Ata la suite a un entorno y arriesga filtrar credenciales. **Solución:** `GlobalVariable` en los
perfiles, alimentadas por `System.getenv(...)`. El validador lo comprueba automáticamente.

## 4. Selectores propios, distintos de los otros repos

Un rediseño rompe tres suites en vez de un contrato. **Solución:** los mismos `data-testid` y
accessibility ids que el resto del ecosistema (ADR-003).

## 5. Renombrar un Test Object y olvidarse del script

Es **el** error clásico de Katalon: el proyecto abre bien, y falla recién al ejecutar. **Solución:**
el validador resuelve cada `findTestObject(...)` en cada commit.

## 6. Subir `-retry` para "estabilizar" el smoke

Reintentar esconde el flakiness y, peor, puede esconder un bug intermitente real. Un smoke debe ser
determinista. **Solución:** arreglar la espera o el dato, nunca el contador de reintentos.

## 7. Dejar que el smoke crezca

Un smoke de 40 casos y 30 minutos deja de correrse antes de cada despliegue — y entonces no sirve
para nada. **Solución:** criterio de entrada estricto (Definición de Listo).
