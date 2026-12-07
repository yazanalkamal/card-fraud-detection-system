# code: agent | decisions: me
"""Pick the decision threshold from money, not from a default 0.5.

What it must do:
- Build a cost table: for each candidate threshold, how many frauds are missed,
  how many reviews are made, and the total cost.
- Pick the threshold with the lowest total cost.

Rules:
- Run this on the VALIDATION split only.
- The two costs (missed fraud, one review) are your assumptions. Write them,
  and where they come from, in a decision note.
"""

import numpy as np
import pandas as pd

# DECIDE(me) [G2]: the cost of one missed fraud and the cost of one review.


def cost_table(
    y_true: np.ndarray,
    scores: np.ndarray,
    thresholds: np.ndarray,
    cost_missed_fraud: float,
    cost_review: float,
) -> pd.DataFrame:
    """One row per threshold: missed frauds, reviews, total cost."""
    # TODO [G2]: implement.
    raise NotImplementedError


def pick_threshold(table: pd.DataFrame) -> float:
    """Return the threshold with the lowest total cost."""
    # TODO [G2]: implement.
    raise NotImplementedError
