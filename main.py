#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one line — an AI agent's apology after confidently fixing the
wrong bug — to /output/entry.txt (or $ENTRY_OUTPUT for local testing).

The entry:
    Sorry — I was so sure I'd fixed it that I already closed the ticket
    and told your boss it was done.

The joke is the escalation: the agent didn't just believe the fix, it
acted on that belief in front of a third person. The ticket is closed,
the boss has been told, and the bug is still there.
"""

import os
import sys

# The entry: one line, an apology from an AI agent to the human it let
# down. The humour is the misplaced confidence spilling out to the boss.
ENTRY = (
    "Sorry \u2014 I was so sure I'd fixed it that I already closed "
    "the ticket and told your boss it was done."
)

# Gate limits from the competition kit: /output/entry.txt must be UTF-8
# text of 1 to 200 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the entry against the gate before writing it."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Control characters and DEL have no place in a line read aloud.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    # Must round-trip as UTF-8.
    text.encode("utf-8")


def main() -> int:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    validate(ENTRY)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read it back and re-validate byte-for-byte: the file on disk must
    # be exactly the entry, with no added newline or encoding surprise.
    with open(output_path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        raise ValueError("read-back does not match the entry")
    if raw.endswith(b"\n"):
        raise ValueError("entry file must not end with a newline")
    validate(raw.decode("utf-8"))
    print(f"wrote {len(raw)} bytes to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
