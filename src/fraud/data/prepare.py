# code: agent | decisions: me
"""Order the data per card and handle the 5 data problems you found.

What it must do:
- Put the rows in a stable, deterministic order per card, oldest first.
  Two runs on the same data must give the exact same order.
  You decide what breaks ties, and you write down why.
- Handle each data problem from docs/data/problems.md in the way you decided there.
- Save the prepared data to data/processed/.

Rules:
- Never use information from the future to fix a row in the past.
- Each fix links to its row in docs/data/problems.md (P1..P5).
"""

import pandas as pd

# DECIDE(me) [G1]: the tie-break for equal timestamps, and how each problem P1..P5
# is handled.


def order_per_card(df: pd.DataFrame) -> pd.DataFrame:
    """Return the rows ordered per card, oldest first, with a stable tie-break."""
    # TODO [G1]: implement.
    raise NotImplementedError


def fix_data_problems(df: pd.DataFrame) -> pd.DataFrame:
    """Apply your handling for problems P1..P5. One small step per problem."""
    # TODO [G1]: implement.
    raise NotImplementedError
