# code: agent | decisions: me
"""Drift: how much a feature changed between two time windows (PSI).

What it must do:
- PSI for one feature: a reference window (training time) vs a later window.
- Rank all features by PSI and return the top drifted ones.
"""

import numpy as np
import pandas as pd

# DECIDE(me) [G6]: the bins and the two time windows.


def psi(reference: np.ndarray, current: np.ndarray, bins: int = 10) -> float:
    """Population Stability Index of one feature."""
    # TODO [G6]: implement.
    raise NotImplementedError


def top_drifted(reference: pd.DataFrame, current: pd.DataFrame, top: int = 10) -> pd.DataFrame:
    """Features ranked by PSI, highest first."""
    # TODO [G6]: implement.
    raise NotImplementedError
