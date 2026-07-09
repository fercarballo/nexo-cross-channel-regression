# Definición de Listo (Definition of Ready)

Un caso está **listo para automatizarse acá** cuando:

- [ ] Representa un **journey de negocio completo**, no una validación puntual.
- [ ] Su fallo significaría **"no desplegar"**.
- [ ] **Ningún otro repositorio del ecosistema ya lo cubre** (ver `test-strategy.md`).
- [ ] Los elementos objetivo ya exponen el contrato de testabilidad (`data-testid` / accessibility id).
- [ ] Las URLs, usuarios y credenciales necesarias están definidas como `GlobalVariable`.
- [ ] Los datos ficticios existen en los entornos donde correrá.

Si no cumple los tres primeros puntos, el caso **no va en este repositorio**.
