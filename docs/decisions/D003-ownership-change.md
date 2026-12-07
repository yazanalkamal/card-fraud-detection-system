---
id: D003
status: accepted
supersedes: the "what I code myself" rule of the first plan
---

# D003 Claude writes the code, I own the thinking

**Decision (my words):** "You write all the code. I own the thinking, the review and the debugging."

| # | Rule | How it is enforced |
|---|---|---|
| 1 | **Decide.** I write the plan in plain words before any code. Decisions stay mine: column labels, split, features, metric, threshold, what tests check. | Guard hook: no approved plan in `docs/plans/` lists the file = Claude cannot write it. `DECIDE(me)` markers in code; a repo test checks them. |
| 2 | **Understand.** Before a run, I say what it will output. Wrong: the gap in one line. | `predict` skill, ledger "Predictions" |
| 3 | **Review.** After Claude writes a file, I am quizzed. Not accepted until I explain it. Hint after my 1st try, answer after my 2nd. | `review` skill, [[ownership]], ledger "Reviews" |
| 4 | **Debug.** On a real error, I read the traceback and say the cause first. | `debug` skill, ledger "Debugging" |
| 5 | **Debug practice.** Once per gate, a secret realistic bug. I find it from the symptoms. | `drill` skill, sealed record, gate cannot close while it is open |
| 6 | **Ledger.** Plans, predictions, reviews, bugs found. | `docs/results/ledger.md` scoreboard |

**Kept:** talk normally, gates, no dates, never claim unmeasured results.
**Dropped:** the 30 min no-AI coding reps.

**File tags:** `# code: agent` or `# code: agent | decisions: me` on line 1.
