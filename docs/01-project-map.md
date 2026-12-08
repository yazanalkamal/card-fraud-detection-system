---
type: map
---

# Project map: the whole system on one page

Read this before any gate. Come back to it when you feel lost.

## 1. The problem

A card payment arrives. Our service reads the card's **last 20 transactions** and answers
**pass** or **review**. It must answer fast: **p95 under 100 ms** (95 of every 100 answers
come back in less than 100 ms).

| Fact (from the dataset card, not measured by us yet) | Value                                                              |
| ---------------------------------------------------- | ------------------------------------------------------------------ |
| Rows                                                 | 24,937,300                                                         |
| Fraud rate                                           | 0.42% (about 4 in every 1,000 rows)                                |
| Official metric                                      | fraud caught, while alerts stay at most 5 legit per 1 caught fraud |
| Best published result (128 transactions of history)  | 85.0% fraud caught                                                 |
| Published XGBoost with 46 hand-made features         | 76.1% fraud caught                                                 |

Our question: **with only 20 transactions, how close do we get, and is it fast and cheap
enough to run live?**

## 2. Life of ONE payment (what we build)

```mermaid
sequenceDiagram
    participant C as Client (bank)
    participant A as FastAPI service
    participant R as Redis
    participant M as Model
    participant P as Postgres
    C->>A: POST /score (card, amount, merchant, time...)
    A->>R: give me this card's last 20 transactions
    R-->>A: 20 rows
    A->>M: features from the 20 rows + this payment
    M-->>A: score 0.0 to 1.0
    A->>A: score >= threshold ? review : pass
    A->>P: log the request and the answer
    A-->>C: decision, score, model_version
    Note over A,M: model too slow or Redis down: the simple rule answers instead
```

## 3. Life of the PROJECT (how real ML projects move)

Real teams do not start with the fancy model. Each step answers one question, and the next
step only starts when the last one has a **measured number**.

| Step              | The question it answers                                    | Our gate | What a real team writes   |
| ----------------- | ---------------------------------------------------------- | -------- | ------------------------- |
| 0. Frame + set up | What is the problem, what is "good", is our toolbox ready? | G0       | design doc, repo, CI      |
| 1. Data           | Can we trust the data? What would leak the answer?         | G1       | data report, column roles |
| 2. Baseline       | What does the simplest thing score?                        | G2       | rule + LightGBM numbers   |
| 3. Serve          | Can it answer fast and safely when things fail?            | G3       | API, tests, load test     |
| 4. Improve        | Does a bigger model pay for itself?                        | G4       | ship decision             |
| 5. Deploy         | Does it run without my laptop?                             | G5       | Terraform, live URL       |
| 6. Operate        | Do we know when it breaks or gets worse?                   | G6       | alerts, drift, postmortem |

Why this order: if you build the transformer first, you cannot tell if 80% is good. The
rule and LightGBM give the bar it must beat.

## 4. The tools: why this one, and when you would pick the other

