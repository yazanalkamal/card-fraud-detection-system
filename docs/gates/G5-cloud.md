---
gate: G5
status: locked
---

# G5 Cloud (Terraform)

**Ships:** a live URL on Cloud Run, all built by Terraform.

## Build

- Bootstrap stack (never destroyed): state bucket, budget (import), WIF pool.
- Main stack: Artifact Registry, versioned model bucket, Cloud Run, IAM, secrets.
- GitHub Actions deploys on push through Workload Identity (no key files).
- Price Cloud SQL and Memorystore BEFORE turning them on.

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [ ] A live URL works.  
  proof: 
- [ ] Cold start measured, in the [[ledger]].  
  proof: 
- [ ] One rollback done.  
  proof: 
- [ ] `terraform destroy` then `terraform apply` on the main stack, zero manual steps.  
  proof: 
- [ ] `terraform plan` shows no drift.  
  proof: 
- [ ] No secret in the repo, the image or the Terraform state.  
  proof: 
- [ ] Decision: Cloud Run, not GKE (with numbers).  
  proof: 
- [ ] Decision: managed services vs cheaper options (with numbers).  
  proof: 
- [ ] Every plan of this gate is done, every file passed review in [[ownership]].  
  proof: 
- [ ] Bug drill closed and logged in the [[ledger]].  
  proof: 

## Decisions I own (each goes into a plan, in my words)

- [ ] The roles of each service account, and why
- [ ] Cloud Run settings (min instances, concurrency, memory)
- [ ] Managed services vs cheaper options
- [ ] How a rollback is done

## Files (Claude writes them after my plan; I review each one)

- `infra/bootstrap/main.tf`
- `infra/main/registry.tf`, `storage.tf`, `run.tf`, `iam.tf`, `secrets.tf`
- `infra/*/providers.tf`, `variables.tf`, `backend.tf`
- `.github/workflows/deploy.yml`

## Concepts I learn here (just in time)

- Terraform state and remote backends
- IAM least privilege
- Workload Identity Federation (OIDC)
- Cloud Run: cold starts, concurrency, revisions
- Secret Manager
- Cloud cost: what is always-on vs pay-per-use

## Notes
