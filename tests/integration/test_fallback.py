# owner: me
"""Proves: when the model times out or Redis is down, the service still answers,
using the rule, and says so in model_version.

You decide WHAT is checked and the EXPECTED values. The agent may write fixtures.

Runs against real Redis (testcontainers). Think: how do you make Redis 'down' in a test?
"""

import pytest


@pytest.mark.skip(reason="TODO(me) [G3]")
def test_todo():
    """Replace this with your real tests."""
    # TODO(me) [G3]: write the assertions.
