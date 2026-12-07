# owner: agent
"""SessionStart hook: load the project state into Claude's context.

Reads docs/00-home.md (frontmatter: active_gate, session, next_step) and counts the
open "TODO(me) [<gate>]" markers. Whatever this prints becomes context for Claude,
so nothing depends on Claude's memory between sessions.
"""

import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
SCAN_DIRS = ["src", "tests", "infra", "loadtest"]
SKIP_PARTS = {".venv", ".terraform", "__pycache__"}


def read_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    data: dict[str, str] = {}
    if match:
        for line in match.group(1).splitlines():
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip().strip('"')
    return data


def open_todos(gate: str) -> list[str]:
    marker = re.compile(r"TODO\(me\) \[" + re.escape(gate) + r"[\]-]")
    hits: list[str] = []
    for d in SCAN_DIRS:
        for path in (ROOT / d).rglob("*"):
            if not path.is_file() or SKIP_PARTS & set(path.parts):
                continue
            if path.suffix not in {".py", ".tf"}:
                continue
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
            for n, line in enumerate(lines, 1):
                if marker.search(line):
                    hits.append(f"{path.relative_to(ROOT).as_posix()}:{n}")
    return hits


def main() -> int:
    home = ROOT / "docs" / "00-home.md"
    if not home.is_file():
        return 0
    state = read_frontmatter(home)
    gate = state.get("active_gate", "?")
    session = state.get("session", "0")
    todos = open_todos(gate)

    print("=== Card fraud workspace: session board ===")
    print(f"Active gate: {gate}   Sessions so far: {session}")
    print(f"Next step saved last time: {state.get('next_step', '(none)')}")
    print(f"Open TODO(me) markers in {gate}: {len(todos)}")
    for hit in todos[:10]:
        print(f"  - {hit}")
    print(
        "Instruction for Claude: in your FIRST reply, run the `start` skill: show this board as a "
        "short table, suggest ONE task (usually the saved next step), and follow CLAUDE.md."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
