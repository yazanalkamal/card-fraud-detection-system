# code: agent | decisions: me
"""Baseline 2b: LightGBM on the card-history features.

What it must do:
- Train on the train split, stop early using the validation split.
- Predict a score (higher = more suspicious) for any feature table.
- Deal with the class balance (fraud is about 0.4% of rows). Write down how and why.

Rules:
- The test split is never passed to `train`.
"""

from typing import Any

import numpy as np
import pandas as pd

# DECIDE(me) [G2]: how to handle the class balance, and which params to tune.


def train(
    x_train: pd.DataFrame,
    y_train: pd.Series,
    x_valid: pd.DataFrame,
    y_valid: pd.Series,
    params: dict[str, Any],
) -> Any:
    """Train and return a LightGBM model."""
    # TODO [G2]: implement.
    raise NotImplementedError


def predict(model: Any, x: pd.DataFrame) -> np.ndarray:
    """Return one score per row."""
    # TODO [G2]: implement.
    raise NotImplementedError
