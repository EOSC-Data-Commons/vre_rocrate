# 8. Worked examples

The examples are complete JSON-LD metadata graphs, using fictional URLs and execution observations. They illustrate the local draft, not validated external profile conformance. Remote artifacts are intentionally illustrative and need not be retrievable.

| Example | Description |
|---|---|
| [Request](examples/request/ro-crate-metadata.json) | Remote Galaxy-like workflow with file and scalar bindings |
| [Completed run](examples/completed-run/ro-crate-metadata.json) | Derived request with actual inputs, output and runtime |
| [Failed run](examples/failed-run/ro-crate-metadata.json) | Independent failed attempt without fabricated results |

The request contains `exampleOfWork` links from data entities to formal parameters. The successful run reuses those definitions and records actual input/output roles through `object` and `result`. The failed run retains the request lineage, terminal status and sanitised error, but does not claim an output. The tool URI is held constant across all three crates. Each root has a distinct stable identifier.

These examples have been checked for JSON syntax and local graph reference integrity only. They are not executable test fixtures or proof of conformance to RO-Crate or Workflow Run RO-Crate.
