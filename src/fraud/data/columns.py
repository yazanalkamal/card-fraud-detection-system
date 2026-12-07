# code: agent | decisions: me
"""Column roles for CardHistory-Fraud (19 columns).

What it must do:
- Give every column exactly ONE role: target, input, leakage, id or ignore.
- Put a one-line reason next to each choice, as a comment.
- Give other modules one way to ask "which columns may the model see?".

Rules:
- leakage = the value is not known when the payment arrives, OR the benchmark
  added it for scoring (it is not part of a real payment).
- This file and docs/data/columns.md must say the same thing.

Done when: all 19 columns are in COLUMN_ROLES and docs/data/columns.md matches.
"""

from typing import Literal

Role = Literal["target", "input", "leakage", "id", "ignore"]

# DECIDE(me) [G1]: the role of each of the 19 columns, with a one-line reason.
# TODO [G1]: fill COLUMN_ROLES from that decision.
COLUMN_ROLES: dict[str, Role] = {}


def columns_with_role(role: Role) -> list[str]:
    """Return the names of the columns that have this role, in a stable order."""
    # TODO [G1]: implement.
    raise NotImplementedError
