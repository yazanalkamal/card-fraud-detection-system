---
name: explain
description: Ownership check for a file the agent wrote ("owner: agent"). Use automatically right after you write or change an agent file, before a gate check, or when the user says "explain <file>" / "quiz me".
---

# Ownership quiz for an agent file

The rule: nothing the agent writes is accepted until the user can explain it in their own words.

1. Show the file in small parts. For each part, ask the user what it does BEFORE you say it.
2. Ask 3 to 5 questions that a reviewer would ask, for example:
   - What does this line do, and what breaks if we delete it?
   - Why this value / this setting and not another?
   - What happens when <failure> happens?
3. Grade each answer: correct / almost / wrong. For "almost" and "wrong", explain briefly and
   ask again in a different way.
4. Pass = every question correct (after retries). Then ask for a 3-line summary in their words.
5. On pass: in `docs/ownership.md`, set the row to ✅ and add a link to where the summary is
   saved (the session note). On fail: leave ⬜ and write what to review.
