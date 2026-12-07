# code: agent | decisions: me
"""Shadow mode: the model that did NOT ship scores the same requests silently.

What it must do:
- Score each request with the shadow model too, without changing the live decision.
- Never make the live request slower or fail because of the shadow model.
- Save both decisions so you can build the shadow comparison table.
"""

# DECIDE(me) [G6]: which model runs in shadow, and what is saved.
# TODO [G6]: implement.
