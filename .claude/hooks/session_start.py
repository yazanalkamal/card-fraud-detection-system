# code: agent
"""SessionStart hook: load the project state into Claude's context.

Reads docs/00-home.md (frontmatter: active_gate, session, next_step), counts the open
"DECIDE(me) [<gate>]" and "TODO [<gate>]" markers, and lists open plans.
Whatever this prints becomes context for Claude, so nothing depends on memory.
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


def find_markers(kind: str, gate: str) -> list[str]:
    marker = re.compile(re.escape(kind) + r" \[" + re.escape(gate) + r"[\]-]")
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


def open_plans() -> list[str]:
    plans = []
    for plan in sorted((ROOT / "docs" / "plans").glob("P*.md")):
        status = read_frontmatter(plan).get("status", "?")
        if status in ("draft", "approved"):
            plans.append(f"{plan.stem} ({status})")
    return plans


def main() -> int:
    home = ROOT / "docs" / "00-home.md"
    if not home.is_file():
        return 0
    state = read_frontmatter(home)
    gate = state.get("active_gate", "?")
    decide = find_markers("DECIDE(me)", gate)
    todo = find_markers("TODO", gate)
    plans = open_plans()

    print("=== Card fraud workspace: session board ===")
    print(f"Active gate: {gate}   Sessions so far: {state.get('session', '0')}")
    print(f"Next step saved last time: {state.get('next_step', '(none)')}")
    print(f"Open DECIDE(me) in {gate}: {len(decide)}   Open TODO in {gate}: {len(todo)}")
    for hit in decide[:10]:
        print(f"  - decide: {hit}")
    print(f"Open plans: {', '.join(plans) if plans else 'none'}")
    print(
        "Instruction for Claude: in your FIRST reply, run the `start` skill: show this board as a "
        "short table, suggest ONE task (usually the saved next step), and follow CLAUDE.md."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
