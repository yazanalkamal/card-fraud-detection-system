---
id: P000
gate: G0
status: done
files:
  - tests/unit/test_repo_rules.py
  - tests/unit/test_split.py
  - src/fraud/models/sequence/blend.py
---

# P000 Ownership change

## My plan (my words)

> Change the ownership rule. Update CLAUDE.md, the guard, and every file's owner tag.
> New rule: you write all the code. I own the thinking, the review and the debugging.
> 1. Decide: before you write any code for a step, I write the plan in plain words (what it
>    does and why). If I skip it, ask me for it. Decisions stay mine: column labels, split,
>    features, metric, threshold, what tests check.
> 2. Understand: before I run anything, ask me what it will output. If I'm wrong, explain
>    the gap in one line.
> 3. Review: after you write a file, quiz me on it. It is not accepted until I explain it in
>    my own words. Hint after my 1st try, answer after my 2nd.
> 4. Debug: on every real error, I read the traceback and say the cause first. Then you help.
> 5. Debug practice: once per gate, without telling me where, plant one realistic bug.
>    I must find it from the symptoms. Log the result.
> 6. Track in the ledger: plans I wrote, predictions right/wrong, files I passed, bugs I found.
> Keep: "talk normally", gates, no dates, never claim unmeasured results.
> Drop: the 30 min no-AI coding reps.

## Decisions in this plan

See [[D003-ownership-change]].

## Files

| File | Change |
|---|---|
| `tests/unit/test_repo_rules.py` | Check the new header tags |
| `tests/unit/test_split.py` | Docstring wording only |
| `src/fraud/models/sequence/blend.py` | Add its DECIDE(me) marker |
