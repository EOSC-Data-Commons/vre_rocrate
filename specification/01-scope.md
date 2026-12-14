# 1. Scope and conformance

The profile represents a single selected tool and its execution inputs, and optionally the retrospective record of an execution attempt. It covers deployed services (OSCAR, CernBox, VIP), packaged executables (Jupyter) and remotely referenced workflow artifacts (Galaxy). These categories reflect supplied examples, not exhaustive platform capabilities.

## Normative language

MUST, SHOULD and MAY express proposed local profile obligations (RFC 2119/8174). They are not claims about obligations in external standards. Cardinalities refer to this application profile. A compliant producer MUST additionally satisfy RO-Crate 1.1; consumers MUST reject structurally invalid requests before dispatch.

## Profile variants

| Variant | Meaning | Execution records |
|---|---|---|
| Request | Immutable intended launch | None |
| Run | Retrospective record derived from a request | One top-level attempt; additional internal actions may be introduced in a later revision |

Both variants use `ro-crate-metadata.json`, a JSON-LD graph and root Dataset (`./`). The run crate MUST identify the original request by a stable URI using `isBasedOn`. A retry produces another run crate. No planned Action is required. The request remains the authoritative record of intent; the run records actual observations. Missing observations MUST NOT be invented.

## Standards baseline

RO-Crate 1.1 is retained for compatibility. Bioschemas FormalParameter 1.0 supplies the parameter vocabulary; workflow descriptions use an appropriate ComputationalWorkflow profile where applicable. Process Run Crate 0.5 and Workflow Run Crate 0.5 inform the retrospective model. Their versioned profile declarations MUST only be added after independent conformance validation, including inherited requirements. The local profile does not automatically imply conformance to them.

Out of scope: detailed workflow-step tracing, scheduling protocols, authentication exchange, execution environment registry design and machine-readable SHACL/JSON Schema publication. These may be developed independently.
