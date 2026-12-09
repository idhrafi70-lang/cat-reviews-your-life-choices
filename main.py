"""Deterministic entry writer for the cat review (second revision)."""

import sys
from pathlib import Path

LINE = (
    "My human traded eight hours a day for a house he visits at night "
    "and a car that takes him away from it. I kept the house."
)


def main(argv: list[str]) -> int:
    if len(argv) > 2:
        raise SystemExit("usage: main.py [output_path]")

    if not 1 <= len(LINE) <= 199:
        raise SystemExit("entry must be between 1 and 199 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")

    output_path = Path(argv[1]) if len(argv) == 2 else Path("/output/entry.txt")
    expected = LINE.encode("utf-8")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(expected)

    actual = output_path.read_bytes()
    if actual != expected:
        raise SystemExit("byte verification failed after writing entry")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
