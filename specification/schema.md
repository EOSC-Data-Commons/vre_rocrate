# Information model

`1` means required single value; `?` means zero or one; `*` means zero or more; `+` means one or more. A reference is an object containing `@id`. Every entity MUST have a unique `@id` and an appropriate `@type`. Types may be arrays. Cardinalities below apply per entity unless otherwise stated. Scalar strings are not entity references.

```mermaid
classDiagram
    direction TB
    class MetadataDescriptor
    class RootDataset
    class Tool
    class ComputerLanguage
    class FormalParameter
    class File
    class PropertyValue
    class SourceDataset
    class ToolMetadata
    class Execution
    class RuntimeEnvironment
    class ContainerImage
    class Agent
    class Publisher
    class License
    MetadataDescriptor "1" --> "1" RootDataset : about
    RootDataset --> "1" Tool : mainEntity
    RootDataset --> "0..1" Tool : hasPart if File
    RootDataset --> "0..*" File : hasPart
    RootDataset --> "0..*" PropertyValue : mentions
    RootDataset --> "0..*" SourceDataset : mentions
    RootDataset --> "0..1" Execution : mentions
    RootDataset --> "0..1" RootDataset : isBasedOn
    Tool --> "0..1" ComputerLanguage : programmingLanguage
    Tool --> "0..*" FormalParameter : input
    Tool --> "0..*" FormalParameter : output
    Tool --> "0..1" ToolMetadata : edc_toolMetadata
    File --> "0..*" FormalParameter : exampleOfWork
    PropertyValue --> "0..*" FormalParameter : exampleOfWork
    SourceDataset --> "0..*" File : hasPart
    Execution --> "1" Tool : instrument
    Execution --> File : object or result
    Execution --> PropertyValue : object or result
    Execution --> "0..1" Agent : agent
    Execution --> "0..1" RuntimeEnvironment : edc_runtimeEnvironment
    Execution --> ContainerImage : containerImage
    Execution --> PropertyValue : environment
    RootDataset --> Agent : creator
    Tool --> Agent : creator
    Tool --> Publisher : sdPublisher
    RootDataset --> License : license
    Tool --> License : license
    File --> License : license
```

The model distinguishes an **execution request**, which declares an intended tool, target and bound inputs, from a **run record**, which captures an actual execution attempt. See [Execution requests and environments](./execution-environment.md) and [Execution provenance](./provenance.md).

## Entity dictionary

| Entity | Type(s) | Properties (range and cardinality) |
|---|---|---|
| Metadata descriptor | CreativeWork | `@id` = `ro-crate-metadata.json`; `about` Root 1; `conformsTo` RO-Crate 1.1 reference 1 |
| Root | Dataset | `@id` = `./`; `name` text 1; `description` text 1; `datePublished` ISO date/time 1; `license` reference 1; `creator` Agent ?; `mainEntity` Tool 1; `hasPart` data entities *; `mentions` contextual entities *; `isBasedOn` original request reference (run 1, request absent); `conformsTo` profile references *; `identifier` stable URI 1 |
| Tool | SoftwareApplication, SoftwareSourceCode, ComputationalWorkflow and/or Service; File when an artifact | `name` text 1; `description` text 1; `version` text ?; `dateCreated` date ?; `conformsTo` profile references *; `runtimePlatform` URL text ?; `programmingLanguage` Language ?; `encodingFormat` media type ?; `input`, `output` parameter references *; `creator`, `sdPublisher`, `license` references ?; `edc:toolMetadata` reference ? |
| Language | ComputerLanguage | `name` text 1; `identifier` URI text 1; `url` URL ? |
| Parameter | FormalParameter | `name` native key 1; `identifier` native key ?; `description` text ?; `additionalType` text or type reference 1; `valueRequired` boolean 1 (inputs), ? (outputs); `defaultValue` scalar or entity reference ?; `encodingFormat` text/reference ?; `multipleValues` boolean ? |
| Data file | File | `name` text 1; `url` URL ?; `encodingFormat` media type ?; `contentSize` text ?; `sha256` hex text ?; `license` reference ?; `exampleOfWork` parameter references * |
| Scalar value | PropertyValue | `name` text 1; `value` string/number/boolean 1; `exampleOfWork` parameter references * |
| Source dataset | Dataset | `name` text 1; `description` text ?; `hasPart` known member file references * |
| Tool metadata | Thing | `edc:rawMetadata` JSON object 1 |
| Execution | CreateAction or UpdateAction | `name` text 1; `identifier` native execution ID ?; `instrument` Tool 1; `object`, `result` data references *; `agent` reference ?; `startTime`, `endTime` ISO timestamps ?; `actionStatus` status reference 1; `error` text ?; `url` URL ?; `edc:runtimeEnvironment` reference ?; `containerImage`, `environment` references * |
| Runtime environment | SoftwareApplication | `name` text 1; `version` text ?; `url` URL ? |
| Container image | ContainerImage | `name` text 1; `additionalType` type reference ?; `registry`, `tag`, `sha256` text ? |
| Agent / creator | Person or Organization (software agent may be SoftwareApplication) | `name` text 1; `identifier` text/reference ? |
| Publisher | Organization | `name` text 1; `url` URL ? |
| License | CreativeWork | `name` text 1; `description` text ? |

