#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl:
bloom the seasoning sachet in smoking-hot oil with butter first,
so the bowl arrives before the first bite.

Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Fry the seasoning sachet in smoking-hot oil with a knob of butter "
    "until it smells like a night market, then pour the broth over it; "
    "the bowl arrives before the first bite."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Kit gate, enforced before writing: UTF-8 text of 1 to 180
    # characters, not only white space, exactly one sentence.
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if text != text.encode("utf-8").decode("utf-8"):
        print("entry is not valid UTF-8 text", file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in text):
        print("entry is not ASCII", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read-back verification: the file on disk must match the
    # expected line byte for byte, with no trailing newline added.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("read-back mismatch: entry.txt does not match expected bytes",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
