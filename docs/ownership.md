# Ownership

Claude writes all the code (D003). A file is accepted only when I passed its review quiz
and explained it in my own words. The CV gate needs every WRITTEN row to be ✅.

- **stub** = not written yet. It gets reviewed after Claude writes it.
- **My decisions** = the file carries decisions that are mine (`DECIDE(me)` / `Decided in: P###`).

| File | Gate | Status | My decisions | Passed review |
|---|---|---|---|---|
| `.claude/hooks/guard_owned.py` | G0 | written |  | ⬜ |
| `.claude/hooks/prompt_router.py` | G0 | written |  | ⬜ |
| `.claude/hooks/session_start.py` | G0 | written |  | ⬜ |
| `.github/workflows/ci.yml` | G0 | written |  | ⬜ |
| `docker/Dockerfile` | G3 | stub |  | ⬜ |
| `docker/compose.yaml` | G3 | stub |  | ⬜ |
| `infra/bootstrap/providers.tf` | G0 | stub |  | ⬜ |
| `infra/bootstrap/variables.tf` | G0 | stub |  | ⬜ |
| `infra/main/backend.tf` | G0 | stub |  | ⬜ |
| `infra/main/providers.tf` | G0 | stub |  | ⬜ |
| `infra/main/variables.tf` | G0 | stub |  | ⬜ |
| `loadtest/locustfile.py` | G0 | stub |  | ⬜ |
| `pyproject.toml` | G0 | written |  | ⬜ |
| `src/fraud/config.py` | G0 | written |  | ⬜ |
| `src/fraud/data/fingerprint.py` | G0 | written | yes (P001) | ✅ [[S002]] |
| `tests/unit/test_fingerprint.py` | G0 | written | yes (P001) | ✅ [[S002]] |
| `src/fraud/data/load.py` | G0 | stub |  | ⬜ |
| `src/fraud/eval/shap_report.py` | G0 | stub |  | ⬜ |
| `src/fraud/pipelines/compare.py` | G0 | stub |  | ⬜ |
| `src/fraud/pipelines/train_lgbm.py` | G0 | stub |  | ⬜ |
| `src/fraud/replay/replay.py` | G0 | stub |  | ⬜ |
| `src/fraud/replay/seed_redis.py` | G0 | stub |  | ⬜ |
| `src/fraud/serving/app.py` | G0 | stub |  | ⬜ |
| `src/fraud/serving/history_store.py` | G0 | stub |  | ⬜ |
| `src/fraud/serving/request_log.py` | G0 | stub |  | ⬜ |
| `src/fraud/serving/schemas.py` | G0 | stub |  | ⬜ |
| `tests/conftest.py` | G0 | written |  | ⬜ |
| `tests/unit/test_repo_rules.py` | G0 | written |  | ⬜ |
| `src/fraud/data/columns.py` | G1 | stub | yes | ⬜ |
| `src/fraud/data/prepare.py` | G1 | stub | yes | ⬜ |
| `src/fraud/data/split.py` | G1 | stub | yes | ⬜ |
| `tests/unit/test_split.py` | G1 | stub | yes | ⬜ |
| `src/fraud/data/labels.py` | G2 | stub | yes | ⬜ |
| `src/fraud/eval/metrics.py` | G2 | stub | yes | ⬜ |
| `src/fraud/eval/threshold.py` | G2 | stub | yes | ⬜ |
| `src/fraud/features/card_history.py` | G2 | stub | yes | ⬜ |
| `src/fraud/models/lgbm.py` | G2 | stub | yes | ⬜ |
| `src/fraud/models/rule.py` | G2 | stub | yes | ⬜ |
| `tests/unit/test_features_parity.py` | G2 | stub | yes | ⬜ |
| `tests/unit/test_metrics_official.py` | G2 | stub | yes | ⬜ |
| `src/fraud/serving/scoring.py` | G3 | stub | yes | ⬜ |
| `tests/integration/test_fallback.py` | G3 | stub | yes | ⬜ |
| `tests/integration/test_idempotency.py` | G3 | stub | yes | ⬜ |
| `src/fraud/models/sequence/blend.py` | G4 | stub | yes | ⬜ |
| `src/fraud/models/sequence/dataset.py` | G4 | stub | yes | ⬜ |
| `src/fraud/models/sequence/model.py` | G4 | stub | yes | ⬜ |
| `src/fraud/models/sequence/train.py` | G4 | stub | yes | ⬜ |
| `tests/unit/test_sequence.py` | G4 | stub | yes | ⬜ |
| `infra/bootstrap/main.tf` | G5 | stub | yes | ⬜ |
| `infra/main/iam.tf` | G5 | stub | yes | ⬜ |
| `infra/main/registry.tf` | G5 | stub | yes | ⬜ |
| `infra/main/run.tf` | G5 | stub | yes | ⬜ |
| `infra/main/secrets.tf` | G5 | stub | yes | ⬜ |
| `infra/main/storage.tf` | G5 | stub | yes | ⬜ |
| `infra/main/bigquery.tf` | G6 | stub | yes | ⬜ |
| `infra/main/monitoring.tf` | G6 | stub | yes | ⬜ |
| `src/fraud/drift/psi.py` | G6 | stub | yes | ⬜ |
| `src/fraud/serving/shadow.py` | G6 | stub | yes | ⬜ |
| `tests/unit/test_psi.py` | G6 | stub | yes | ⬜ |
