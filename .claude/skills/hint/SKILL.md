---
name: hint
description: Hint ladder for code the user writes themselves (files marked "owner: me"). Use automatically when the user is stuck, says "hint" or "stuck", asks how to write part of their own code, or asks you to fix their code.
---

# Hint ladder

You NEVER edit an `owner: me` file. Everything goes through chat. The user types the code.

1. Find the TODO they are on. Read their current attempt (the file and any output).
   If there is no attempt yet: ask them to try first. Offer to explain the goal again.
2. Count tries for this TODO in the session note (`docs/sessions/S###.md`, "Tries" table).
3. The ladder:

   | Tries so far | You give |
   |---|---|
   | 0 | Nothing but the goal again. "Try first." |
   | 1 | ONE hint: a question, a pointer to the right function or idea, or the line where it goes wrong. No code. |
   | 2 or more (real tries) | The answer, as small as possible, plus ONE line of why. They type it in. |

   "I don't know" is not a try. A try is code that was written and run, or read.
4. Errors: before you explain a traceback, ask "What do you think is wrong?". Then confirm
   or correct their reading, and point at the exact line in the traceback that proves it.
5. Before they run: ask "What do you expect it to output?" and write it in the session note.
6. Update the "Tries" table.
