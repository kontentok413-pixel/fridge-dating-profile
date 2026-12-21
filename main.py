"""Write a single-line dating profile written by your fridge."""

import os
from pathlib import Path

MAX_CHARS = 200
PROFILE_LINE = (
    "My owner is ready to commit: he's stayed faithful to an open can of "
    "tomato paste under a saucer on my top shelf since October, so if things "
    "turn sour, he won't even notice."
)


def validate_line(line: str) -> bytes:
    """Validate that the entry is a non-empty single UTF-8 line within limit."""
    if not isinstance(line, str):
        raise ValueError("Entry must be a string.")
    if not line.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in line or "\r" in line or len(line.splitlines()) != 1:
        raise ValueError("Entry must be a single line with no line breaks.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters (got {len(line)}).")
    return line.encode("utf-8")


def main() -> None:
    encoded = validate_line(PROFILE_LINE)
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_dir) if raw_dir else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(encoded)
    print(f"Wrote {len(PROFILE_LINE)} chars ({len(encoded)} bytes) to {output_path}")


if __name__ == "__main__":
    main()
