# owner: agent
"""PreToolUse hook: block Claude from changing files the user owns.

A file is the user's if one of its first 5 lines contains "owner: me".
- Changing an existing user file with Edit/Write/MultiEdit/NotebookEdit: blocked (exit 2).
- Creating a NEW file: allowed (stubs with a docstring and TODO only, see CLAUDE.md).

Claude Code sends the tool call as JSON on stdin. Exit code 2 blocks the call and
shows stderr to Claude.
"""

import json
import re
import sys
from pathlib import Path

OWNER_ME = re.compile(r"owner:\s*me\b")


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0  # not our business: never break the session on bad input

    tool_input = event.get("tool_input") or {}
    raw_path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not raw_path:
        return 0

    path = Path(raw_path)
    if not path.is_absolute():
        path = Path(event.get("cwd") or ".") / path
    if not path.is_file():
        return 0  # new file: allowed

    try:
        head = path.read_text(encoding="utf-8", errors="ignore").splitlines()[:5]
    except OSError:
        return 0

    if any(OWNER_ME.search(line) for line in head):
        print(
            f"BLOCKED: {path.name} is marked 'owner: me'. The user writes this file.\n"
            "Give a hint or an explanation in chat instead (hint ladder in CLAUDE.md).\n"
            "Only the user can hand it over, by changing the header to 'owner: agent'.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
