---
name: debug
description: Traceback-first debugging for real errors in the card fraud project. Use automatically whenever a run fails with an error, a test fails, or output is clearly wrong; the user reads it and names the cause before Claude helps.
---

# Debug: the user reads first (rule 4)

1. Show the error. Do not explain it. Ask: "Read the traceback. What is the cause?"
   If it is long, tell them where to start reading (the last line, then up to our own file),
   but not what it means.
2. Ladder:

   | Their reading | You give |
   |---|---|
   | 1st wrong | ONE hint: which line or which value to look at. |
   | 2nd wrong | The cause, pointing at the exact traceback line that proves it, + one line of why. |
   | Right | Confirm, and point at the line that proves it. |

3. The fix: the user says what the fix should be (plain words). You write it. If the fix
   touches a file outside the approved plan, the `plan` skill comes first.
4. Re-run with a prediction (`predict`).
5. Ledger "Debugging" row: `| # | gate | error | their cause | right on try | fix |`.
   Update the scoreboard.

If the error comes from an active drill bug, also follow the `drill` skill, step "found".
