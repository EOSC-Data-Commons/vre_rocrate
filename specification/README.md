# EOSC Data Commons — Execution Request and Run RO-Crate

**Version:** 0.1.0-draft · **Status:** proposed application profile, for WP5/WP6 review · **Date:** 2026-12-14

This specification defines a common exchange model between the Request Packager (WP5), Dispatcher (WP6), execution platforms and Metadata Warehouse (WP4). It extends the existing RO-Crate 1.1 representation with explicit parameter bindings and retrospective execution provenance, without replacing the root Dataset or introducing a mandatory request Action.

## Documents

| Document | Scope |
|---|---|
| [01 — Scope and conformance](01-scope.md) | Profile boundaries, normative language, standards |
| [02 — Information model](02-information-model.md) | Full entity dictionary, relationships and Mermaid diagram |
| [03 — Execution requests](03-execution-request.md) | Tool identification, parameter binding, source data |
| [04 — Execution provenance](04-execution-provenance.md) | Runs, status, outputs, runtime, lineage |
| [05 — Vocabulary and context](05-vocabulary.md) | Standard terms and draft extensions |
| [06 — Validation and security](06-validation.md) | Validation rules and acceptance checks |
| [07 — Migration and integration](07-migration.md) | Legacy compatibility and component responsibilities |
| [08 — Worked examples](08-examples.md) | Complete JSON-LD request, successful and failed runs |
| [09 — References and decisions](09-references.md) | Versioned standards and outstanding decisions |

Machine-readable examples are in [`examples/`](examples/). The draft extension namespace is illustrative and must be replaced with an approved persistent namespace before publication. No public project profile URI or formal external profile conformance is asserted by these examples.
