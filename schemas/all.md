```mermaid
classDiagram
    direction TB

    namespace Packaging {
        class MetadataDescriptor {
            «CreativeWork»
            string @id
            URI conformsTo
        }

        class RootDataset {
            «Dataset»
            string @id
            string name
            string description
            datetime datePublished
            URI[] conformsTo
        }
    }

    namespace ToolDescription {
        class Tool {
            «Software or Workflow or Service»
            string @id
            string identifier
            string name
            string description
            string version
            date dateCreated
            URI conformsTo
            URL runtimePlatform
            string encodingFormat
        }

        class ComputerLanguage {
            string @id
            string identifier
            string name
            URL url
        }

        class FormalParameter {
            string @id
            string identifier
            string name
            string description
            string additionalType
            boolean valueRequired
            string encodingFormat
            Any defaultValue
        }

        class ToolMetadata {
            «Thing»
            string @id
            object rawMetadata
        }
    }

    namespace DataResources {
        class File {
            URI @id
            string name
            URL url
            string encodingFormat
            integer contentSize
            string sha256
        }

        class PropertyValue {
            string @id
            string name
            Any value
        }

        class SourceDataset {
            «Dataset»
            URI @id
            string name
            string description
        }
    }

    namespace ExecutionProvenance {
        class Execution {
            «CreateAction or UpdateAction»
            string @id
            string identifier
            string name
            string description
            datetime startTime
            datetime endTime
            URI actionStatus
            string error
            URL url
        }

        class RuntimeEnvironment {
            «SoftwareApplication»
            URI @id
            string name
            string version
            URL url
        }

        class ContainerImage {
            string @id
            URI additionalType
            string name
            string registry
            string tag
            string sha256
        }

        class ExecutionAgent {
            «Person or Organization»
            string @id
            string name
            URI identifier
        }
    }

    namespace AdministrativeMetadata {
        class Creator {
            «Person or Organization»
            string @id
            string name
        }

        class Publisher {
            «Organization»
            string @id
            string name
            URL url
        }

        class License {
            «CreativeWork»
            string @id
            string name
            string description
        }
    }

    MetadataDescriptor "1" --> "1" RootDataset : about

    RootDataset "1" --> "1" Tool : mainEntity
    RootDataset "1" --> "1" Tool : hasPart
    RootDataset "1" --> "0..*" File : hasPart
    RootDataset "1" --> "0..*" PropertyValue : mentions
    RootDataset "1" --> "0..*" SourceDataset : mentions
    RootDataset "1" --> "0..*" Execution : mentions

    RootDataset "0..*" --> "0..1" RootDataset : isBasedOn

    Tool "1" --> "0..1" ComputerLanguage : programmingLanguage
    Tool "1" --> "0..*" FormalParameter : input
    Tool "1" --> "0..*" FormalParameter : output
    Tool "1" --> "0..1" ToolMetadata : edc_toolMetadata

    File "0..*" --> "0..*" FormalParameter : exampleOfWork
    PropertyValue "0..*" --> "1" FormalParameter : exampleOfWork
    SourceDataset "0..*" --> "0..*" File : hasPart

    Execution "0..*" --> "1" Tool : instrument
    Execution "0..*" --> "0..*" File : object
    Execution "0..*" --> "0..*" PropertyValue : object
    Execution "0..*" --> "0..*" File : result
    Execution "0..*" --> "0..*" PropertyValue : result

    Execution "0..*" --> "0..1" ExecutionAgent : agent
    Execution "0..*" --> "0..1" RuntimeEnvironment : edc_runtimeEnvironment
    Execution "0..*" --> "0..*" ContainerImage : containerImage
    Execution "1" --> "0..*" PropertyValue : environment

    RootDataset --> Creator : creator
    RootDataset --> License : license
    Tool --> Creator : creator
    Tool --> Publisher : sdPublisher
    Tool --> License : license
    File --> License : license

    note for Tool "File type when tool is an executable artifact"
    note for FormalParameter "defaultValue contains genuine defaults"
    note for Execution "Records actual execution provenance"

```
