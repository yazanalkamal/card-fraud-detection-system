---
id: P001
gate: G0
status: done
files:
  - src/fraud/data/fingerprint.py
  - tests/unit/test_fingerprint.py
---

# P001 Fingerprint check

## My plan (my words)

> 1. For what, it would like to check the 15 file hashes and also the count. Why the count?
> Because if the count changed, the hashes will be changed. Maybe in a simple way we could use
> the hashes only because if any counts changed, the hashes would be changed.
>
> 2. Okay, two is fair. Let's make it stop.
>
> 3. Clear. Any system in the world would do that. Just do it.
>
> Test: Keep A, B, C. For more security we could make D fall but I guess it's okay. From my side
> I can see that it's okay.

## Decisions in this plan

| Decision | Choice | Why (their words) |
|---|---|---|
| What is checked | The 15 SHA-256 file hashes in `FINGERPRINT.json`. No counts. | "if any counts changed, the hashes would be changed" |
| On a mismatch | Stop: print FAIL per bad file, exit code 1 | Offline fails fast; a warning in CI nobody reads lets bad numbers into the ledger |
| What the test checks | A: all match = PASS, exit 0. B: 1 byte changed = FAIL, exit 1, names the file. C: file missing = FAIL, exit 1, names the file. D: extra file not in the list = PASS (ignored). | "For more security we could make D fall but I guess it's okay" (the real folder has README, LICENSE, baselines/ that are not in the list) |

Agent conventions (not user decisions): pass output lists OK per file, then
`Data fingerprint: <first 12 chars of SHA-256 of FINGERPRINT.json>` for the ledger column.
Run with `uv run python -m fraud.data.fingerprint`.

## Files

| File | What changes |
|---|---|
| `src/fraud/data/fingerprint.py` | Stub becomes the check: hash each listed file, compare, print, exit code |
| `tests/unit/test_fingerprint.py` | New: tiny fake folder, cases A, B, C, D |
