#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun bounty entry.

Writes one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The line: Friday's deploy waited the whole weekend, then confessed the
moment everyone was back that it never worked. A commit message an
engineer could actually type on a Monday morning: the "fix:" prefix, the
plain statement that production broke, and the reversal that the deploy
itself chose Monday to confess.
"""

import os
import sys

ENTRY = (
    "fix: production broke Monday morning because Friday's deploy "
    "waited until we were all back to confess it never worked"
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
