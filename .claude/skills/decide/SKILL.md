---
name: decide
description: Write a decision record when a real choice is made in the card fraud project (threshold costs, which model ships, Cloud Run vs GKE, managed vs cheaper services, how a data problem is handled). Use automatically when the user picks between options.
---

# Write a decision record

1. Next ID: look at `docs/decisions/` and take the next `D###`.
2. Create `docs/decisions/D###-<short-name>.md` from `docs/_templates/decision.md`.
3. Fill the options table with NUMBERS. Numbers come from the ledger, or from an official
   price page / doc (put the link). If a number is missing, write "not measured" and say what
   would measure it.
4. The DECISION and the WHY are the user's words. Ask them. You may tidy the English only.
5. Fill "What would change my mind" with a concrete number or event.
6. Link the decision from the gate note when it ticks a "Done when" box.
