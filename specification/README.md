# EOSC Data Commons — Execution Request and Run RO-Crate

**Version:** 0.1.0-draft | **Status:** proposed WP5/WP6 application profile

The profile defines a common RO-Crate 1.1 exchange format for launching tools and recording execution provenance. It supports deployed services (OSCAR, CernBox, VIP), packaged executables (Jupyter) and remote workflow artifacts (Galaxy).

| Variant | Purpose |
|---|---|
| Request | One selected tool, intended runtime and supplied inputs; immutable after submission. |
| Run | One actual execution attempt, linked to the original request by `isBasedOn`. |

## Specification

- [Information model](schema.md): complete entity dictionary, relationships and JSON-LD context.
- [Requests and execution provenance](execution.md): binding rules, execution lifecycle and component responsibilities.
- [Validation and migration](validation.md): acceptance rules, security and legacy compatibility.

## Examples

[Request](examples/request/ro-crate-metadata.json) · [Completed run](examples/completed-run/ro-crate-metadata.json) · [Failed run](examples/failed-run/ro-crate-metadata.json)

Examples contain illustrative URLs and observations, not executable fixtures. MUST, SHOULD and MAY express proposed local obligations. External profile conformance must be validated independently. Detailed step provenance, structured/ordered parameter values and machine-readable validators are outside this revision.

## References

- [RO-Crate 1.1](https://www.researchobject.org/ro-crate/specification/1.1/)
- [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/)
- [Bioschemas FormalParameter](https://bioschemas.org/profiles/FormalParameter/1.0-RELEASE) and [ComputationalWorkflow](https://bioschemas.org/profiles/ComputationalWorkflow/)
- [Process Run Crate 0.5](https://www.researchobject.org/workflow-run-crate/profiles/0.5/process_run_crate/) and [Workflow Run Crate 0.5](https://www.researchobject.org/workflow-run-crate/profiles/0.5/workflow_run_crate/) — RO-Crate 1.1 baseline
- [Workflow Run vocabulary](https://w3id.org/ro/terms/workflow-run)
- [EDC execution environment vocabulary](https://github.com/EOSC-Data-Commons/execution-environment)

The draft is inferred from five example crates, not production code. Namespace, adapter mapping, cancellation handling, and external profile eligibility require agreement. Formal validation has not been performed.
