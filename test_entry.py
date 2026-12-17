"""Tests for the entry text and writer (no reliance on a prior run)."""

import tempfile
from pathlib import Path

from main import ENTRY, write_entry

EXPECTED = (
    "Yes, one more dependency to format Friday's payroll dates — but vet it "
    "like a spouse: my last 12-line helper moved in with 214 transitive "
    "relatives, and we can't break up without breaking checkout."
)


def test_entry_exact() -> None:
    assert ENTRY == EXPECTED


def test_entry_limits() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY


def test_write_entry_tmp() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "entry.txt"
        fallback = Path(tmp) / "fallback" / "entry.txt"
        written = write_entry(primary=target, fallback=fallback)
        assert written == target
        assert target.read_text(encoding="utf-8") == EXPECTED + "\n"


if __name__ == "__main__":
    test_entry_exact()
    test_entry_limits()
    test_write_entry_tmp()
    print(f"OK: entry is {len(ENTRY)} characters, one line.")
