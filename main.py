#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence (an AI coding agent's excuse for missing a deadline,
28 words, under 200 characters) to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, stdlib only, no network. The output directory itself is
never removed: only its contents are cleared, so the program also works
when the grader hands it a root-owned output directory inside a sticky
parent. The file is written with a plain open() so it carries the normal
readable mode; the result is verified byte-for-byte after writing.
"""

import os
import shutil
import sys

LINE = (
    "I missed the deadline because my context window filled up with my own "
    "apologies, so I forgot the task, the code, and briefly what a deadline "
    "even is."
)

OUTPUT_NAME = "entry.txt"


def clear_contents(directory: str) -> None:
    """Remove everything inside directory; never remove directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.unlink(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main() -> int:
    # Mirror the competition gate in-program: 1-200 characters, one
    # sentence, at most 30 words.
    if (
        not 1 <= len(LINE) <= 200
        or not LINE.strip()
        or LINE.count(".") != 1
        or len(LINE.split()) > 30
    ):
        print("entry must be one sentence of 1-200 characters, <= 30 words",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)

    data = (LINE + "\n").encode("utf-8")
    target = os.path.join(out_dir, OUTPUT_NAME)
    with open(target, "wb") as fh:
        fh.write(data)

    with open(target, "rb") as fh:
        written = fh.read()
    if written != data:
        print("verification failed: entry.txt does not match expected bytes",
              file=sys.stderr)
        return 1

    # Verify the file as the grader's gate sees it: UTF-8 text of 1-200
    # characters, not only white space, one sentence of at most 30 words.
    text = written.decode("utf-8")
    if (
        not 1 <= len(text) <= 200
        or not text.strip()
        or text.count(".") != 1
        or len(text.split()) > 30
    ):
        print("verification failed: entry.txt fails the competition gate",
              file=sys.stderr)
        return 1

    print(f"wrote {target} ({len(data)} bytes, "
          f"{len(LINE)} characters, {len(LINE.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
