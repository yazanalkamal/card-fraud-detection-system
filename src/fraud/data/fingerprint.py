# code: agent | decisions: me
"""Check the downloaded files against the dataset's FINGERPRINT.json.

Proves your copy of the data is byte-for-byte the published one, so your numbers are
comparable to the published baselines and to each other.

Decided in: P001
- Check only the SHA-256 of each file listed in FINGERPRINT.json["sha256_files"]. No counts.
- A changed or missing file: FAIL and exit code 1 (offline fails fast).
- Files that are not in the list (README.md, LICENSE, baselines/) are ignored.

Run from the repo root:
    uv run python -m fraud.data.fingerprint
"""

import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from fraud.config import RAW_DIR

FINGERPRINT_FILE = "FINGERPRINT.json"
CHUNK_BYTES = 1024 * 1024  # read 1 MB at a time, so a big file never sits in memory whole
ID_LENGTH = 12  # the short data fingerprint that goes into the ledger


@dataclass
class FileResult:
    name: str  # path inside the raw folder, as FINGERPRINT.json writes it
    status: str  # "OK", "CHANGED" or "MISSING"
    expected: str
    actual: str | None  # None when the file is missing


def sha256_of(path: Path) -> str:
    """The SHA-256 of a file's bytes, as 64 hex characters."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(CHUNK_BYTES):
            digest.update(chunk)
    return digest.hexdigest()


def check_files(raw_dir: Path) -> list[FileResult]:
    """Compare every file listed in FINGERPRINT.json with its expected hash."""
    listed = json.loads((raw_dir / FINGERPRINT_FILE).read_text(encoding="utf-8"))
    results = []
    for name, expected in listed["sha256_files"].items():
        path = raw_dir / name
        if not path.is_file():
            results.append(FileResult(name, "MISSING", expected, None))
            continue
        actual = sha256_of(path)
        status = "OK" if actual == expected else "CHANGED"
        results.append(FileResult(name, status, expected, actual))
    return results


def data_fingerprint(raw_dir: Path) -> str:
    """One short ID for this data version: the start of the hash of FINGERPRINT.json."""
    return sha256_of(raw_dir / FINGERPRINT_FILE)[:ID_LENGTH]


def main(raw_dir: Path = RAW_DIR) -> int:
    """Print one line per file and the result. Returns the exit code: 0 pass, 1 fail."""
    if not (raw_dir / FINGERPRINT_FILE).is_file():
        print(f"FAIL  no {FINGERPRINT_FILE} in {raw_dir}. Download the data first.")
        return 1

    results = check_files(raw_dir)
    print(f"Checking {len(results)} files in {raw_dir} ...")
    for r in results:
        if r.status == "OK":
            print(f"  OK       {r.name}")
        elif r.status == "MISSING":
            print(f"  MISSING  {r.name}")
        else:
            print(f"  CHANGED  {r.name}   expected {r.expected[:8]}...  got {r.actual[:8]}...")

    bad = [r for r in results if r.status != "OK"]
    if bad:
        print(f"FAIL  {len(bad)} of {len(results)} files do not match. Download again.")
        return 1

    print(f"PASS  {len(results)}/{len(results)} files match")
    print(f"Data fingerprint: {data_fingerprint(raw_dir)}     <- copy this into the ledger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
