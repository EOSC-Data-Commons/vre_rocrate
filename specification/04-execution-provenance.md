# 4. Retrospective execution provenance

The Dispatcher SHOULD produce a separate run crate for each execution attempt, preserving the original request. The run root MUST reference the original request's stable identifier through `isBasedOn` and include the execution entity in `mentions`. Its own `identifier` MUST be distinct. Relative IDs copied between crates MUST be rebased or their files copied so their meanings are preserved.

```mermaid
flowchart LR
    R[Original request Dataset]
    D[Run Dataset]
    A[Execution Action]
    T[Tool]
    I[Actual input values]
    O[Actual output values]
    E[Actual runtime]
    D -->|isBasedOn| R
    D -->|mentions| A
    D -->|mainEntity| T
    A -->|instrument| T
    A -->|object| I
    A -->|result| O
    A -->|edc:runtimeEnvironment| E
```

## Action semantics

Use `CreateAction` when executing a process that produces results and `UpdateAction` when updating an existing resource is the principal operation. A launch or transfer is not evidence that scientific computation occurred. Launch-only interactive sessions MAY be represented separately using Schema.org `ActivateAction` in a future local extension; do not claim Process Run Crate conformance for such records without verification.

`instrument` MUST identify the executed tool. `object` identifies observed inputs (including defaults actually applied); `result` identifies actual outputs, not expected outputs. An unsuccessful attempt can have partial results. A successful operation can have no output file. Input/output files are aggregated through root `hasPart`; scalar values are mentioned. `exampleOfWork` links values to corresponding input/output parameters where known. In a run crate, only action `object` and `result` determine actual roles, not root aggregation or parameter bindings alone.

## Status and timestamps

| Status URI (Schema.org) | Interpretation |
|---|---|
| ActiveActionStatus | Execution has started and is still active; optional interim record |
| CompletedActionStatus | Platform confirms completion |
| FailedActionStatus | Platform confirms failure |

A final run record MUST report a verified terminal outcome; if outcome is unknown, the dispatcher MUST retain an operational record without inventing a final run. Cancelled or timed-out jobs require an agreed platform mapping; do not silently classify cancellation as successful. `startTime` and `endTime` are actual processing timestamps with offsets, when available. They MUST NOT be replaced with request publication or dispatch submission times. End time MUST not precede start time. `error` SHOULD contain a sanitised failure summary when known. The platform job/invocation ID SHOULD be retained in `identifier` and a safe job URL in `url` if available.

## Environment and reproducibility

Tool `runtimePlatform` describes intended deployment. `edc:runtimeEnvironment` records the actual platform and version if known. Preserve immutable tool version/commit and container digest when available; branch names and tags alone are mutable. Record container information using the Workflow Run vocabulary (`containerImage`, `ContainerImage`); `environment` references non-sensitive PropertyValue entities. Do not copy secret-bearing environment variables. Record file checksums and byte sizes only if measured or trusted metadata is available. Remote URLs may change or require access; provenance does not guarantee reproducibility.

## Granularity

The first revision records one top-level execution attempt. Process Run Crate 0.5 supplies the baseline pattern; Workflow Run Crate 0.5 adds workflow interface provenance; Provenance Run Crate adds internal workflow-step details. External conformance is a separate validation task. Preserve detailed native provenance when available as an additional data resource rather than inventing unsupported step relationships.
