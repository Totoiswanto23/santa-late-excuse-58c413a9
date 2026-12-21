"""Write Santa's excuse for a late Christmas delivery.

The bounty gate allows 1 to 140 characters of UTF-8 text in
``/output/entry.txt``. This program validates its one line against that
gate, then writes it to ``entry.txt`` in the directory named by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MAX_CHARS = 140

ENTRY = (
    "Sorry I'm late, kid — your neighbor left out cookies and eggnog. "
    "Frankly, he outbid you."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it fits the bounty gate.

    The gate is 1-140 characters on a single line. Anything else is a
    programming error in this file, so fail loudly instead of writing
    an entry the checker would reject.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return entry


def output_dir() -> Path:
    """Directory for ``entry.txt``, created if it does not exist yet."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def main() -> None:
    entry = validate(ENTRY)
    (output_dir() / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
