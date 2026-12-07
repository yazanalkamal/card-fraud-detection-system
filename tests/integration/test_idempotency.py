# owner: me
"""Proves: the same request sent 5 times AT THE SAME TIME creates one record
in Postgres and adds the payment to the card history once.

You decide WHAT is checked and the EXPECTED values. The agent may write fixtures.

Runs against real Postgres and Redis (testcontainers).
"""

import pytest


@pytest.mark.skip(reason="TODO(me) [G3]")
def test_todo():
    """Replace this with your real tests."""
    # TODO(me) [G3]: write the assertions.
