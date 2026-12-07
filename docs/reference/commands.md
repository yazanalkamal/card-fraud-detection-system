# Commands

| I want to | Command |
|---|---|
| Install Gate 0/1 tools | `uv sync` |
| Add Gate 2 tools | `uv sync --group ml` |
| Run tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Auto-format | `uv run ruff format .` |
| See open TODOs for a gate | `rg "TODO\(me\) \[G1\]"` |
| Start MLflow UI (G2+) | `uv run mlflow ui` |

## Session words

| Say | What happens |
|---|---|
| (anything, at the start) | Session board + one suggested task |
| "hint" or "stuck" | Hint ladder for my own code |
| "done", "bye", "stop" | Session closes: log + next step saved |
