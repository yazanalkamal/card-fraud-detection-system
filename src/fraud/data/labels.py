# code: agent | decisions: me
"""Labels: which rows are fraud, and which rows count when we score a model.

What it must do:
- Make the training label from the target column.
- Make a mask of the rows that count in the official headline metric
  ("fraud caught"). Check what the official evaluate.py removes and match it.

Rules:
- Your mask must give the same counts as the official evaluate.py.
  tests/unit/test_metrics_official.py proves it.
"""

import pandas as pd

# DECIDE(me) [G2]: what counts as fraud for training, and which rows count when scoring.


def make_label(df: pd.DataFrame) -> pd.Series:
    """Return 1 for fraud and 0 for legit, one value per row."""
    # TODO [G2]: implement.
    raise NotImplementedError


def scoring_mask(df: pd.DataFrame) -> pd.Series:
    """Return True for rows that count in the headline metric, False for the others."""
    # TODO [G2]: implement.
    raise NotImplementedError
