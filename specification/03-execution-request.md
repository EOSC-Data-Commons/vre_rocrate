# 3. Execution request

The root Dataset MUST identify one tool via `mainEntity`. File-based tools are also aggregated via `hasPart`. Associated input files MUST be aggregated; scalar values MUST be reachable via `mentions`. Source datasets SHOULD link to selected files when their membership is known.

## Tool selection

| Pattern | Identifier | Type | Example |
|---|---|---|---|
| Deployed service | Absolute service URI | Service or SoftwareApplication; workflow only if applicable | OSCAR, CernBox, VIP |
| Local artifact | Relative crate path | File plus software/workflow types | Jupyter |
| Remote artifact | Absolute artifact URI | File plus software/workflow types | Galaxy |

The existing `programmingLanguage.identifier` adapter convention and tool `runtimePlatform` deployment URL are retained as a compatibility compromise. A request MUST resolve an unambiguous supported adapter and target (explicit or configured). The dispatcher MUST validate this against its platform registry. These properties do not constitute a formal execution environment vocabulary. Actual programming languages and execution technologies will be separated in a later revision.

## Parameter binding

The tool lists its interface using `input` and optionally `output`. `FormalParameter.name` retains the platform-native parameter key; keys MUST be unique among inputs of a tool. `valueRequired` replaces legacy `required`. `defaultValue` MUST represent a genuine reusable tool default, not an execution-specific supplied value.

```json
{"@id":"#input-text","@type":"FormalParameter","name":"simpletext_input","additionalType":"file","valueRequired":true}
```

```json
{"@id":"https://example.org/data/example.txt","@type":"File","name":"example.txt","encodingFormat":"text/plain","exampleOfWork":{"@id":"#input-text"}}
```

```json
{"@id":"#model-value","@type":"PropertyValue","name":"Model","value":"resnet50","exampleOfWork":{"@id":"#input-model"}}
```

The request consumer resolves supplied values by following `exampleOfWork` from the root's input files and scalar values to input parameters declared by the selected tool. If a value is absent, a genuine default MAY be applied; if neither exists for a required parameter, dispatch MUST fail. Optional absent parameters are omitted. False, zero and empty strings are not absent; their validity depends on the native interface.

A parameter accepts at most one supplied value unless `multipleValues` is true and the adapter supports it. Repeated references do not imply ordering. Ordered or structured inputs are deferred until an explicit mapping is agreed. A file MAY satisfy multiple parameters by referencing each. File names MUST NOT be used as the binding key in the revised format. Scalar types MUST be preserved as JSON string, number or boolean; null and arbitrary structured scalar objects are not supported in this draft.

A configuration file not corresponding to a formal input MUST NOT be assigned an invented parameter. Distinguish such auxiliary resources using adapter metadata; ambiguous input candidates MUST be rejected rather than guessed.
