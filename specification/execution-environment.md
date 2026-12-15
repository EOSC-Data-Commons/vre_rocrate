# Execution requests and environments

## Request construction

The root Dataset MUST identify exactly one tool via `mainEntity`. Aggregate executable files and selected input files with `hasPart`; link scalar inputs and source datasets using `mentions`. Link source datasets to selected files with `hasPart` when membership is known.

| Tool pattern | Identifier | Type |
|---|---|---|
| Deployed service | Absolute URI | Service / software / workflow as appropriate |
| Packaged executable | Relative path | File plus software/workflow types |
| Remote executable | Absolute artifact URI | File plus software/workflow types |

A service is contextual, not a file data entity: it remains the `mainEntity` but SHOULD NOT appear in `hasPart`. A packaged executable represented as a `File` MAY appear in `hasPart`.

The request MUST specify the tool and the supplied inputs in accordance with [Input parameters and bindings](./inputs.md). The request SHOULD identify the intended execution target when known.

## Adapter and target selection

The Dispatcher MUST resolve a supported adapter using the retained `programmingLanguage.identifier` convention and an authorised target using `runtimePlatform` or configured defaults.

| Property | Request role |
|---|---|
| `Tool.programmingLanguage` | References the `ComputerLanguage` entity used for adapter selection. |
| `ComputerLanguage.identifier` | Native adapter-selection identifier. |
| `Tool.runtimePlatform` | Intended runtime platform or target, retained as a URL literal for compatibility. |
| `Tool.edc:toolMetadata` | Optional reference to opaque tool-specific configuration in `edc:rawMetadata`. |

`runtimePlatform` expresses the intended environment or target; it does not assert which environment was actually used. The Dispatcher MUST validate the requested adapter and target against its supported and authorised configuration. If no target is provided, an authorised configured default MAY be used.

```mermaid
flowchart LR
    R[Request Dataset] -->|mainEntity| T[Tool]
    T -->|programmingLanguage| L[ComputerLanguage]
    L -->|identifier| A[Dispatcher adapter]
    T -->|runtimePlatform| P[Intended target]
    R -->|hasPart / mentions| I[Bound inputs]
    A --> D[Dispatcher]
    P --> D
    I --> D
```

## Execution-environment scope

The request records the intended execution configuration, not observed runtime provenance. The existing schema does not define a complete, standardised request model for CPU, memory, GPUs, queues, container versions or combinations of runtime components. These requirements MUST NOT be inferred from general classifications unless a compatible adapter-specific contract explicitly defines them.

The proposed Execution Environment Vocabulary may provide more precise environment classifications, but support for those terms in harvested tool metadata and Dispatcher adapters requires separate agreement and validation.

The **actual** runtime, container images and non-sensitive environment values belong to the run record, as specified in [Execution provenance](./provenance.md).
