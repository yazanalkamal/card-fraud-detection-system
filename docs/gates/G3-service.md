---
gate: G3
status: locked
---

# G3 Service

**Ships:** LightGBM behind POST /score, running locally with one command.

## Build

- FastAPI POST /score with validation and an idempotency key (agent).
- Redis holds each card's last 20 transactions (agent), seeded by `replay/seed_redis.py`.
- Model loads once at startup. Response: score, decision, model_version.
- Every request logged to Postgres.
- Timeouts, with the rule as fallback for model AND Redis failures (`serving/scoring.py`).
- Replay tool sends test transactions in time order. Locust load test.
- docker compose: everything runs with one command.
- Branch protection on `main`.

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [ ] p95 < 100 ms locally at N users (I choose N) with replay traffic, in the [[ledger]].  
  proof: 
- [ ] 5 duplicate requests sent at the same time create 1 record and 1 history entry.  
  proof: 
- [ ] Fallback works when the model times out and when Redis is down.  
  proof: 
- [ ] Everything starts with one command.  
  proof: 
- [ ] CI runs the tests, and a PR with a broken change is blocked (PR link).  
  proof: 
- [ ] Every plan of this gate is done, every file passed review in [[ownership]].  
  proof: 
- [ ] Bug drill closed and logged in the [[ledger]].  
  proof: 

## Decisions I own (each goes into a plan, in my words)

- [ ] What happens on each failure (model timeout, Redis down)
- [ ] What the idempotency key is
- [ ] N users for the p95 check
- [ ] What the integration tests check

## Files (Claude writes them after my plan; I review each one)

- `src/fraud/serving/scoring.py`
- `tests/integration/test_idempotency.py`
- `tests/integration/test_fallback.py`
- `serving/app.py`, `schemas.py`, `history_store.py`, `request_log.py`
- `replay/seed_redis.py`, `replay/replay.py`
- `docker/Dockerfile`, `docker/compose.yaml`
- `loadtest/locustfile.py`

## Concepts I learn here (just in time)

- Latency percentiles (p50, p95, p99)
- Idempotency and race conditions
- Redis data structures and timeouts
- Postgres unique constraints
- Docker images and layers
- Integration tests with testcontainers

## Notes
