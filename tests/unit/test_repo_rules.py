# owner: agent
"""Repo rules that must always hold. These run in CI from Gate 0.

1. Every Python and Terraform file says who owns it on its first line.
2. Every module in the `fraud` package can be imported.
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


def test_every_code_file_has_an_owner_header():
    missing = []
    for path in code_files():
        first_line = path.read_text(encoding="utf-8").splitlines()[:1]
        if first_line not in (["# owner: me"], ["# owner: agent"]):
            missing.append(str(path.relative_to(ROOT)))
    assert missing == [], f"Files without '# owner: me' or '# owner: agent': {missing}"


def test_every_module_imports():
    for module in pkgutil.walk_packages(fraud.__path__, prefix="fraud."):
        importlib.import_module(module.name)
