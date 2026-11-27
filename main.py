#!/usr/bin/env python3
"""Invent a Word We Need — make.fun entry.

Writes one invented word with a one-line definition to
/output/entry.txt. Python 3.13 standard library only; fully
deterministic: the same bytes on every run.
"""

import os
import shutil

# The entry: "goodbyeloop" names the chain of repeated farewells at
# the door — a moment English has no single word for. The definition
# is one line and self-contained, and the whole entry is 113 characters.
ENTRY = "goodbyeloop — The string of extra goodbyes two people exchange at the door before either of them actually leaves."

OUTDIR = os.environ.get("OUTDIR", "/output")


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself: the grader mounts it, and deleting it fails.
    for name in os.listdir(OUTDIR):
        path = os.path.join(OUTDIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(OUTDIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
