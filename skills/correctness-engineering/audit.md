# Explicit repository audit

Default to read-only. Inspect project guidance, manifests, build and CI commands, representative code, tests and available incident history. Identify uninspected areas. Avoid sensitive files and side effects.

1. Trace one important user flow through its state changes. Name the failure with the largest credible impact. Cite file and line evidence. Separate observed defects from hypotheses.
2. Evaluate the inverted pyramid in order of investment. Can APIs or module boundaries remove the mistake? Which checks actually run locally and in CI? What runtime evidence exercises the real boundary? Apply superpowers:observability to assess autonomous diagnosis for this flow and include gaps in the same ranking. Which written rules still depend on judgment?
3. Use [verification.md](verification.md) to assess relevant techniques. Distinguish enforced, optional, absent, unknown and inapplicable. Group irrelevant techniques. A dependency alone is weak evidence.
4. Rank at most three improvements by impact, likelihood and effort. Recommend one first intervention with a failing example, a valid control, a runnable check or proposed command, and a success criterion. Defer broad cleanup. For legacy lint debt consider blocking new violations first.

Example: after silent CSV row loss, prioritize an import fixture with quoted newlines and rejected rows. Check each input record has exactly one accepted or explicitly rejected outcome. Counts alone can hide a duplicate replacing a missing row. Baseline formatting can wait.
