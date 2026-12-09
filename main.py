#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

Deterministic entry for the make.fun bounty
"Your Cat's One-Line Review of Your Life Choices"
(u-azazex-your-cat-s-one-line-review-of-your-life-101bca70).

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
not only white space. The program validates the line against that
gate before writing, writes the exact bytes (no trailing newline),
then reads the file back and byte-compares it with the expected
encoding, so a truncated or altered write fails loudly instead of
silently entering a different line.
"""

import hashlib
import os
import sys

LINE = (
    "My human pays extra for the sunny apartment, leaves before the sun "
    "arrives, returns after it leaves, and calls that a promotion. "
    "I get the warm floor."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate(line: str) -> bytes:
    """Return the UTF-8 bytes for `line` if it passes the gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newline characters")
    return line.encode("utf-8")


def main(argv: list[str]) -> int:
    output_path = argv[1] if len(argv) > 1 else os.environ.get(
        "OUTPUT_PATH", DEFAULT_OUTPUT
    )
    expected = validate(LINE)

    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "wb") as handle:
        handle.write(expected)

    with open(output_path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise RuntimeError(
            f"byte verification failed for {output_path}: "
            f"wrote {len(expected)} bytes, read back {len(written)} bytes"
        )
    # The gate counts characters, so re-check the bytes on disk decode
    # back to exactly the intended line within the 1-199 limit.
    decoded = written.decode("utf-8")
    if decoded != LINE or not (MIN_CHARS <= len(decoded) <= MAX_CHARS):
        raise RuntimeError(f"gate re-check failed for {output_path}")

    digest = hashlib.sha256(written).hexdigest()
    print(
        f"wrote {len(expected)} bytes ({len(LINE)} chars) to {output_path} "
        f"sha256={digest}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
