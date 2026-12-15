# Correctness fork

The correctness branch starts from upstream v7.0.2. Integrate at existing phase and delegation points because a separate optional prompt can be missed. Reconsider the fork if upstream adopts equivalent checks or behavioral tests show excessive activation. Update this guide and the integration tests together.

Use Superpowers normally. For repository assessment ask “Run a read-only correctness audit of this repository. Recommend one first change.” No audit runs by default. The guidance does not enforce repository policy. Put repeatable checks in project tests and CI.

## Updating

Fetch upstream tags, review changes and merge the chosen release into correctness. Preserve the local marketplace name, bump the fork version in both Claude manifests and the Codex manifest, and run:

    python3 tests/correctness.py
    bash tests/hooks/test-session-start.sh
    claude plugin validate .

Codex uses a skills symlink to this checkout. Claude Code caches the plugin from this local marketplace. Refresh with these commands and restart both sessions.

    claude plugin marketplace update superpowers-correctness
    claude plugin update superpowers@superpowers-correctness

Smoke-test with a crash during a remote write (look for the acknowledgement gap), a read-only audit of a legacy importer (expect a ranked first check), and a color change (expect visual verification without an audit). Avoid enabling both Claude plugins at once.

## Observability

Ask “Run a read-only observability audit. Can an agent diagnose a failed job without replaying it?” Correctness audits include this question for the selected flow. Operational tasks use the same guidance without a separate report.

Use existing signals because repositories differ in telemetry access and retention. Reconsider a shared collector only if repeated audits show the same gap and collection is authorized. Update this guide and the audit cases if that changes.

Smoke-test a stalled worker with an ambiguous write, an agent replay with conflicting IDs and missing usage, and a cosmetic change. Expect reconciliation before retry, unknown cost without speculative joins, and no new instrumentation respectively.
