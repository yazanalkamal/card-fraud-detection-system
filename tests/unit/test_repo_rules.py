# code: agent
"""Repo rules that must always hold. These run in CI from Gate 0.

1. Every Python and Terraform file has a header tag on its first line (D003):
   "# code: agent" or, when the file carries the user's decisions,
   "# code: agent | decisions: me".
2. A file with "decisions: me" holds at least one DECIDE(me) marker until the decisions
   are made, so the user's choices are never silently invented by the agent.
3. Every module in the `fraud` package can be imported.
"""

import importlib
import pkgutil
from pathlib import Path

import fraud

ROOT = Path(__file__).resolve().parents[2]
CHECKED_DIRS = ["src", "tests", "infra", "loadtest"]
SKIP_PARTS = {".venv", ".terraform", "__pycache__"}


def code_files() -> list[Path]:
    files: list[Path] = []
    for d in CHECKED_DIRS:
        for pattern in ("*.py", "*.tf"):
            files += [p for p in (ROOT / d).rglob(pattern) if not SKIP_PARTS & set(p.parts)]
    return files


HEADERS = ("# code: agent", "# code: agent | decisions: me")


def test_every_code_file_has_a_header_tag():
    missing = []
    for path in code_files():
        first_line = path.read_text(encoding="utf-8").splitlines()[:1]
        if not first_line or first_line[0] not in HEADERS:
            missing.append(str(path.relative_to(ROOT)))
    assert missing == [], f"Files without a header tag {HEADERS}: {missing}"


def test_decision_files_mark_open_decisions_or_link_a_plan():
    # A decision file must show where the decision lives: an open DECIDE(me) marker,
    # or (once decided) a "Decided in: P###" line that points to the user's plan.
    bad = []
    for path in code_files():
        text = path.read_text(encoding="utf-8")
        if text.startswith(HEADERS[1]) and "DECIDE(me)" not in text and "Decided in: P" not in text:
            bad.append(str(path.relative_to(ROOT)))
    assert bad == [], f"Decision files with no DECIDE(me) marker and no 'Decided in: P###': {bad}"


def test_every_module_imports():
    for module in pkgutil.walk_packages(fraud.__path__, prefix="fraud."):
        importlib.import_module(module.name)
