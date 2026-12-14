# 5. Vocabulary and JSON-LD context

Use the RO-Crate 1.1 context first, the Workflow Run context second when needed, and an inline project extension last. The illustrative namespace `https://example.org/edc/terms#` is intentionally non-production. Replace it with an approved persistent namespace before deployment. `edc:rawMetadata` is a JSON literal, not a graph of arbitrary undeclared terms.

```json
{
  "@context": [
    "https://w3id.org/ro/crate/1.1/context",
    "https://w3id.org/ro/terms/workflow-run/context",
    {
      "edc": "https://example.org/edc/terms#",
      "rawMetadata": {"@id":"edc:rawMetadata","@type":"@json"},
      "edc:rawMetadata": {"@id":"edc:rawMetadata","@type":"@json"}
    }
  ]
}
```

| Term | Domain → range | Meaning |
|---|---|---|
| `edc:toolMetadata` | Tool → Thing | Links platform-specific tool configuration |
| `edc:rawMetadata` | Thing → JSON literal | Opaque adapter metadata, not necessarily executable instructions |
| `edc:runtimeEnvironment` | Action → SoftwareApplication | Actual runtime instance used for the attempt |

The unprefixed `rawMetadata` alias is provided only for transitional readers; producers SHOULD use a single canonical term. Terms inherited from the base or run context MUST NOT be silently remapped. JSON-LD expansion and term resolution must be verified before publication.

Standard references use `{"@id":"..."}`. `required` is a legacy property, not the canonical parameter flag. `additionalType` values `file` and `string` are retained application tokens for compatibility, not a universal type vocabulary. `runtimePlatform` is a literal URL under the current convention. Use genuine Schema.org or Bioschemas types rather than applying ComputationalWorkflow indiscriminately.

Do not declare an invented project profile URI as published. An approved versioned profile should be described as a CreativeWork and referenced by root `conformsTo` after publication. The metadata descriptor continues to declare the base RO-Crate specification.
