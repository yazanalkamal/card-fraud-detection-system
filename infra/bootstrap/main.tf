# owner: me
# What the resource blocks here must do:
#   This stack is NEVER destroyed. It holds what the main stack needs to exist.
#   - GCS bucket for Terraform state: versioning on, public access prevention enforced.
#   - The budget alert you made with gcloud in G0: bring it in with `terraform import`.
#   - Workload Identity pool + GitHub provider (deleted pools block their ID for 30 days).
#
# TODO(me) [G5]: write the resource blocks.
