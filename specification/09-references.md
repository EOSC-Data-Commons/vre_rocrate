# 9. References and open decisions

## Normative baseline and informative references

- [RO-Crate 1.1](https://www.researchobject.org/ro-crate/specification/1.1/)
- [RO-Crate 1.1 data entities](https://www.researchobject.org/ro-crate/specification/1.1/data-entities.html)
- [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/)
- [Bioschemas FormalParameter 1.0](https://bioschemas.org/profiles/FormalParameter/1.0-RELEASE)
- [Bioschemas ComputationalWorkflow](https://bioschemas.org/profiles/ComputationalWorkflow/)
- [Process Run Crate 0.5](https://www.researchobject.org/workflow-run-crate/profiles/0.5/process_run_crate/)
- [Workflow Run Crate 0.5](https://www.researchobject.org/workflow-run-crate/profiles/0.5/workflow_run_crate/)
- [Workflow Run RO-Crate vocabulary](https://w3id.org/ro/terms/workflow-run)
- [Schema.org Action](https://schema.org/Action)
- [SHACL](https://www.w3.org/TR/shacl/)
- [EOSC Data Commons execution environment vocabulary](https://github.com/EOSC-Data-Commons/execution-environment)

Version 0.5 run profiles are selected because they use the RO-Crate 1.1 baseline; newer versions may require a newer base specification. The local application profile is distinct from these external profiles.

## Decisions requiring review

| Decision | Draft choice |
|---|---|
| Persistent project namespace/profile URI | Not assigned; examples use example.org |
| Request identity | Stable root identifier plus derived run isBasedOn |
| Execution attempt granularity | One top-level attempt per run crate |
| Cancellation and unknown outcomes | No invented terminal status; mapping to be agreed |
| Adapter identity | Retain legacy ComputerLanguage.identifier temporarily |
| Structured/ordered parameter values | Deferred |
| Service classification and run profile eligibility | Validate per operation |
| Formal validator | Separate implementation task |
| Runtime metadata availability | Verify each platform API |

The profile is based on five supplied RO-Crate examples, not inspection of production code. All new constraints are proposed, not claims about existing implementation. The examples use fictional data and execution observations.
