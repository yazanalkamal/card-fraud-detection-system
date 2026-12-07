---
name: predict
description: Ask the user what a run will output BEFORE it runs, then compare. Use automatically before running anything meaningful in the card fraud project (a step's script, its tests, training, a metric, a query, a load test), whoever runs it. Skip for routine runs (lint, format, install).
---

# Predict, then run (rule 2)

1. Before the run, show the command and ask: "What will it output?" Push for something
   checkable: a number range, pass/fail, a shape, an error name. "It works" is not a prediction.
2. Write the prediction in the session note BEFORE running.
3. Run it (or let the user run it). Show the real output, short.
4. Compare:
   - Right: say so in one line.
   - Wrong or partly: explain the gap in ONE line, pointing at what they missed.
5. Ledger "Predictions" section: `| # | gate | what ran | expected | got | right? | gap |`.
   Update the scoreboard (right / total).

If the run fails with an error, the `debug` skill takes over.
