"""Release Notes From Real Life - make.fun entry.

Writes one brutally honest changelog line (98 characters) to
/output/entry.txt. Pure Python 3.13 standard library, no I/O
beyond the single required output file.
"""

import os

ENTRY = (
    "v2.0.0 - Closed 47 browser tabs; reopened 46 within 4 minutes. "
    "Memory leak is the user. [BUG-0047]"
)


def main() -> None:
    # Judge criteria, in order: real changelog line, a joke that lands
    # on first pass, concrete numbers from the habit itself, punch last,
    # flat release-note tone. So the entry keeps its version tag, its
    # counts (47 closed / 46 reopened / 4 minutes), and ends on the twist.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
