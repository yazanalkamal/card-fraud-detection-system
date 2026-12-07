---
name: gate
description: Check whether the active gate of the card fraud project is really done, and open the next gate. Use automatically when all "Done when" boxes of the active gate look met, or when the user asks "is the gate done?" / "can I move on?".
---

# Gate check

1. Open the active gate note (`docs/gates/G#-*.md`).
2. For EVERY "Done when" item, verify the proof yourself:
   - file proof: the file exists and has the content claimed
   - ledger proof: the row exists and has a real source
   - test proof: run it now (`uv run pytest <path>`) and show the result
   - PR/CI proof: check with `gh` (personal account, see CLAUDE.md)
3. Also check:
   - no open `DECIDE(me) [G#]` markers for this gate (except `-stretch`)
   - every plan of this gate is `status: done`
   - every code file written in this gate is ✅ in `docs/ownership.md`
   - the drill: `.claude/drills/G#.closed` exists and `G#.sealed` does not (G1 to G7).
     If no drill was planted yet, plant it now in the next approved step: the gate waits.
4. Show a table: item | proof | verified yes/no.
5. All yes: set `status: done`, tick ✅ on the board in `docs/00-home.md`, set the next gate
   to 🟡 active and `active_gate` to it. Any no: say exactly what is missing.

Never tick a box without a proof you checked in this session.
