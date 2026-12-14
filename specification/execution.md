# Requests and execution provenance

## Request construction

The root Dataset MUST identify one tool via `mainEntity`. Aggregate executable files and input files with `hasPart`; link scalar inputs and source datasets using `mentions`. Link source datasets to selected files with `hasPart` when membership is known.

| Tool pattern | Identifier | Type |
|---|---|---|
| Deployed service | Absolute URI | Service / software / workflow as appropriate |
| Packaged executable | Relative path | File plus software/workflow types |
| Remote executable | Absolute artifact URI | File plus software/workflow types |

The Dispatcher MUST resolve a supported adapter using the retained `programmingLanguage.identifier` convention and an authorised target using `runtimePlatform` or configured defaults.

## Parameter binding

The tool references formal parameters via `input` and optionally `output`. Input names are unique native parameter keys. `valueRequired` indicates mandatory inputs. `defaultValue` is reserved for genuine reusable defaults.

```json
[
  {"@id":"#input-text","@type":"FormalParameter","name":"text","additionalType":"file","valueRequired":true},
  {"@id":"https://example.org/input.txt","@type":"File","name":"input.txt","exampleOfWork":{"@id":"#input-text"}},
  {"@id":"#input-model","@type":"FormalParameter","name":"model","additionalType":"string","valueRequired":true},
  {"@id":"#model-value","@type":"PropertyValue","name":"model","value":"resnet50","exampleOfWork":{"@id":"#input-model"}}
]
```

Resolve supplied values from root resources through `exampleOfWork` to the selected tool's parameters. Explicit values take precedence over defaults. Reject missing required inputs, ambiguous bindings and unsupported types. Preserve string, number and Boolean values (including zero, false and empty strings); omit absent optional inputs. A parameter accepts one value unless `multipleValues` is true and the adapter supports it. Repeated references do not imply order. A file may bind to multiple parameters. Never infer bindings from filenames or invent parameters for auxiliary files.

## Run provenance

Generate a separate run crate for each attempt, with a distinct stable root `identifier`, `isBasedOn` referencing the original request, and exactly one top-level execution in `mentions`. Copy or rebase relative resource identifiers as needed. Use `CreateAction` for result-producing executions and `UpdateAction` for updates to existing resources, as appropriate.

```mermaid
flowchart LR
    D[Run Dataset] -->|isBasedOn| R[Request]
    D -->|mentions| A[Execution Action]
    A -->|instrument| T[Tool]
    A -->|object| I[Actual inputs]
    A -->|result| O[Actual outputs]
    A -->|edc:runtimeEnvironment| E[Actual runtime]
```

`object` records observed inputs, including applied defaults; `result` records actual outputs, including partial results on failure. Aggregate files via `hasPart` and mention scalar values. Link inputs and outputs to formal parameters via `exampleOfWork` when known. Only the action relationships determine actual input/output roles in a run. Launching an interactive session is not evidence that computation occurred.

| Property | Capture rule |
|---|---|
| `actionStatus` | Schema.org ActiveActionStatus (interim), CompletedActionStatus or FailedActionStatus; verified terminal outcome for final records |
| `startTime`, `endTime` | Actual processing timestamps with offsets, when available; not submission times |
| `identifier`, `url` | Native execution ID and safe job URL when available |
| `agent`, `error` | Responsible agent and sanitised failure summary when known |
| `edc:runtimeEnvironment` | Actual platform and version, distinct from intended runtime |
| `containerImage`, `environment` | Actual container identities/digests and non-sensitive environment values |

Unknown outcomes remain operational records until verified; cancellation and timeout mappings require agreement. Never fabricate missing observations. Preserve immutable tool versions, checksums and sizes when known. Provenance does not itself guarantee reproducibility. Detailed native provenance may be retained as additional resources. Only declare Process Run or Workflow Run profile conformance after version-specific validation.

## Component responsibilities

```mermaid
sequenceDiagram
    participant P as WP5 Request Packager
    participant D as WP6 Dispatcher
    participant E as Execution Platform
    participant W as WP4 Metadata Warehouse
    P->>D: Immutable request crate
    D->>E: Validate inputs and submit execution
    E-->>D: Native ID, observations and results
    D->>D: Construct derived run crate
    D->>W: Deposit run crate
```

WP5 constructs requests; WP6 resolves adapters and normalises provenance; execution platforms supply authoritative observations; WP4 preserves identifiers and lineage. These responsibilities are proposed. Platform API availability must be verified, particularly for interactive sessions and transfers.
