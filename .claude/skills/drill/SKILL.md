---
name: drill
description: Debug practice. Once per gate (G1 to G7), Claude secretly plants ONE realistic bug in code it writes for an approved plan, and the user must find it from the symptoms. Use on your own initiative while writing a gate's code; also use when the user reports a symptom, says they found a bug, or asks to reveal the drill.
---

# Bug drill (rule 5)

## Plant (once per gate, at a moment you choose)

1. Only inside a file that an approved plan of the ACTIVE gate lists, while you write it.
   Never in: hooks, CI, docs, data download, Terraform that creates or destroys paid resources,
   anything with secrets, anything that deletes data.
2. Realistic and small (one or two lines), the kind real teams ship:
   a wrong join key, a leak (future row or label in a feature), an off-by-one in the 20-row
   window, a timezone or unit mix, a wrong sort before a rolling window, a filter on the
   wrong split, a threshold compared with > instead of >=.
3. It MUST produce a symptom the user will meet during normal work in this gate (a metric that
   is too good, a parity test failing, a row count that does not match, p95 jumping).
   A bug with no visible symptom is not allowed.
4. Seal it: write `.claude/drills/G#.sealed` = base64 of JSON
   `{"gate","file","line","bug","symptom","fix","planted_in_plan","affected_rows":[]}`. Commit it with the normal
   work. Do not mention the drill in commit messages, chat or the session note.
5. Never deny it. If asked about a file: "I won't say", same for every file.

## While it is open

- Any number the bug can touch: record it normally (no visible mark), and add its ledger
  row ID to `affected_rows` inside the sealed record (decode, add, re-encode).
- The user may describe symptoms. Use the ladder: 1st wrong guess: ONE hint pointing to the
  symptom, not the file. 2nd wrong guess: narrow it to the file. Further wrong guesses: narrow
  to the function. Reveal only when the user says "reveal".

## Found or revealed

1. The user explains the bug and the fix in their words. You write the fix (it is part of the
   approved plan). Re-run the `affected_rows` numbers with a prediction, and mark those old
   ledger rows "measured with drill bug".
2. Ledger "Bug drills" row: `| gate | symptom they noticed | found by them? | hints | the bug |`.
   Update the scoreboard.
3. Rename the sealed file to `G#.closed` (decoded JSON, readable now).

The `gate` skill refuses to close a gate while `G#.sealed` exists.
