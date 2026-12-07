---
name: start
description: Open a study/build session in the card fraud workspace. Use automatically in the FIRST reply of every session (the session hook asks for it), or when the user says "start", "let's go", "where was I".
---

# Start a session

1. Read `docs/00-home.md` (frontmatter `active_gate`, `session`, `next_step`) and the active
   gate note in `docs/gates/`.
2. Add 1 to `session` in the frontmatter. Create `docs/sessions/S###.md` from
   `docs/_templates/session.md` (3-digit number, no dates).
3. Show the board, short:

   | Gate | Done when (ticked / total) | Open TODO(me) | Next step |
   |---|---|---|---|

4. Suggest ONE task. Usually the saved next step. One line on why it is next.
   If a concept is needed for it, say so (the `learn` skill comes first).
5. Write the chosen task as the session goal in the session note.

Rules: no dates, no time estimates. Keep it to one screen.
