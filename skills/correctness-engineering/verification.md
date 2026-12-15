# Choose evidence by failure mode

Use the cheapest check that can detect the suspected fault. Escalate when important uncertainty remains. Adapted from [Cindy Sridharan's chart in Tan's talk](https://youtu.be/O_zcc6Xl12g?t=741).

| Risk | Candidate evidence |
|---|---|
| Local behavior or recurring defect | Unit, component, functional, regression or smoke tests |
| Forbidden dependencies or dangerous patterns | Types, lint and static analysis |
| Input space and state sequences | Property-based tests, fuzzing, or model checking for critical interleavings. Use formal verification for precise high-value claims with explicit assumptions. |
| Weak tests | Coverage to find unvisited paths, mutation testing to find assertions that miss changed behavior |
| Boundaries and deployment | Contract, integration and configuration tests. Compare traffic or shadow read-only requests in an authorized environment. |
| User journey | Acceptance, usability and UI tests, screenshots or traces of the affected flow |
| Performance and resource exhaustion | Benchmarks, load and soak tests, profiling |
| Security | Threat modeling and authorized security review |
| Release exposure | Canary rollout, feature flags, traffic shaping, monitoring and exception tracking |
| Post-release uncertainty | Logs, tracing, real-user metrics, audits, controlled experiments, on-call feedback and recovery exercises |

These are options. Production experiments, traffic duplication and deployment require separate authorization. Never replay writes against live systems as a test.
