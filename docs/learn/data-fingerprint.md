---
gate: G0
---

# Data fingerprint

| | |
|---|---|
| **What it is** | A SHA-256 hash per file (64 characters; 1 changed byte gives a different code) plus key counts (rows, frauds, cards). Proves the data is byte-for-byte the expected data. |
| **Who uses it** | ML teams (DVC, MLflow dataset digests), bank model audits ("show the exact training data"), Hugging Face dataset versions, and `uv.lock` (a `sha256:` per package). |
| **What it costs** | Reads every file once (297 MB data + 260 MB baselines). Time: not measured yet. No money. |
| **How it breaks** | Half-finished download, corrupted file, or a new dataset version under the same file names. In companies: late labels (chargebacks), upstream pipeline changes, overwritten tables, often with no announcement. |
| **In our system** | `data/raw/FINGERPRINT.json`: hashes for 13 parquet parts + episodes + reissues. Expected 24,937,300 rows, 105,740 frauds, 6,139 cards. Every ledger number carries the fingerprint. |

## In my words

It is like a file that says that this data or this file is the correct file that we are trying to deal with.

## Check question

**Q:** Run 1: data A + features v1 = 75%. Run 2: data B (labels fixed) + features v2 = 77%. Can you say the new feature added 2 points? What does the fingerprint column show?
**My answer:** (skipped in S002)
