# Definición de Hecho (Definition of Done)

Checklist del Pull Request.

- [ ] **Íntegro:** `python3 tools/validate_katalon.py` en verde.
- [ ] **No duplica:** el caso no repite cobertura de Selenium, Appium ni de las pruebas de la API.
- [ ] **Sin secretos:** ninguna URL, usuario ni token hardcodeado; todo por `GlobalVariable` + entorno.
- [ ] **Objetos:** los nuevos localizadores respetan el contrato compartido (ADR-003).
- [ ] **Suite:** el caso está enlazado en `Test Suites/`.
- [ ] **Trazable:** `traceability.md` actualizado.
- [ ] **Documentado:** README/docs afectados; ADR si hubo una decisión con alternativas.
- [ ] **Honesto:** la evidencia declara si se **validó** el proyecto o si además se **ejecutó** la
      suite con Katalon (indicando entorno y licencia).

## Por qué el último punto

Validar la integridad **no** es ejecutar la suite. Confundir ambas cosas invalidaría toda la evidencia
del portfolio.
