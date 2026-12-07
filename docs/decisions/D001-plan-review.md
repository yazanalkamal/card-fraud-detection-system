---
id: D001
status: accepted
---

# D001 Plan review: 24 changes accepted

**Context:** A senior-style review of the first plan, before any code.

| ID | Change | Why |
|---|---|---|
| M1 | Add Gate 0: Setup | Skeleton and budget alert need a home |
| M2 | Use the official `split` column, and check it | Numbers comparable to published baselines |
| M3 | Report "fraud caught @5:1" + test it against `evaluate.py` | One alert budget, proven metric code |
| M4 | Thresholds and tuning on validation only, test once per model | No test leakage |
| M5 | Features only from what serving has (last 20 + Redis aggregates) | No train/serve skew |
| M6 | Past labels, current `errors`, scenario/origin/episode/is_probe = leakage | No fake high score |
| M7 | Replay tool + Redis seed job, features use the payment timestamp | Real traffic shape |
| M8 | Locust instead of k6 | Python only |
| M9 | BigQuery by MONTH, cluster by card | Daily passes the 10,000 partition limit |
| M10 | Terraform: bootstrap stack + main stack | Destroy/apply can actually work |
| M11 | Ignore image in Terraform; secret values never in Terraform | No fake drift, no secrets in state |
| M12 | CPU-only PyTorch in the image | Small image, honest cold start |
| S1 | Service gate before the sequence gate | Know the latency budget first |
| S2 | Train on the local RTX 5070 | No session cut-offs |
| S3 | Python 3.12 | All packages have wheels |
| S4 | p95 at a fixed number of users, replay traffic | A pass that proves something |
| S5 | BigQuery moves to G6 with a real job | No decoration |
| S6 | Idempotency: 5 requests at the same time | Catch race conditions |
| S7 | Fallback also on Redis failure | The likely failure is covered |
| S8 | Branch protection + one blocked PR | CI really blocks |
| S9 | Results ledger | No unmeasured claims |
| N1 | Embedding blend = stretch | Gate 4 can close |
| N2 | Measure history 20 vs 128 once (stretch) | Explains the gap to published scores |
| N3 | My own PSI, Evidently optional | Metrics are mine |

**What would change my mind:** a measured number that shows a change does not help.
