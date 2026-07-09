# Empezar aquí

## En qué orden leer

1. **[README.md](../README.md)** — qué es y el estado de verificación.
2. **[01-journeys-y-alcance.md](01-journeys-y-alcance.md)** — los tres journeys y, sobre todo, qué NO cubre este repo.
3. **[architecture/containers.md](architecture/containers.md)** — cómo está armado el proyecto Katalon.
4. **[adr/](adr/)** — por qué Katalon, por qué sólo smoke, y por qué un validador propio.
5. **[quality/test-strategy.md](quality/test-strategy.md)**.

## Validar el proyecto (sin licencia, en 1 paso)

```bash
python3 tools/validate_katalon.py
```

## Ejecutar la suite (requiere Katalon)

Ver **[runbooks/local-setup.md](runbooks/local-setup.md)**.

## ¿Un término no te suena?

Test Object, Object Repository, perfil, KRE, smoke… están en
**[learning/glossary.md](learning/glossary.md)**.
