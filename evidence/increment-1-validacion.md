# Evidencia — Incremento 1: proyecto Katalon y su validación estática

Fecha: 2026-07-09 · Entorno: local (Python 3.14)

> ## ⚠️ Alcance honesto de esta evidencia
>
> **Lo que SÍ está verificado aquí:** la **integridad del proyecto Katalon** mediante un validador
> estático ejecutable (7 comprobaciones), incluida la verificación de su **modo de fallo**.
>
> **Lo que NO está verificado aquí:** la **ejecución de la suite** con Katalon. Katalon Runtime
> Engine (ejecución por consola) requiere **licencia comercial** y Katalon Studio es una aplicación
> de escritorio. Los Test Cases, scripts Groovy, objetos y perfiles son **reales**, pero **no se
> ejecutaron**. Los pasos para ejecutarlos están en `docs/runbooks/local-setup.md`.
>
> No se afirma ninguna corrida que no haya ocurrido.

## 1. Validación del proyecto — salida real

```
Validación del proyecto Katalon — Nexo Cross Channel

  ✓ 20 archivos XML bien formados
  ✓ 1 suite(s) con 3 referencias a Test Cases, todas resueltas
  ✓ 3 Test Case(s), todos con su Script.groovy
  ✓ 13 referencia(s) a objetos, todas resueltas en el Object Repository
  ✓ 8 variable(s) global(es) usadas, todas declaradas
  ✓ Ningún script hardcodea URLs (todas por GlobalVariable)
  ✓ 5 archivo(s) sin secretos hardcodeados

✅ Gate OK: 7 comprobaciones, proyecto íntegro.
```

## 2. El gate detecta de verdad (verificación del modo de fallo)

Se eliminó a propósito un objeto del Object Repository referenciado por un script:

```
  ✗ TC02 - Transferencia por Web: findTestObject('Web/transfer_success') no existe en el Object Repository.
❌ Gate FALLA: 1 problema(s) de integridad.
exit=1
```

Restaurado el objeto, el gate vuelve a pasar (exit 0). **Un gate que nunca falla no prueba nada:**
por eso se verifica también su modo de fallo.

## Cómo regenerar

```bash
python3 tools/validate_katalon.py         # exit 0 si el proyecto está íntegro
```

## Por qué este validador aporta valor real

En la práctica los proyectos Katalon se rompen por **referencias colgadas** (una suite apunta a un
caso borrado, un script a un objeto renombrado), por **variables no declaradas** y por **secretos
hardcodeados** — errores que sólo aparecen al ejecutar, y que aquí se detectan en cada commit sin
necesidad de licencia.
