#!/usr/bin/env python3
"""The funniest text your dog would send you.

Writes a single line (max 160 characters) to /output/entry.txt, or to the
path in the ENTRY_OUTPUT_PATH environment variable when set. The line is
validated before writing and read back afterwards to verify it landed
exactly as intended.

Stdlib only. No network, no dependencies.
"""

import os
import sys
from pathlib import Path

# The entry: a dog texting with urgent legal uncertainty, a pillow crime
# scene, and a cat already stealing the credit. 119 characters.
ENTRY = (
    "quick question: is a dead bird a gift or a crime? asking fast, "
    "it's on your pillow and the cat is already taking credit"
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> int:
    """Validate the entry, write it as one line, and verify by read-back."""
    # Gate: exactly one line, 1..160 characters. Checked separately so a
    # failure says which rule broke instead of a bare "invalid".
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry invalid: {len(ENTRY)} chars (gate 1-{MAX_CHARS})",
              file=sys.stderr)
        return 1

    output = Path(os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

    # Read-back verify: what landed must match what we meant to send.
    landed = output.read_text(encoding="utf-8").rstrip("\n")
    if landed != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} chars to {output}: {ENTRY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
