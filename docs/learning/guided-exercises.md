# Ejercicios guiados

## 1. (Fácil) Romper el proyecto y ver el gate en acción

```bash
mv "Object Repository/Web/transfer_success.rs" /tmp/
python3 tools/validate_katalon.py    # debe fallar con exit 1 y señalar el objeto
mv /tmp/transfer_success.rs "Object Repository/Web/"
```

Probá también: borrar una `GlobalVariable` del perfil, o escribir `http://localhost` en un script.
**Un gate que nunca falla no prueba nada.**

## 2. (Fácil) Agregar una comprobación al validador

Sumá una regla: *"todo Test Case debe tener al menos un tag"*. Implementala en
`tools/validate_katalon.py`, verificá que pasa, y después rompé un `.tc` para ver que falla.

## 3. (Media) Un cuarto journey cross-channel

Antes de escribirlo, respondé la Definición de Listo: ¿es un journey completo? ¿su fallo frena el
despliegue? ¿lo cubre ya otro repositorio? Si pasa el filtro:

1. Creá el `.tc` y su `Script.groovy`.
2. Agregá los objetos que necesites.
3. Enlazalo en la suite y actualizá `traceability.md`.
4. Corré el validador.

## 4. (Avanzada) Journey que combina canales

Transferir por **web** y verificar el saldo resultante por **API**. Es el hueco documentado en
`traceability.md` y el mayor valor que puede aportar Katalon: nadie más cruza canales.

## 5. (Avanzada) Ejecutar la suite de verdad

Conseguí una licencia de KRE (o usá Studio), levantá los SUT y ejecutá. Documentá el resultado en
`evidence/` indicando **explícitamente** que fue una ejecución real.