A service is contextual, not a file data entity: it remains linked by `mainEntity` but SHOULD NOT appear in `hasPart`. This deliberately corrects the legacy aggregation convention. `File` aliases MediaObject in RO-Crate. A physical file MUST have a relative crate path; an external file MAY have an absolute URI. Source datasets may identify only the known selected members, not an exhaustive inventory.

## Input parameters and bindings

Tool inputs are defined as `FormalParameter` entities and linked to supplied `File` or `PropertyValue` entities through `exampleOfWork`. Parameter definitions, value binding, validation, and handling of required and optional inputs are specified in [Input parameters and bindings](./inputs.md).

## Execution requests and environments

The root Dataset MUST reference one selected tool through `mainEntity`. The intended adapter and execution target are described through the Tool's `programmingLanguage` and `runtimePlatform` properties, respectively, or resolved using authorised Dispatcher defaults. Tool-specific configuration MAY be linked through `edc:toolMetadata`. These properties describe the **requested** execution, not the environment observed during a run.

Tool identification, request construction, adapter selection, target validation, and the limits of the environment model are specified in [Execution requests and environments](./execution-environment.md).

## Execution provenance

A run RO-Crate MUST identify the original request through the root Dataset's `isBasedOn` and record the actual execution attempt as an `Execution` action in `mentions`. Its `instrument`, `object`, and `result` relationships capture the tool and observed inputs and outputs. `edc:runtimeEnvironment`, `containerImage`, and `environment` describe the actual runtime when known, rather than the intended target from the request.

Run construction, status and time capture, input/output provenance, and validation are specified in [Execution provenance](./provenance.md).

## JSON-LD context

Use the base context, run vocabulary when needed, and project extensions. The namespace below is illustrative and MUST be replaced with an approved persistent namespace before deployment.

```json
{
  "@context": [
    "https://w3id.org/ro/crate/1.1/context",
    "https://w3id.org/ro/terms/workflow-run/context",
    {
      "edc": "https://example.org/edc/terms#",
      "edc:rawMetadata": {"@id":"edc:rawMetadata","@type":"@json"}
    }
  ]
}
```

`edc:toolMetadata` links a tool to opaque configuration (`edc:rawMetadata`, a JSON literal). `edc:runtimeEnvironment` links an action to the actual runtime.

`additionalType` tokens such as `file` and `string`, `ComputerLanguage.identifier` for adapter selection and `runtimePlatform` as a URL literal are retained compatibility conventions. Declare a versioned project profile on the root only once published; the descriptor continues to declare RO-Crate 1.1.

## Related specifications

- [Input parameters and bindings](./inputs.md)
- [Execution requests and environments](./execution-environment.md)
- [Execution provenance](./provenance.md)
