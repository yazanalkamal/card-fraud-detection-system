# owner: me
# What the resource blocks here must do:
#   - Cloud Run service running the image, as the least-privilege service account.
#   - Ignore changes to the image: CI deploys images, Terraform must not see drift.
#   - Secrets come from Secret Manager references, never values.
#
# TODO(me) [G5]: write the resource blocks.
