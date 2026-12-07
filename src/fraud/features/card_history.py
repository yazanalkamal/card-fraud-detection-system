# code: agent | decisions: me
"""Card-history features. ONE module, used by training AND by the live service.

Features to build (from the plan):
- number of transactions of this card in the last 1 h and the last 24 h
- this amount compared with this card's usual amount
- is this merchant new for this card
- time since this card's previous transaction

What it must do:
- `features_for_one`: the live service calls it for ONE payment.
- `features_for_all`: training calls it for millions of rows, so it must be fast.
- Both give the SAME numbers for the same payment.
  tests/unit/test_features_parity.py proves it.

Rules:
- Use ONLY what the service has: the card's last HISTORY_LEN (20) transactions
  before this payment, plus this payment's own fields that exist before the decision.
  If a feature needs more than that, you must also keep it in Redis, and write why.
- Never use a past label (is_fraud). Real labels arrive days or months later.
- "Now" is the payment's own timestamp, never the clock of the computer.
"""

import pandas as pd

from fraud.config import HISTORY_LEN

# DECIDE(me) [G2]: the exact features and their windows (from the 20-row history only).
# TODO [G2]: list the feature names. Order matters: the model sees them in this order.
FEATURE_NAMES: list[str] = []


def features_for_one(history: pd.DataFrame, payment: dict) -> dict[str, float]:
    """Features for one payment.

    history: up to HISTORY_LEN earlier transactions of the same card, oldest first.
    payment: the payment being scored right now.
    Returns one value per name in FEATURE_NAMES.
    """
    # TODO [G2]: implement.
    raise NotImplementedError


def features_for_all(df: pd.DataFrame) -> pd.DataFrame:
    """Features for every row, using only that row's card history before it.

    df: prepared data, ordered per card (output of data/prepare.py).
    Returns one row per input row and the columns in FEATURE_NAMES.
    """
    # TODO [G2]: implement. Must match features_for_one exactly.
    raise NotImplementedError


__all__ = ["FEATURE_NAMES", "HISTORY_LEN", "features_for_all", "features_for_one"]
