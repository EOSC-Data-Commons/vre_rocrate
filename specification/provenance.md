# Execution provenance

## Run crate construction

Generate a separate run RO-Crate for each execution attempt. Each run crate MUST have a distinct, stable root `identifier`, MUST reference the original request through `isBasedOn`, and MUST identify exactly one top-level execution action in the root Dataset's `mentions`. Copy or rebase relative resource identifiers as needed.

Use `CreateAction` for result-producing executions and `UpdateAction` for updates to existing resources, as appropriate. The action MUST reference the executed tool through `instrument`.

```mermaid
flowchart LR
    D[Run Dataset] -->|isBasedOn| R[Original request]
    D -->|mentions| A[Execution action]
    A -->|instrument| T[Tool]
    A -->|object| I[Actual inputs]
    A -->|result| O[Actual outputs]
    A -->|edc:runtimeEnvironment| E[Actual runtime]
```

## Input and output provenance

`object` records observed inputs, including applied defaults; `result` records actual outputs, including partial results on failure. Aggregate files via `hasPart` and mention scalar values. Link inputs and outputs to the tool's `FormalParameter` entities through `exampleOfWork` when known, following [Input parameters and bindings](./inputs.md).

Only the action's `object` and `result` relationships determine actual input and output roles in a run. Launching an interactive session is not evidence that computation occurred.

## Execution status and environment capture

| Property | Capture rule |
|---|---|
| `actionStatus` | Schema.org `ActiveActionStatus` (interim), `CompletedActionStatus` or `FailedActionStatus`; final records require a verified terminal outcome. |
| `startTime`, `endTime` | Actual processing timestamps with offsets, when available; not submission times. |
| `identifier`, `url` | Native execution ID and safe job URL when available. |
| `agent`, `error` | Responsible agent and sanitised failure summary when known. |
| `edc:runtimeEnvironment` | Actual platform and version, distinct from the intended `Tool.runtimePlatform` recorded in the request. |
| `containerImage`, `environment` | Actual container identities/digests and non-sensitive environment values. |

Unknown outcomes MUST remain operational records until verified; cancellation and timeout mappings require agreement. Missing observations MUST NOT be fabricated. Preserve immutable tool versions, file checksums and sizes when known. Detailed native provenance MAY be retained as additional resources.

Provenance records do not, by themselves, guarantee reproducibility. Only declare Process Run or Workflow Run profile conformance after version-specific validation.

For intended runtime and adapter selection, see [Execution requests and environments](./execution-environment.md).
