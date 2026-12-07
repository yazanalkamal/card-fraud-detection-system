---
gate: G2
status: locked
---

# G2 Baselines

**Ships:** two measured baselines (rule, LightGBM) and a threshold picked from money.

## Build

- Labels and the scoring mask (`data/labels.py`).
- Card-history features in ONE module (`features/card_history.py`).
- 2a: rule (`models/rule.py`). Measure it before starting 2b.
- 2b: LightGBM (`models/lgbm.py`).
- Metrics (`eval/metrics.py`) and the cost table (`eval/threshold.py`).

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [ ] Rule: PR-AUC, precision/recall and fraud caught @5:1 on test, in the [[ledger]].  
  proof: 
- [ ] LightGBM: the same numbers, in the [[ledger]].  
  proof: 
- [ ] Threshold picked from a cost table on VALIDATION (decision note).  
  proof: 
- [ ] SHAP top features listed.  
  proof: 
- [ ] Parity test passes: training features == serving features.  
  proof: 
- [ ] Metric test passes: my fraud caught == official evaluate.py.  
  proof: 
- [ ] Every plan of this gate is done, every file passed review in [[ownership]].  
  proof: 
- [ ] Bug drill closed and logged in the [[ledger]].  
  proof: 

## Decisions I own (each goes into a plan, in my words)

- [ ] What counts as fraud for training, and which rows count when scoring
- [ ] The features and their windows (20-row history only)
- [ ] The rule, and what it does without history
- [ ] How LightGBM handles the class balance
- [ ] The primary metric
- [ ] Cost of a missed fraud vs cost of a review (sets the threshold)
- [ ] What the parity test and the metric test check

## Files (Claude writes them after my plan; I review each one)

- `src/fraud/data/labels.py`
- `src/fraud/features/card_history.py`
- `src/fraud/models/rule.py`
- `src/fraud/models/lgbm.py`
- `src/fraud/eval/metrics.py`
- `src/fraud/eval/threshold.py`
- `tests/unit/test_features_parity.py`
- `tests/unit/test_metrics_official.py`
- `src/fraud/pipelines/train_lgbm.py`
- `src/fraud/eval/shap_report.py`

## Concepts I learn here (just in time)

- Class imbalance (0.4% fraud)
- PR-AUC vs ROC-AUC
- Precision and recall at an alert budget
- Gradient boosting and early stopping
- SHAP values
- Train/serve skew
- Experiment tracking with MLflow

## Notes
