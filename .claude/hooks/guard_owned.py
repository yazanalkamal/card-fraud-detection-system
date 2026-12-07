# code: agent
"""PreToolUse hook: no code without the user's approved plan (rule 1 of D003).

Claude writes all the code, but only for a step the user planned first, in plain words.
A plan lives in docs/plans/P###-*.md. Its frontmatter has:

    status: approved        (draft | approved | done)
    files:
      - src/fraud/data/columns.py
      - tests/unit/*.py      (glob patterns are fine)

- Edit/Write/MultiEdit/NotebookEdit on a CODE file: allowed only if an approved plan lists it.
- Docs, notes and Claude Code config (docs/, .claude/, root *.md): always allowed.

Exit code 2 blocks the call and shows stderr to Claude.
"""

import fnmatch
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
CODE_DIRS = ("src/", "tests/", "infra/", "loadtest/", "docker/", "notebooks/", ".github/")
CODE_ROOT_FILES = ("pyproject.toml",)


def approved_patterns() -> list[str]:
    patterns: list[str] = []
    for plan in sorted((ROOT / "docs" / "plans").glob("P*.md")):
        text = plan.read_text(encoding="utf-8", errors="ignore")
        match = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
        if not match:
            continue
        front = match.group(1)
        if not re.search(r"^status:\s*approved\s*$", front, re.MULTILINE):
            continue
        in_files = False
        for line in front.splitlines():
            if line.startswith("files:"):
                in_files = True
            elif in_files and line.strip().startswith("- "):
                patterns.append(line.strip()[2:].strip().strip("\"'"))
            elif in_files and line and not line.startswith(" "):
                in_files = False
    return patterns


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0

    tool_input = event.get("tool_input") or {}
    raw_path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not raw_path:
        return 0

    path = Path(raw_path)
    if not path.is_absolute():
        path = Path(event.get("cwd") or ROOT) / path
    try:
        rel = path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return 0  # outside the repo

    is_code = rel.startswith(CODE_DIRS) or rel in CODE_ROOT_FILES
    if not is_code:
        return 0

    if any(fnmatch.fnmatch(rel, pattern) for pattern in approved_patterns()):
        return 0

    print(
        f"BLOCKED: no approved plan lists {rel}.\n"
        "Rule 1: the user writes the plan in plain words BEFORE any code.\n"
        "Use the `plan` skill: ask the user for the plan, save it in docs/plans/, "
        "list this file under files:, and get the user's OK (status: approved).",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