| Tool             | Its job here                       | Why this one                                     | The usual alternative                  | Pick the alternative when...                                                        | Gate   |
| ---------------- | ---------------------------------- | ------------------------------------------------ | -------------------------------------- | ----------------------------------------------------------------------------------- | ------ |
| uv               | Python + packages + lock file      | One fast tool, exact same versions everywhere    | pip + venv, Poetry, conda              | conda: you need non-Python libraries managed too                                    | G0     |
| ruff             | Lint + format                      | One tool for both                                | flake8 + black + isort                 | the repo already uses them                                                          | G0     |
| pytest           | Tests                              | The standard                                     | unittest                               | you can only use the standard library                                               | G0     |
| GitHub Actions   | CI: tests on every push            | Free for public repos, next to the code          | GitLab CI, Jenkins                     | code lives on GitLab, or the company runs its own servers                           | G0     |
| pandas + Parquet | Load and shape the data            | Standard, fits on one machine with careful types | Polars, DuckDB, Spark                  | Polars/DuckDB: pandas is too slow or eats RAM. Spark: data does not fit one machine | G1     |
| LightGBM         | Main tabular model                 | Strong on tables, fast on CPU                    | XGBoost, CatBoost                      | CatBoost: many text categories. XGBoost: team standard                              | G2     |
| SHAP             | Which features drive a score       | Exact and fast for tree models                   | permutation importance                 | you need one method for any model                                                   | G2     |
| MLflow           | Record every training run          | Free, local, standard                            | Weights & Biases                       | the team wants a hosted dashboard                                                   | G2     |
| FastAPI          | The HTTP API                       | Typed inputs, automatic checks with pydantic     | Flask, BentoML                         | Flask: tiny or old service. BentoML: you want ready model-serving features          | G3     |
| Redis            | Last 20 transactions per card      | Reads from memory, very fast                     | Postgres only, a feature store (Feast) | Feast: many teams share the same features                                           | G3     |
| Postgres         | Request log, no double records     | Unique constraints, reliable writes              | SQLite                                 | SQLite: one process, no server                                                      | G3     |
| Docker + compose | Same setup everywhere, one command | The standard                                     | install everything by hand             | never, for a service                                                                | G3     |
| Locust           | Load test                          | Written in Python                                | k6, JMeter                             | k6: the team writes JavaScript                                                      | G3, G6 |
| PyTorch          | The transformer                    | Standard for custom models                       | JAX, TensorFlow                        | JAX: TPU-heavy research teams                                                       | G4     |
| Terraform        | Cloud built from code              | Standard, works on any cloud                     | gcloud scripts, Pulumi                 | Pulumi: you want real Python for infra                                              | G5     |
| Cloud Run        | Runs our container                 | Pay per request, scales to zero, no cluster      | GKE (Kubernetes), a VM                 | GKE: many services and steady heavy traffic                                         | G5     |
| BigQuery         | Analyse logs, drift                | SQL on big data, nothing to run                  | query Postgres                         | the data is small                                                                   | G6     |
| Obsidian         | Read this vault                    | Plain markdown, versioned with the code          | Notion                                 | the team already lives in Notion                                                    | all    |

## 5. How to read this vault

Open it: Obsidian, "Open folder as vault", pick `c:\card-fraud-detection-system\docs`.

**Reading order:** `00-home` (where am I?) then this map (what is it?) then the active
gate note (what is left?) then `results/ledger` (what is proven?).

| Folder or file | What is inside | Real-world name |
|---|---|---|
| `00-home.md` | The gate board and where I am | project board |
| `01-project-map.md` | This page | design doc overview |
| `gates/` | One note per milestone, with "Done when" boxes | milestones + exit criteria |
| `plans/` | My plan in my words, before any code | design doc / RFC per step |
| `decisions/` | Why we chose X over Y | ADR (architecture decision record) |
| `results/ledger.md` | Every measured number + my scoreboard | experiment log |
| `ownership.md` | Every code file, and whether I passed its review | code ownership |
| `learn/` | One note per concept, with my own words | my knowledge base |
| `sessions/` | What each session did | work log / standup notes |
| `data/`, `reference/` | Facts about the data and commands | reference docs |

## 6. Reading list (start small)

One item now. The rest come one at a time, when a gate needs them.

| Read | Why now |
|---|---|
| Google, "Rules of Machine Learning" (Martin Zinkevich). Read Rules 1 to 4. | It explains why we build the rule first and the model later. |
| Later (G2): Chip Huyen, *Designing Machine Learning Systems* (O'Reilly), chapters on data and evaluation | |
| Later (G6): Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015) | |

## 7. In my words (I write this)

Explain the whole system in 5 lines, as if to a friend who is not technical:

Okay we are making a fraud detect or a card fraud detect model, or let's say a project that will detect if your card payment was made by you.

How are we making that? We are training an AI model that sees the last 20 transactions from your side and then from that it will detect if this transaction is real or it is fraud. Of course it will get an error rate so we say that if we got 1 fraud maybe we will code 5 legit.

We are building that to make it live not to make it do patch predictions. Also it will be hosted in GCP. 

-
