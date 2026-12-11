#!/usr/bin/env python3
"""The funniest one-line thing a dying laptop says before going dark.

Entry for the make.fun bounty
u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.

The gate is simple: write exactly one English line, 1-120 characters,
to /output/entry.txt. The line itself does the work -- a laptop at 1%,
screen flickering, fan at full scream, spending its last breath on the
one betrayal it never forgave.
"""

import os
import sys

# The last words. Every laptop owner has heard that fan; almost none of
# them did anything about it. The punchline lands on the final word.
LINE = (
    "My fan screamed for help for two years. "
    "You bought noise-cancelling headphones."
)

MIN_CHARS = 1
MAX_CHARS = 120

# The harness reads this path; ENTRY_OUTPUT only exists so the entry can
# be smoke-tested locally without touching the real /output directory.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly if the text would not pass the bounty's gate."""
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"gate is {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> int:
    # Validate before writing, so a bad edit to LINE can never produce
    # a silently-invalid entry file.
    check_gate(LINE)

    # Create the output directory if it is missing, but never remove it:
    # the harness may mount other things alongside entry.txt.
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    # Read it back and re-check what actually landed on disk, trailing
    # newline aside -- the file, not the constant, is what gets judged.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read().rstrip("\n")
    check_gate(written)
    if written != LINE:
        raise ValueError("entry.txt does not match the intended line")

    print(f"wrote {len(written)} characters to {OUTPUT_PATH}: {written}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
