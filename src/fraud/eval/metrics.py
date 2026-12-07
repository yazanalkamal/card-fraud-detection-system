# code: agent | decisions: me
"""Metrics. Every model in this project is judged by these functions.

What it must do:
- PR-AUC.
- Precision and recall at a given threshold.
- The official benchmark metric "fraud caught": sort by score, highest first,
  walk down while the alerts hold at most `max_legit_per_catch` legit rows per
  caught fraud, and return the share of fraud caught. Equal scores are never split.

Rules:
- Your "fraud caught" must give the same number as the official evaluate.py.
  tests/unit/test_metrics_official.py proves it.
"""

import numpy as np

# DECIDE(me) [G2]: which metric is primary for the ship decision, and why.


def pr_auc(y_true: np.ndarray, scores: np.ndarray) -> float:
    """Area under the precision-recall curve."""
    # TODO [G2]: implement.
    raise NotImplementedError


def precision_recall_at(
    y_true: np.ndarray, scores: np.ndarray, threshold: float
) -> tuple[float, float]:
    """Return (precision, recall) when every score >= threshold is flagged for review."""
    # TODO [G2]: implement.
    raise NotImplementedError


def fraud_caught(y_true: np.ndarray, scores: np.ndarray, max_legit_per_catch: float = 5) -> float:
    """Share of fraud caught while alerts hold at most max_legit_per_catch legit per catch."""
    # TODO [G2]: implement.
    raise NotImplementedError
