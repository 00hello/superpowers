# Agent run evidence

Use existing session summaries, tool statuses and usage reports where available. Do not start recording sessions or export data by default.

- Connect the task or run ID and parent run to each attempt, tool category, target operation ID, elapsed time, outcome and evidence reference. Keep a stable logical operation ID distinct from the agent run and attempt IDs. If IDs conflict, report the gap and avoid joining on timing alone.
- Capture observable decisions, explicit assumptions, checks run, failed or skipped checks, abandoned approaches and human interventions. Exclude private reasoning, raw prompts, tool arguments and outputs.
- Compare progress per attempt against a concrete signal such as a changed failing test or reconciled records. After repeated identical failures with no new evidence, pause retries and change the diagnostic approach. Respect user budgets, tool limits and retry policy. Stop before exceeding known limits. For uncertain writes reconcile before any retry.
- Attribute elapsed time, tokens and cost per attempt only when measured. Keep run totals separate from overlapping subagent totals. Missing usage is unknown. Record later regressions or escaped defects only when linked to the change by evidence.

When reporting a stalled run, give the last confirmed progress, repeated failure, known spend, unresolved risk and cheapest safe next check. A normal successful task needs no extra report.
