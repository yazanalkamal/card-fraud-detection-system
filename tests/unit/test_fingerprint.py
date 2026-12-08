# code: agent | decisions: me
"""Tests for the fingerprint check, on a tiny fake raw folder (no real data needed in CI).

Decided in: P001
A: all files match            -> PASS, exit 0
B: one file has 1 byte changed -> FAIL, exit 1, names the file
C: one file is missing         -> FAIL, exit 1, names the file
D: an extra file not listed    -> PASS (ignored)
"""

import hashlib
import json

import pytest

from fraud.data.fingerprint import main

FILES = {
    "data/part-00.parquet": b"fake parquet part zero",
    "episodes.parquet": b"fake episodes",
}


@pytest.fixture
def raw_dir(tmp_path):
    """A raw folder with 2 small files and a FINGERPRINT.json that lists their hashes."""
    for name, content in FILES.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    # Hashes made here with hashlib, not with the code under test.
    hashes = {name: hashlib.sha256(content).hexdigest() for name, content in FILES.items()}
    (tmp_path / "FINGERPRINT.json").write_text(json.dumps({"sha256_files": hashes}))
    return tmp_path


def test_a_all_files_match_passes(raw_dir, capsys):
    assert main(raw_dir) == 0
    out = capsys.readouterr().out
    assert "PASS" in out
    assert "Data fingerprint:" in out


def test_b_one_changed_byte_fails_and_names_the_file(raw_dir, capsys):
    path = raw_dir / "episodes.parquet"
    content = bytearray(path.read_bytes())
    content[0] ^= 1  # flip one bit of the first byte
    path.write_bytes(bytes(content))

    assert main(raw_dir) == 1
    out = capsys.readouterr().out
    assert "CHANGED  episodes.parquet" in out
    assert "FAIL" in out


def test_c_missing_file_fails_and_names_the_file(raw_dir, capsys):
    (raw_dir / "data/part-00.parquet").unlink()

    assert main(raw_dir) == 1
    out = capsys.readouterr().out
    assert "MISSING  data/part-00.parquet" in out
    assert "FAIL" in out


def test_d_extra_file_not_listed_is_ignored(raw_dir, capsys):
    (raw_dir / "README.md").write_text("not in the fingerprint list")

    assert main(raw_dir) == 0
    assert "PASS" in capsys.readouterr().out
