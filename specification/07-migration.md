# 7. Migration and integration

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

```mermaid
sequenceDiagram
    participant P as WP5 Request Packager
    participant D as WP6 Dispatcher
    participant E as Execution Platform
    participant W as WP4 Metadata Warehouse
    P->>D: Immutable request RO-Crate
    D->>D: Validate and resolve inputs
    D->>E: Submit authorised execution
    E-->>D: Native execution identifier
    E-->>D: Observed status, inputs, outputs, runtime
    D->>D: Normalise provenance
    D->>W: Deposit derived run RO-Crate
```

WP5 owns request construction and tool metadata. WP6 owns adapter resolution, actual execution capture and provenance normalisation. The execution platform is authoritative for runtime observations. WP4 preserves request/run identifiers and relationships. Responsibilities are proposed and require agreement between work packages.

Platform integration priorities: Galaxy invocation/history/output datasets; VIP pipeline execution records; OSCAR service invocations and outputs; CernBox transfer records; Jupyter launch versus actual notebook execution. Availability and detail of these interfaces require platform-specific verification.
