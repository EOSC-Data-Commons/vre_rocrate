# Input parameters and bindings

## Parameter definitions

The selected tool MUST declare its accepted inputs through `input` references to `FormalParameter` entities. Each parameter MUST have a unique `@id`, `@type` = `FormalParameter`, a `name` containing the native tool or adapter key, an `additionalType`, and a Boolean `valueRequired`. Input names MUST be unique within the selected tool. `identifier` MAY retain a separate native key; `description`, `encodingFormat`, `multipleValues` and `defaultValue` are optional.

| Property | Requirement | Meaning |
|---|---|---|
| `name` | Required | Unique native input parameter key |
| `additionalType` | Required | Parameter kind as text or type reference, e.g. `file`, `string` |
| `valueRequired` | Required | Whether a supplied value or usable default is required |
| `identifier` | Optional | Additional native parameter identifier |
| `description` | Optional | Human-readable parameter description |
| `encodingFormat` | Optional | Expected data format as text or reference |
| `multipleValues` | Optional | Allows multiple bindings when true and supported by the adapter |
| `defaultValue` | Optional | Genuine reusable scalar default or entity reference |

The `additionalType` tokens such as `file` and `string` are retained compatibility conventions, not a fully specified data-type vocabulary. `encodingFormat` describes a format when known; it does not by itself establish file compatibility. The same `FormalParameter` entity type defines outputs, referenced separately through the tool's `output` property; `valueRequired` is optional for outputs.

## Request construction and parameter binding

The root `Dataset` MUST identify exactly one tool via `mainEntity`. It MUST aggregate selected input files through `hasPart` and link scalar inputs through `mentions`. Source datasets MAY be linked through `mentions`, with their known selected files linked through `hasPart`.

The tool's `input` references define the accepted parameters. Supplied `File` and `PropertyValue` entities bind to these definitions through `exampleOfWork`. An external file MAY have an absolute URI and a download `url`; a physical file packaged inside a crate MUST have a relative crate path. Scalar `PropertyValue.value` MUST be a string, number, or Boolean.

```mermaid
flowchart LR
    R[Root Dataset] -->|mainEntity| T[Tool]
    T -->|input| P[FormalParameter]
    R -->|hasPart| F[File]
    R -->|mentions| V[PropertyValue]
    F -->|exampleOfWork| P
    V -->|exampleOfWork| P
```

```json
[
  {"@id":"#tool","@type":"SoftwareApplication","name":"Example tool","description":"Processes text","input":[{"@id":"#input-text"},{"@id":"#input-model"}]},
  {"@id":"#input-text","@type":"FormalParameter","name":"text","additionalType":"file","valueRequired":true},
  {"@id":"https://example.org/input.txt","@type":"File","name":"input.txt","url":"https://example.org/input.txt","exampleOfWork":{"@id":"#input-text"}},
  {"@id":"#input-model","@type":"FormalParameter","name":"model","additionalType":"string","valueRequired":true},
  {"@id":"#model-value","@type":"PropertyValue","name":"model","value":"resnet50","exampleOfWork":{"@id":"#input-model"}}
]
```

This is a graph fragment: the containing crate additionally MUST declare the metadata descriptor, root dataset and other required entities and properties defined by the shared RO-Crate specification.

## Binding resolution and validation

The Dispatcher MUST resolve supplied values from the root resources through `exampleOfWork` to the selected tool's declared parameters. Explicit supplied values take precedence over `defaultValue`. It MUST reject missing required inputs, ambiguous bindings and unsupported parameter types. Missing optional inputs without defaults MUST be omitted, not replaced with invented values.

A parameter accepts one value unless `multipleValues` is true and the selected adapter supports multiple values. Repeated bindings do not imply order. A file MAY bind to multiple parameters. Bindings MUST NOT be inferred from filenames, and auxiliary files MUST NOT create implicit parameters.

Scalar values MUST retain their JSON types, including `0`, `false` and the empty string. A missing value is distinct from an explicitly supplied empty string. The implementation SHOULD validate `encodingFormat` when authoritative format metadata is available, but SHOULD NOT infer guaranteed compatibility from a generic type such as `File`.

## Execution provenance

A run crate MAY reuse the same `FormalParameter` definitions and `exampleOfWork` links when recording actual inputs. The execution action's `object` relationships identify observed inputs, including applied defaults; `result` relationships identify actual outputs. Only the execution action determines whether a resource was used as an input or produced as an output. The original request does not, by itself, prove that execution occurred.

## References

- [Shared WP5/WP6 RO-Crate information model](https://github.com/EOSC-Data-Commons/vre_rocrate/tree/feature/add_schema_diagrams/specification)
- [RO-Crate 1.1](https://www.researchobject.org/ro-crate/1.1/)
