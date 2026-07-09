# nexo-cross-channel-regression

Cross-channel **business-journey smoke suite** for the **Nexo Finanzas** ecosystem, built with
**Katalon Studio**: a small, deliberate set of cases spanning **API**, **Web** and **Mobile**, plus a
**static validator** that guarantees project integrity on every commit.

![CI](https://github.com/fercarballo/nexo-cross-channel-regression/actions/workflows/ci.yml/badge.svg)

> ⚠️ **Fictitious data.**

## Verification status (read first)

| Component | Status |
|---|---|
| **Project integrity** (suites→cases, scripts→objects, variables, XML, secrets) | ✅ **Verified** by an executable validator (7 checks) |
| **Validator failure mode** | ✅ **Verified** (the project is deliberately broken; the gate fails) |
| **Suite execution with Katalon** | 🔴 **Not executed here** — Katalon Runtime Engine requires a **commercial licence** and Studio is a desktop app. Cases, scripts and objects are real; see `docs/runbooks/local-setup.md`. |

No test run is claimed that did not happen.

## In 5 minutes

```bash
python3 tools/validate_katalon.py    # project integrity gate (exit 0/1)
```

## Why Katalon does not duplicate coverage

Selenium owns deep **web** regression. Appium owns deep **mobile** regression. **Katalon owns a small
cross-channel smoke** (3 cases). Duplicating regression would mean double maintenance and two failure
points for the same risk.

| Case | Channel | Verifies |
|---|---|---|
| `TC01` | API | Transfer is created (`201`) and lands `POSTED` |
| `TC02` | Web | User transfers from the portal and sees confirmation |
| `TC03` | Mobile | Wallet shows the authenticated user's balance |

## The validator

Checks on every commit, **without a licence**: well-formed XML · suites referencing existing cases ·
cases with scripts · `findTestObject(...)` resolving · `GlobalVariable.x` declared · no hardcoded
URLs · no secrets.

The full documentation set is in Spanish under [`docs/`](docs/).

## License

MIT — see [`LICENSE`](LICENSE).
