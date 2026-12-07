---
id: D002
status: accepted
---

# D002 Environment

| Choice | Decision | Why |
|---|---|---|
| OS | Native Windows 11 + Docker Desktop | Repo, Obsidian, GPU and Claude Code work directly. Docker gives Linux where needed. |
| Python | 3.12 (pinned with uv) | Every package in the stack has wheels |
| GPU | Local RTX 5070, 12 GB | Better than free cloud GPUs, no cut-offs |
| PyTorch | CUDA build on Windows, CPU build on Linux (CI, image) | Fast training, small image |
| Notes | Obsidian vault = `docs/` | Notes are versioned with the code |
| GitHub | Public repo on the personal account | CV project, free CI minutes |
| GCP | One project only for this repo, $20/month budget alert (50/90/100%) | Clean billing, clean destroy |
| Coding practice | Dropped (see [[D003-ownership-change]]) | Practice is now plan, review and debug |
