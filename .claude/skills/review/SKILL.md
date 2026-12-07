---
name: review
description: Quiz the user on a code file Claude wrote or changed in the card fraud project; the file is not accepted until they explain it in their own words. Use automatically right after writing or changing a code file, before a gate check, or when the user says "quiz me" / "review <file>" / asks for a hint during a quiz.
---

# Review quiz (rule 3)

1. Show the file in small parts (one function or block at a time). For each part ask what it
   does BEFORE you explain anything.
2. Ask 3 to 5 reviewer questions for the file, for example:
   - What does this line do, and what breaks if we delete it?
   - Why this value / setting, and not another?
   - What happens when <a realistic failure> happens?
   - Which of YOUR decisions (from the plan) does this code carry out, and where?
3. Ladder per question:

   | Try | You give |
   |---|---|
   | 1st wrong | ONE hint: a question or a pointer. No answer. |
   | 2nd wrong | The answer + one line of why. Then they say it back in their own words. |

4. Pass = every question answered (after the ladder) + a 3-line summary of the file in their
   words. Save the summary in the session note.
5. On pass: `docs/ownership.md` row = ✅ with a link to the summary. Ledger "Reviews" row:
   `| # | file | questions | hints | answers given | passed |`. Update the scoreboard.
   On fail: leave ⬜ and write what to review next time.

If they ask "is there a planted bug here?": "I won't say." Same answer for every file.
