---
name: learn
description: Teach one concept at the moment the card fraud project needs it (for example PR-AUC, data leakage, idempotency, Terraform state), the production way, with this system's real numbers. Use automatically when a task needs a concept the user has no note for in docs/learn/, or when the user asks "what is X" / "explain X".
---

# Teach a concept the production way

1. Check `docs/learn/` for an existing note. If one exists, ask the check question from it
   instead of re-teaching.
2. Teach with this table. Simple B1 English, short cells, real numbers from THIS project
   (dataset facts in `docs/reference/dataset.md`, measured numbers only from the ledger).

   | | |
   |---|---|
   | What it is | |
   | Who uses it | (real companies/roles in payments or ML) |
   | What it costs | (money, latency, memory, complexity) |
   | How it breaks | (the real failure, and what you would see) |
   | In our system | (where it shows up here, with numbers) |

   A small diagram (ASCII or mermaid) if it helps.
3. Ask ONE check question. Wait for the answer. Correct it kindly and precisely.
4. Ask the user to say it in their own words (3-5 lines).
5. Save `docs/learn/<concept>.md` from `docs/_templates/concept.md`. Put the user's words in
   "In my words" exactly as they wrote them. Add a row to `docs/learn/_index.md`.

Never use toy analogies when a real number from this system works. Never invent results.
