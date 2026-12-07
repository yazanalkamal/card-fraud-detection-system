# code: agent | decisions: me
"""Proves: when the model times out or Redis is down, the service still answers,
using the rule, and says so in model_version.

You decide WHAT is checked and the EXPECTED values. The agent writes the test code.

Runs against real Redis (testcontainers). Think: how do you make Redis 'down' in a test?
"""

import pytest


@pytest.mark.skip(reason="TODO [G3]")
def test_todo():
    """Replace this with your real tests."""
    # DECIDE(me) [G3]: what is checked and the expected values.
    # TODO [G3]: write the tests from that decision.
