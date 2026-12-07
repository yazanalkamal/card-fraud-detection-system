---
gate: G1
status: locked
---

# G1 Data

**Ships:** clean data ordered per card, every column labeled, a checked and saved split.

## Build

- Load the 13 Parquet parts (agent `data/load.py`).
- Profile the data in a notebook. Find the problems yourself.
- Label every column (`data/columns.py` + [[columns]]).
- Order per card and handle the problems (`data/prepare.py`).
- Use the official `split` column, check it, save it (`data/split.py`).

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [ ] Every column has a role: target, input, leakage, id or ignore ([[columns]]).  
  proof: 
- [ ] 5 data problems written down, each with how I handle it ([[problems]]).  
  proof: 
- [ ] `check_split` passes and my split tests pass.  
  proof: 
- [ ] The split is saved in `data/processed/`.  
  proof: 
- [ ] Every plan of this gate is done, every file passed review in [[ownership]].  
  proof: 
- [ ] Bug drill closed and logged in the [[ledger]].  
  proof: 

## Decisions I own (each goes into a plan, in my words)

- [ ] The role of each of the 19 columns
- [ ] The 5 data problems, and how each is handled
- [ ] The tie-break when two transactions of a card have the same timestamp
- [ ] Which checks prove the split is a clean time split

## Files (Claude writes them after my plan; I review each one)

- `src/fraud/data/columns.py`
- `src/fraud/data/prepare.py`
- `src/fraud/data/split.py`
- `tests/unit/test_split.py`
- `src/fraud/data/load.py`

## Concepts I learn here (just in time)

- Parquet and columnar storage
- pandas memory: dtypes and categories on 24.9M rows
- Data leakage: target leakage vs time leakage
- Time split vs random split
- Label delay in real banks

## Notes
