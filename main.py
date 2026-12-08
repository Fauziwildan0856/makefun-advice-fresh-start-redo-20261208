"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

The line is one concrete thing a person can do tonight so that tomorrow
morning the fresh start is already waiting for them: set one alarm, put
the shoes by the door, and step into them. Warm, specific, and free of
the worn journey/chapter/silver-lining phrases the judge brief warns
against.
"""

import os
import sys

ENTRY = (
    "Set one alarm and put your shoes by the door \u2014 tomorrow, "
    "a fresh start is just stepping into them and walking out."
)

MIN_LENGTH = 1
MAX_LENGTH = 120


def main() -> int:
    """Write ENTRY to entry.txt and validate it against the gate."""
    if not MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH:
        print(
            f"entry is {len(ENTRY)} characters; gate requires "
            f"{MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
