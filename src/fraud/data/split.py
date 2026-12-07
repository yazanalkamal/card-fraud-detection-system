# code: agent | decisions: me
"""Train, validation and test split, using the dataset's official `split` column.

What it must do:
- Return the rows of one split.
- Check the split and fail loudly if something is wrong.
  You decide which checks prove it is a correct time split.
  At least: no row is in two splits, and test comes after train in time.
- Save the split so every later gate uses exactly the same rows.

Rules:
- Validation picks thresholds and stops training. Test is scored ONCE per model.
"""

import pandas as pd

# DECIDE(me) [G1]: which checks prove the split is a clean time split.


def get_split(df: pd.DataFrame, name: str) -> pd.DataFrame:
    """Return the rows whose split is `name` (train, validation or test)."""
    # TODO [G1]: implement.
    raise NotImplementedError


def check_split(df: pd.DataFrame) -> None:
    """Raise an error if the split is not a clean time split. Return None if it is."""
    # TODO [G1]: implement.
    raise NotImplementedError


def save_split(df: pd.DataFrame) -> None:
    """Save the split to data/processed/ so every gate reads the same rows."""
    # TODO [G1]: implement.
    raise NotImplementedError
