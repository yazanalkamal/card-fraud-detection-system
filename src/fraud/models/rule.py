# owner: me
"""Baseline 2a: a hand-written rule.

What it must do:
- Turn features into a score (higher = more suspicious).
- Be simple enough to explain in one sentence.
- Also be the FALLBACK in the live service, so it must work even when
  card history is missing (Redis down). Decide what it does then.

Rules:
- Any number inside the rule (a cutoff, a weight) is picked on VALIDATION, never on test.
"""

import numpy as np
import pandas as pd


def score(features: pd.DataFrame) -> np.ndarray:
    """Return one score per row."""
    # TODO(me) [G2]: implement.
    raise NotImplementedError
