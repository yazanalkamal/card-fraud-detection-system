---
active_gate: G0
session: 2
next_step: "Decide if the hooks get reviewed, then review src/fraud/config.py (first of the 5 files that close G0)."
---

# Home

## Gate board

| Gate | Status | Note |
|---|---|---|
| G0 Setup | 🟡 active | [[G0-setup]] |
| G1 Data | 🔒 locked | [[G1-data]] |
| G2 Baselines | 🔒 locked | [[G2-baselines]] |
| G3 Service | 🔒 locked | [[G3-service]] |
| G4 Sequence model | 🔒 locked | [[G4-sequence]] |
| G5 Cloud | 🔒 locked | [[G5-cloud]] |
| G6 Operate | 🔒 locked | [[G6-operate]] |
| G7 Reuse (optional) | 🔒 locked | [[G7-reuse]] |

A gate opens only when the gate before it is ✅ done.
A gate is done when every "Done when" box has a link to its proof.

## CV gate

The project goes on the CV only when ALL are true:

- [ ] The live URL works.
- [ ] The transformer beats LightGBM on the time split, or numbers explain why not.
- [ ] The ship decision is written down.
- [ ] I can explain every file without help ([[ownership]] is all ✅).

## Where things live

| What | Where |
|---|---|
| The whole system on one page (start here) | [[01-project-map]] |
| Every measured number + my scoreboard | [[ledger]] |
| My plans | `plans/` |
| Decisions | `decisions/` |
| What I learned | `learn/` ([[learn/_index]]) |
| Session logs | `sessions/` |
| Who owns which file | [[ownership]] |
| Data facts | [[dataset]], [[columns]], [[problems]] |
| Commands | [[commands]] |
