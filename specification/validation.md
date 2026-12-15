# Validation and migration

Validation is layered: JSON syntax, RO-Crate 1.1 structure, JSON-LD expansion, local application constraints and platform-specific dispatch checks. JSON Schema can validate serialisation; SHACL or graph-aware code is needed for relationships and cross-entity constraints. This draft specifies checks but does not ship a normative validator.

| ID | Check | Severity |
|---|---|---|
| V01 | One metadata descriptor and one root; descriptor about points to root | Error |
| V02 | Unique entity IDs; local references resolve; external vocabulary/profile references may remain external | Error |
| V03 | Root has required descriptive metadata and exactly one main tool | Error |
| V04 | Input/output references resolve to FormalParameter entities; input native keys unique | Error |
| V05 | Supplied values bind to declared parameters; required inputs have valid value or default | Error (request) |
| V06 | Parameter multiplicity and adapter types valid; no unsupported structured values | Error |
| V07 | Local file paths are safe and physically present; external URLs meet policy | Error |
| V08 | Run root links original request and exactly one top-level action; action instrument matches selected tool | Error |
| V09 | Actual object/result references resolve and are appropriately aggregated or mentioned | Error |
| V10 | Status known; timestamps well formed and ordered when present | Error |
| V11 | No secrets in any graph entity, logs or metadata | Error |
| V12 | Missing immutable version, digest, measured size or runtime version | Warning |
| V13 | Declared external profile passes its own version-specific validation | Error |

## Security and privacy

The dispatcher MUST treat all crate metadata and tool configuration as untrusted. Resolve downloads using approved schemes, destinations and redirect policies; prevent SSRF, unsafe archive extraction, path traversal and resource exhaustion. Do not execute arbitrary commands supplied by raw metadata. Restrict adapters and runtime endpoints to authorised configurations. Apply size limits to metadata and downloaded data. Credentials MUST be obtained through the execution platform's secure mechanism, never from the crate. Strip bearer tokens, signed URL secrets, passwords and sensitive identifiers from persisted provenance; protected resources may require access-controlled references. Never bypass data access restrictions to make a run reproducible.

## Acceptance tests

Positive cases: service with file and scalar inputs; local notebook without inputs; remote workflow with one file; VIP with three independent inputs; completed run with output; failed run without output. Negative cases: missing required value, unresolved parameter reference, repeated value on single-valued parameter, unknown adapter, invalid relative path, missing original request identifier, inconsistent timestamps and secret-bearing metadata. Test migration separately from revised profile validation.

## Legacy compatibility

| Existing convention | Revised convention |
|---|---|
| `required` | `valueRequired` |
| Launch value stored in `defaultValue` | File/PropertyValue linked using `exampleOfWork` |
| File name equals native parameter key | Actual filename, explicit binding |
| Disconnected source dataset | Root mentions dataset; dataset hasPart selected files |
| Fixed `#tool-metadata` entity | Explicit `edc:toolMetadata` reference |
| All tools typed as workflow | Appropriate software/service/workflow types |
| Service in root hasPart | Service contextual via mainEntity |
| No run action | Separate derived run crate |

During migration, legacy `defaultValue` can be interpreted as a supplied value only in a documented legacy mode. Its intent cannot be inferred in general. Revised bindings take precedence; conflicting legacy values MUST be reported. If both required flags exist and disagree, reject the request. Name matching may be used only as an explicit legacy fallback when unambiguous. OSCAR and CernBox examples do not contain enough information to infer every file binding; require an adapter mapping or producer correction. Do not manufacture a parameter for a file merely because it appears in hasPart.
