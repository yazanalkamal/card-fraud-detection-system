---
name: result
description: Record a measured number (metric, latency, cost, bytes scanned, model size) in the results ledger. Use automatically whenever a run, test, load test or query produces a number that matters for a gate.
---

# Record a result

1. A number needs a SOURCE. Accept only one of these:
   - an MLflow run ID, or
   - the exact command that was run AND its real output in this session.
   No source: do NOT record it. Say "not measured yet".
2. Get the git SHA (`git rev-parse --short HEAD`) and note whether the tree had uncommitted
   changes. Get the data fingerprint ID if data was used.
3. Add one row to the "Results" section of `docs/results/ledger.md`:
   `| R### | gate | model | split | metric | value | source | git SHA | fingerprint | note |`
   If `.claude/drills/G#.sealed` exists for this gate and the bug can touch this number, add
   the row ID to the sealed record's `affected_rows`. Nothing visible in the ledger.
4. TEST-split number: check for an earlier test row of the same model. If one exists, note
   "re-scored after: <why>". Test is scored once per model.
5. If the number ticks a "Done when" box, link the ledger row as proof in the gate note.
