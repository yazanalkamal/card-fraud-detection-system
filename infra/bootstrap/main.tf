# code: agent | decisions: me
# What the resource blocks here must do:
#   This stack is NEVER destroyed. It holds what the main stack needs to exist.
#   - GCS bucket for Terraform state: versioning on, public access prevention enforced.
#   - The budget alert you made with gcloud in G0: bring it in with `terraform import`.
#   - Workload Identity pool + GitHub provider (deleted pools block their ID for 30 days).
#
# DECIDE(me) [G5]: every setting above that has a choice (you say what and why).
# TODO [G5]: write the resource blocks.
