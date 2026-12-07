# code: agent | decisions: me
# What the resource blocks here must do:
#   - Cloud Run service running the image, as the least-privilege service account.
#   - Ignore changes to the image: CI deploys images, Terraform must not see drift.
#   - Secrets come from Secret Manager references, never values.
#
# DECIDE(me) [G5]: every setting above that has a choice (you say what and why).
# TODO [G5]: write the resource blocks.
