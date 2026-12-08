"""One-line advice entry for make.fun: "One Line, Anyone: Advice for a Fresh Start".

Writes a single sentence of advice for someone starting over to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt),
then validates the sealed gate: UTF-8 text of 1 to 120 characters.
Standard library only.
"""

import os

ENTRY = "Set one alarm and put your shoes by the door \u2014 tomorrow, a fresh start is just stepping into them and walking out."


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside the 1-120 gate")
    if not ENTRY.strip():
        raise SystemExit("entry is blank")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back what was written: a silent write failure must fail loudly
    # here, not surface later as a gate rejection on the grader's side.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != ENTRY:
            raise SystemExit("read-back mismatch: entry.txt does not hold the entry")


if __name__ == "__main__":
    main()
