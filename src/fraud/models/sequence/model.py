# code: agent | decisions: me
"""A small transformer over a card's last 20 transactions.

Target size: 2 layers, about 0.5M parameters.

What it must do:
- Read one sequence (20 earlier transactions + the current payment).
- Output a fraud score for the current payment.
- Also output an embedding (a vector) for the blend stretch goal.

Rules:
- Print the parameter count. tests/unit/test_sequence.py checks it.
- Must run on CPU for serving. Measure latency per request.
"""

# DECIDE(me) [G4]: the shape (layers, width, heads) within about 0.5M params.
# TODO [G4]: the model class.
