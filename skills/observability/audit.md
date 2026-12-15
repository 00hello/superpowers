# Read-only observability audit

Use existing code, sanitized fixtures and authorized evidence. No edits, live replays, new collection or external queries beyond scope.

1. Follow one consequential workflow. Map expected transitions, existing signals and the first point at which two failures become indistinguishable. Separate configured instrumentation from evidence actually observed.
2. Can another agent reproduce the diagnosis with a bounded read-only query? Cite the command or source location, evidence, unknowns and access gaps. Check redaction, sampling, cardinality and whether diagnostics can change behavior.
3. For agent-driven operations use [agent-runs.md](agent-runs.md). Can you join a tool attempt to the affected operation, establish progress and identify waste or intervention? Mark unavailable dimensions unknown.
4. Rank up to three gaps by impact and effort. Recommend one smallest change with a healthy control, a simulated failure and an observable pass criterion. When combined with a correctness audit, merge findings into its existing ranking.
