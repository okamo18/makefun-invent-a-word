#!/usr/bin/env python3
"""Entrypoint for the Invent a Word We Need bounty.

Writes one coined word with a one-line definition — at most
140 characters — to entry.txt in the output directory.
"""
import os

LINE = "tabnesia — forgetting why you opened a browser tab the moment it loads."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    # The gate needs 1-140 characters of non-whitespace text.
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise SystemExit(f"invalid entry length: {len(LINE)} characters")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read it back: the coinage must survive the round trip as one line.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n" or "\n" in written.rstrip("\n"):
        raise SystemExit("entry.txt did not round-trip as a single line")
    print(f"wrote entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
