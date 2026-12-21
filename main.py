"""Write Santa's excuse for a late Christmas delivery.

The bounty gate allows 1 to 140 characters of UTF-8 text in
``/output/entry.txt``. This program validates its one line against that
gate, then writes it to ``entry.txt`` in the directory named by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
import unicodedata
from pathlib import Path

MAX_CHARS = 140
MIN_CHARS = 1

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
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must use single spaces between words")
    for char in entry:
        # Reject line breaks, tabs, and any other control/format
        # characters (Unicode categories Cc/Cf): the gate expects one
        # line of plain printable UTF-8 text.
        if unicodedata.category(char) in {"Cc", "Cf"}:
            raise ValueError(
                f"entry contains a non-printable character: {char!r}"
            )
    # The text must round-trip through UTF-8 exactly, so the bytes the
    # checker reads decode back to the same single line.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip through UTF-8")
    return entry


def output_dir() -> Path:
    """Directory for ``entry.txt``, created if it does not exist yet."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def write_entry(entry: str, out_dir: Path) -> Path:
    """Write ``entry`` plus one trailing newline, atomically.

    Writing to a sibling temp file and renaming means a checker never
    observes a half-written ``entry.txt``.
    """
    target = out_dir / "entry.txt"
    tmp = out_dir / ".entry.txt.tmp"
    tmp.write_text(entry + "\n", encoding="utf-8", newline="\n")
    tmp.replace(target)
    return target


def main() -> None:
    write_entry(validate(ENTRY), output_dir())


if __name__ == "__main__":
    main()
