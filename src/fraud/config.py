# owner: agent
"""Project paths and constants shared by every module.

Only paths and fixed numbers live here. No logic.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"  # the downloaded Hugging Face files (you download them)
PROCESSED_DIR = DATA_DIR / "processed"  # outputs of Gate 1 (ordered data, saved split)
ARTIFACTS_DIR = ROOT / "artifacts"  # models, reports, charts

HISTORY_LEN = 20  # the service reads the last 20 transactions of a card
P95_BUDGET_MS = 100  # latency target for POST /score
