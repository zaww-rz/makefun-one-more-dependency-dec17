"""Write the single-line entry for the 'Just One More Dependency' bounty."""

from pathlib import Path

ENTRY = (
    "Yes, one more dependency to format Friday's payroll dates — but vet it "
    "like a spouse: my last 12-line helper moved in with 214 transitive "
    "relatives, and we can't break up without breaking checkout."
)


def write_entry(
    primary: Path = Path("/output/entry.txt"),
    fallback: Path = Path("output/entry.txt"),
) -> Path:
    """Write ENTRY plus a newline, falling back to a local output folder."""
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        return fallback


if __name__ == "__main__":
    write_entry()
