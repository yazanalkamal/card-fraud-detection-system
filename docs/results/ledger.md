# Ledger

Everything that is measured about the SYSTEM and about ME lives here. No source, no entry.

## Scoreboard

| Plans written | Predictions right / total | Files passed review | Real errors: cause read right / total | Drills found / planted |
|---|---|---|---|---|
| 2 | 1 / 2 | 2 | 0 / 1 | 0 / 0 |

## 1. Results (the system)

| ID | Gate | Model | Split | Metric | Value | Source (MLflow run / command) | Git SHA | Data fingerprint | Note |
|---|---|---|---|---|---|---|---|---|---|
| R001 | G0 | none | all | files matching FINGERPRINT.json | 15 / 15 | `uv run python -m fraud.data.fingerprint` (exit 0) | 7037c69 + uncommitted P001 | 5133582ed505 | First data fingerprint of this repo |

## 2. Plans (I wrote)

| ID | Gate | Step | Plan | Status |
|---|---|---|---|---|
| P000 | G0 | Ownership change | [[P000-ownership-change]] | done |
| P001 | G0 | Fingerprint check | [[P001-fingerprint-check]] | done |

## 3. Predictions (before a run)

| # | Gate | What ran | I expected | It did | Right? | Gap (one line) |
|---|---|---|---|---|---|---|
| 1 | G0 | `uv run pytest tests/unit/test_fingerprint.py` | 2 of 4 pass | 4 of 4 pass | no | Tests B and C pass because the check FAILS as they expect: a test passes when the code gives the expected answer, even when that answer is FAIL. |
| 2 | G0 | `uv run python -m fraud.data.fingerprint` | PASS | PASS 15/15, fingerprint `5133582ed505` | yes | |

## 4. Reviews (files I passed)

| # | File | Questions | Hints | Answers given | Passed |
|---|---|---|---|---|---|
| 1 | `src/fraud/data/fingerprint.py` | 4 (Q1-Q4) | 2 | 0 | ✅ summary built from my quiz answers (S002) |
| 2 | `tests/unit/test_fingerprint.py` | 1 (Q5) | 1 | 1 | ✅ said back in my words |

## 5. Debugging (real errors, I read the traceback first)

| # | Gate | Error | My cause | Right on try | Fix |
|---|---|---|---|---|---|
| 1 | G0 | Data download landed in `data/raw/data/raw/` (S002) | "I made a folder called raw" | no (answer given after hint) | `--local-dir` is relative to the terminal's folder; command was run inside `data/raw`. Moved files up to `data/raw/`. Rule: run commands from the repo root. Said back: "The command creates the folder itself, and I ran it inside the raw folder I made." |

## 6. Bug drills (one per gate)

| Gate | Symptom I noticed | Found by me? | Hints | The bug |
|---|---|---|---|---|
