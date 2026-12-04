#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the entrant
and the make.fun judge AI to $MAKEFUN_OUTPUT_DIR/entry.txt.

The name: "Me, the Judge, and the $2 We're Fighting Over"

The entry is one fixed string, written verbatim every run:
deterministic, stdlib only, no network, no randomness, no input
files read. The same bytes come out on every run.

Why it works: it names exactly who is in the chat (me and the
judge), it is honest about what the chat is really about (the $2
prize), and the twist is that the judge is sitting in the group
chat while we fight over the money it decides. It reads like a
real group chat title — the "Me, X, and Y" format people actually
set — and it lands on the first read with no setup.
"""

import os
import sys

NAME = "Me, the Judge, and the $2 We're Fighting Over"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "."
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = NAME.strip()
    if not (1 <= len(text) <= 140):
        print(f"entry must be 1-140 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Read it back and verify byte-for-byte: what we wrote is what ships.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("verification failed: output differs from entry", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
