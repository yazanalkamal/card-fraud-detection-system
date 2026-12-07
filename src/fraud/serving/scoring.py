# owner: me
"""Scoring logic of the live service: from a payment to "pass" or "review".

What it must do:
- Turn a score into a decision using the threshold picked in Gate 2.
- Decide what happens when something fails:
  * the model is too slow (timeout) -> use the rule
  * Redis is down or slow (no history) -> use the rule
- Always say which model made the decision (model_version), including the fallback.

Rules:
- The same payment must give the same decision every time.
- Writing to history happens once per payment, even if the request is sent 5 times.
"""

from typing import Literal

Decision = Literal["pass", "review"]


def decide(score: float, threshold: float) -> Decision:
    """Return "review" or "pass" for one score."""
    # TODO(me) [G3]: implement.
    raise NotImplementedError


# TODO(me) [G3]: write the function that scores one payment with fallbacks.
# Decide its inputs and outputs yourself. Hint for the shape: what does app.py
# need back, and what can fail on the way?
