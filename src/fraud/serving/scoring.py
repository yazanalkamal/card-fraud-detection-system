# code: agent | decisions: me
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
    # TODO [G3]: implement.
    raise NotImplementedError


# DECIDE(me) [G3]: what happens on each failure (model timeout, Redis down).
# TODO [G3]: the function that scores one payment with fallbacks.
