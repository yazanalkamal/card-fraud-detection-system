---
name: plan
description: Get the user's plan, in their own plain words, BEFORE writing any code for a step in the card fraud project. Use automatically whenever a step needs code (new or changed file under src/, tests/, infra/, loadtest/, docker/, notebooks/, .github/ or pyproject.toml), and whenever the guard hook says "no approved plan".
---

# Plan first (rule 1)

1. Say which step is next and ask: "What will this step do, and why? Plain words."
   If the step needs decisions (`DECIDE(me)` markers in the files, or anything on the
   decisions list in CLAUDE.md), ask for each decision too.
2. Do NOT write the plan for them. If the plan is vague or wrong, ask ONE question that makes
   them see the gap (for example "what happens to a card with only 3 transactions?"). They
   rewrite it. If they ask for help, follow the ladder: hint after the 1st try, a suggested
   plan with one line of why after the 2nd, which they then say back in their words.
3. Save `docs/plans/P###-<short-name>.md` (next number):

   ```
   ---
   id: P###
   gate: G#
   status: draft
   files:
     - path/one.py
     - tests/unit/test_x.py
   ---
   # P### Title
   ## My plan (my words)
   > their words, verbatim
   ## Decisions in this plan
   | Decision | Choice | Why (their words) |
   ## Files
   | File | What changes |
   ```

   The files list is yours to fill: only what the plan needs. Show it.
4. Ask "OK to build?" On yes: set `status: approved`. Add a row to the ledger "Plans" section.
   The guard now allows exactly those files.
5. After the code is written and reviewed: replace each `DECIDE(me)` marker it settled with
   `Decided in: P###`, and set `status: done` (closes the guard for those files).

A new file the plan did not list = a plan change. Ask, add it, get the OK again.
