---
name: end
description: Close a session in the card fraud workspace. Use automatically when the user says "done", "bye", "stop", "that's it" or similar goodbye (the prompt hook flags it).
---

# End a session

1. Ask ONE question: "What did you learn today, in one or two lines?" Wait for the answer.
2. Fill the session note (`docs/sessions/S###.md`): learned (their words), the expectation
   vs result table, tries.
3. Pick ONE next step. Concrete, small, starts with a verb. Example:
   "Write `check_split` in `src/fraud/data/split.py`."
4. Save it as `next_step` in the frontmatter of `docs/00-home.md`, and in the session note.
5. Offer to commit the docs and any finished work (do not push their `owner: me` code
   unless the user says so). Show the commit message first.
6. Say goodbye in one line. No summary longer than 5 lines. No dates, no time estimates.
