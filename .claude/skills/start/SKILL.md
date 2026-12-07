---
name: start
description: Open a session in the card fraud workspace. Use automatically in the FIRST reply of every session (the session hook asks for it), or when the user says "start", "let's go", "where was I".
---

# Start a session

1. Read `docs/00-home.md` (frontmatter `active_gate`, `session`, `next_step`), the active gate
   note in `docs/gates/`, and the scoreboard at the top of `docs/results/ledger.md`.
2. Add 1 to `session` in the frontmatter. Create `docs/sessions/S###.md` from
   `docs/_templates/session.md` (3-digit number, no dates).
3. Show the board, short:

   | Gate | Done when (ticked / total) | Open DECIDE(me) | Open plans | Next step |
   |---|---|---|---|---|

4. Suggest ONE task, usually the saved next step, with one line on why it is next.
   If it needs code, the `plan` skill comes first. If it needs a concept, `learn` comes first.
5. Write the chosen task as the session goal in the session note.

Rules: no dates, no time estimates. Keep it to one screen. Never mention drills.
