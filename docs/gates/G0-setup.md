---
gate: G0
status: active
---

# G0 Setup

**Ships:** a repo where every tool works, the data is verified, and spending is watched.

## Build

- Skeleton, CI, hooks, docs (agent, done in the setup session).
- Dedicated GCP project for this repo + $20/month budget alert at 50%, 90%, 100% (gcloud).
- Download CardHistory-Fraud to `data/raw/` (you do this).
- Fingerprint check of the downloaded files (agent writes `data/fingerprint.py`).

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [x] `uv run pytest` passes locally.  
  proof: setup session, commit 8e98d14: 2 passed, 7 skipped (stubs)
- [x] CI is green on GitHub.  
  proof: [CI run 47818710744](https://github.com/yazanalkamal/card-fraud-detection-system/actions/runs/47818710744)
- [x] GCP project exists and the budget alert is on.  
  proof: `gcloud billing projects describe card-fraud-project` (billingEnabled: true, S002) + `gcloud billing budgets list` (budget 'card-fraud-project', USD 20, project 1044778843997 = card-fraud-project, thresholds 0.5/0.9/1.0) + console screenshot ![[G0-budget-alert.png]] (budget `card-fraud-project`, monthly $20, alerts 50/90/100%, spend $0.00)
- [x] Data is in `data/raw/` and the fingerprint check passes.  
  proof: [[ledger]] R001: 15/15 files match, data fingerprint `5133582ed505` (plan [[P001-fingerprint-check]])

## Decisions I own (each goes into a plan, in my words)

- (none in this gate)

## Files (Claude writes them after my plan; I review each one)

- `pyproject.toml`
- `.github/workflows/ci.yml`
- `tests/unit/test_repo_rules.py`
- `src/fraud/config.py`
- `src/fraud/data/fingerprint.py`
- `.claude/hooks/*.py`

## Concepts I learn here (just in time)

- uv, lock files and dependency groups
- CI: what runs, when, and what 'green' proves
- Cloud billing: budgets warn, they do not stop spending

## Notes
