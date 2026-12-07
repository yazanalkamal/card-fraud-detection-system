---
name: end
description: Close a session in the card fraud workspace. Use automatically when the user says "done", "bye", "stop", "that's it" or similar goodbye (the prompt hook flags it).
---

# End a session

1. Ask ONE question: "What did you learn today, in one or two lines?" Wait for the answer.
2. Fill the session note (`docs/sessions/S###.md`): learned (their words), predictions, plans,
   reviews and debugging done this session (links to ledger rows).
3. Update the scoreboard at the top of `docs/results/ledger.md` (count the rows).
4. Pick ONE next step: concrete, small, starts with a verb. Example:
   "Write the plan for the column roles (P002)."
5. Save it as `next_step` in the frontmatter of `docs/00-home.md`, and in the session note.
6. Offer to commit and push. Show the commit message first. Never mention a drill in it.
7. Goodbye in one line. No summary longer than 5 lines. No dates, no time estimates.
