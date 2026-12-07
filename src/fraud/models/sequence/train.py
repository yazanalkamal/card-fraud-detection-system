# code: agent | decisions: me
"""Training loop for the transformer.

What it must do:
- Train on the train split, check the validation split after each epoch.
- Early stopping on a validation metric you choose (say why).
- Save a checkpoint each epoch, and resume from the last one if training stops.
- Fix random seeds. Log runs to MLflow.

Rules:
- The test split is never used here.
"""

# DECIDE(me) [G4]: the early-stopping metric and patience.
# TODO [G4]: the training loop.
