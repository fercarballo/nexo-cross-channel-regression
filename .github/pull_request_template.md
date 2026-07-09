# Pull Request

## Qué resuelve
<!-- Descripción y journey/riesgo que aborda. -->

## Tipo de cambio
- [ ] feat (nuevo journey cross-channel)
- [ ] fix
- [ ] docs
- [ ] chore

## Checklist (Definición de Hecho)
- [ ] `python3 tools/validate_katalon.py` en verde
- [ ] El caso NO duplica cobertura de Selenium / Appium / pruebas de la API
- [ ] Sin URLs, usuarios ni tokens hardcodeados (todo por `GlobalVariable` + entorno)
- [ ] Objetos nuevos en el Object Repository, con selectores estables
- [ ] `traceability.md` actualizado

## Alcance de verificación
- [ ] Verificado con el **validador estático**
- [ ] Verificado ejecutando la suite con **Katalon** (indicar entorno y licencia usada)
