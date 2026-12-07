# Real-Time Card Fraud Detection System

A payment arrives. The service reads the card's last 20 transactions and answers
**pass** or **review** with p95 latency under 100 ms.

Three models compete: a **rule**, **LightGBM**, and a **small transformer** over the
card's transaction sequence. Measured numbers decide which one goes live.
It runs on **GCP**, and the cloud side is built with **Terraform**.

> Status: Gate 0 (setup). No results yet. Every number in this repo comes from
> [the results ledger](docs/results/ledger.md).

## Architecture (target)

```mermaid
flowchart LR
    C[Client] -->|POST /score| A[FastAPI on Cloud Run]
    A -->|last 20 txns| R[(Redis)]
    A --> M[Model: rule / LightGBM / transformer]
    A -->|request log| P[(Postgres)]
    M -.timeout.-> F[Rule fallback]
```

## Gates

| Gate | Ships |
|---|---|
| G0 Setup | Working repo, CI, data check, budget alert |
| G1 Data | Clean ordered data, column roles, checked split |
| G2 Baselines | Rule + LightGBM with measured numbers |
| G3 Service | LightGBM behind FastAPI + Redis + Postgres, local |
| G4 Sequence | Transformer challenger, written ship decision |
| G5 Cloud | Live URL on Cloud Run, all Terraform |
| G6 Operate | Load test, shadow mode, drift, alerts, postmortem |
| G7 Reuse | Optional: same sequence model on another dataset |

Progress board: [docs/00-home.md](docs/00-home.md)

## Run

```powershell
uv sync          # install (Gate 0 tools)
uv run pytest    # tests
uv run ruff check .
```

## Data

[CardHistory-Fraud](https://huggingface.co/datasets/toloka/CardHistory-Fraud) by Toloka
(Apache-2.0), built on IBM TabFormer (Apache-2.0). City coordinates from
[GeoNames](https://www.geonames.org/) (CC BY 4.0). The data is not in this repo.
