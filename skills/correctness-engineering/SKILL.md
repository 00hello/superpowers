---
name: correctness-engineering
description: Use when designing, implementing, debugging or reviewing risky state changes, retries, concurrency, data integrity or boundary behavior, or when asked for a repository correctness audit.
---

# Correctness engineering

For an explicit repository audit, follow [audit.md](audit.md). Otherwise stay within the current task and existing Superpowers phase. No extra approval step or separate report. For low-risk changes use ordinary tests or a visual check and move on.

## One claim, one challenge, one check

1. State the observable guarantee and its assumptions in the existing design, task or test. Name behavior that must remain unchanged. If the intent is unclear, surface the smallest example that separates the alternatives.
2. Try to break it. Pick a realistic failure sequence and a valid neighboring case. Simplify the design if explaining why it works requires tracking many paths.
3. Prefer an API or type that rules out invalid states. Otherwise enforce a precise constraint with a compiler, actionable lint diagnostic, assertion or test. Use [verification.md](verification.md) when choosing evidence. Reserve prose for judgment and reasons to reconsider. Keep changes within authority and scope.
4. Run the check. State the result, what it covers and any unresolved assumptions. A passing sample cannot establish a universal guarantee.

## Reasoning tools, selected as needed

- **Contracts** — what must callers provide and what can they rely on after success or failure?
- **Invariants** — check initial validity and preservation at every observable transition, including interruption.
- **Monotonicity** — identify progress that cannot go backwards. Check whether concurrent writers or recovery can rewind it.
- **Isolation** — identify the boundary that limits propagation. Test a neighboring caller that should be unaffected.
- **Induction** — check the base case, show progress toward it and show the next step preserves the claim.
- **Ease of reasoning** — if the argument depends on hidden timing or shared mutable state, narrow the interface or isolate the transition.

Example: a worker crashes after a remote credit succeeds but before saving its checkpoint. A forward-only checkpoint alone permits double credit. Persist a stable operation ID before dispatch, require remote deduplication for the entire retry window, and reconcile unknown outcomes if that contract is unavailable. Test lost replies and two distinct legitimate credits of equal value. A fake service only verifies the client's assumptions.

Adapted from [Matthew Prast](https://blog.get-nerve.com/to-be-a-better-programmer-write-little-proofs-in-your-head/) and [Lauren Tan](https://youtu.be/O_zcc6Xl12g?t=123).
