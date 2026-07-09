#!/usr/bin/env python3
"""
Validador estático del proyecto Katalon.

Katalon Runtime Engine (la ejecución por consola) requiere una licencia comercial, y Katalon Studio
es una aplicación de escritorio. Por eso NO podemos ejecutar la suite en CI. Lo que sí podemos —y
debemos— hacer es verificar de forma automática que el proyecto es **íntegro y consistente**, que es
donde se rompen los proyectos Katalon en la práctica: referencias colgadas, objetos inexistentes,
variables no declaradas y secretos hardcodeados.

Este validador es un *quality gate* real: falla (exit != 0) si el proyecto está roto.

Comprobaciones:
  1. Todos los XML del proyecto están bien formados.
  2. Cada testCaseId de cada Test Suite resuelve a un Test Case existente.
  3. Cada Test Case tiene su Script.groovy.
  4. Cada findTestObject('X') resuelve a un objeto del Object Repository.
  5. Cada GlobalVariable.x usada en los scripts está declarada en el perfil por defecto.
  6. Los scripts no hardcodean URLs (deben usar GlobalVariable).
  7. Los scripts y perfiles no contienen secretos evidentes.
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

XML_SUFFIXES = {".prj", ".tc", ".ts", ".rs", ".glbl"}
SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"""(?i)\b(api[_-]?key|secret|passwd)\s*[:=]\s*['"][^'"]{8,}['"]"""),
]

errors: list[str] = []
checks: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def ok(message: str) -> None:
    checks.append(message)


def xml_files() -> list[Path]:
    return sorted(p for p in ROOT.rglob("*") if p.suffix in XML_SUFFIXES and p.is_file())


def groovy_scripts() -> list[Path]:
    return sorted((ROOT / "Scripts").rglob("Script.groovy"))


def check_xml_well_formed() -> None:
    files = xml_files()
    if not files:
        fail("No se encontró ningún archivo XML del proyecto Katalon.")
        return
    for path in files:
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            fail(f"XML mal formado: {path.relative_to(ROOT)} → {exc}")
    ok(f"{len(files)} archivos XML bien formados")


def check_suites_reference_existing_test_cases() -> list[str]:
    suites = sorted((ROOT / "Test Suites").glob("*.ts"))
    if not suites:
        fail("No hay Test Suites en el proyecto.")
        return []
    referenced: list[str] = []
    for suite in suites:
        try:
            tree = ET.parse(suite)
        except ET.ParseError:
            continue  # ya reportado
        ids = [e.text for e in tree.getroot().iter("testCaseId") if e.text]
        if not ids:
            fail(f"La suite {suite.name} no referencia ningún Test Case.")
        for tc_id in ids:
            referenced.append(tc_id)
            tc_file = ROOT / f"{tc_id}.tc"
            if not tc_file.is_file():
                fail(f"Referencia colgada en {suite.name}: no existe el Test Case '{tc_id}'.")
    ok(f"{len(suites)} suite(s) con {len(referenced)} referencias a Test Cases, todas resueltas")
    return referenced


def check_test_cases_have_scripts() -> None:
    test_cases = sorted((ROOT / "Test Cases").rglob("*.tc"))
    if not test_cases:
        fail("No hay Test Cases en el proyecto.")
        return
    for tc in test_cases:
        relative = tc.relative_to(ROOT / "Test Cases").with_suffix("")
        script = ROOT / "Scripts" / relative / "Script.groovy"
        if not script.is_file():
            fail(f"El Test Case '{relative}' no tiene Script.groovy en {script.relative_to(ROOT)}")
    ok(f"{len(test_cases)} Test Case(s), todos con su Script.groovy")


def check_test_objects_exist() -> None:
    pattern = re.compile(r"findTestObject\(\s*'([^']+)'")
    total = 0
    for script in groovy_scripts():
        for match in pattern.finditer(script.read_text(encoding="utf-8")):
            total += 1
            obj = ROOT / "Object Repository" / f"{match.group(1)}.rs"
            if not obj.is_file():
                fail(f"{script.parent.name}: findTestObject('{match.group(1)}') no existe en el Object Repository.")
    ok(f"{total} referencia(s) a objetos, todas resueltas en el Object Repository")


def declared_global_variables() -> set[str]:
    profile = ROOT / "Profiles" / "default.glbl"
    if not profile.is_file():
        fail("Falta el perfil por defecto Profiles/default.glbl")
        return set()
    tree = ET.parse(profile)
    return {e.text for e in tree.getroot().iter("name") if e.text and e.text != "default"}


def check_global_variables_declared() -> None:
    declared = declared_global_variables()
    used: set[str] = set()
    pattern = re.compile(r"GlobalVariable\.([A-Za-z_][A-Za-z0-9_]*)")
    for script in groovy_scripts():
        used.update(pattern.findall(script.read_text(encoding="utf-8")))
    missing = sorted(used - declared)
    for name in missing:
        fail(f"GlobalVariable.{name} se usa en los scripts pero no está declarada en Profiles/default.glbl")
    unused = sorted(declared - used)
    ok(f"{len(used)} variable(s) global(es) usadas, todas declaradas"
       + (f" (sin usar: {', '.join(unused)})" if unused else ""))


def check_no_hardcoded_urls() -> None:
    pattern = re.compile(r"['\"]https?://")
    for script in groovy_scripts():
        for number, line in enumerate(script.read_text(encoding="utf-8").splitlines(), start=1):
            if pattern.search(line):
                fail(f"{script.parent.name}:{number} URL hardcodeada. Usar GlobalVariable.")
    ok("Ningún script hardcodea URLs (todas por GlobalVariable)")


def check_no_secrets() -> None:
    targets = groovy_scripts() + sorted((ROOT / "Profiles").glob("*.glbl"))
    for path in targets:
        content = path.read_text(encoding="utf-8")
        for pattern in SECRET_PATTERNS:
            if pattern.search(content):
                fail(f"Posible secreto hardcodeado en {path.relative_to(ROOT)}")
    ok(f"{len(targets)} archivo(s) sin secretos hardcodeados")


def main() -> int:
    print("Validación del proyecto Katalon — Nexo Cross Channel\n")
    check_xml_well_formed()
    check_suites_reference_existing_test_cases()
    check_test_cases_have_scripts()
    check_test_objects_exist()
    check_global_variables_declared()
    check_no_hardcoded_urls()
    check_no_secrets()

    for message in checks:
        print(f"  ✓ {message}")

    if errors:
        print("\nErrores encontrados:")
        for message in errors:
            print(f"  ✗ {message}")
        print(f"\n❌ Gate FALLA: {len(errors)} problema(s) de integridad.")
        return 1

    print(f"\n✅ Gate OK: {len(checks)} comprobaciones, proyecto íntegro.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
