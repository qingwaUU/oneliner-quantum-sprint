"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one line — something a quantum computer would say —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt locally).
"""

import os

ENTRY = "I don't have bugs — I live in a superposition of working and broken, and every time you check the logs you collapse me to the wrong one."


def validate(line: str) -> None:
    """The entry must be one line of 1-280 characters, not only whitespace."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError(
            f"entry is {len(line)} characters, exceeding the 280-character limit"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
