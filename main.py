#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry program for "Sofa Fluff Denial: Pairwise Image Judge".

The repository holds two programs.  artwork.py is the painter: a
Pillow program that draws the retriever, the rust-red sofa, the
burst cushion and the speech balloon from scratch, always to the
same bytes, because a fixed seed drives every random wobble.

This file is the delivery runner.  The grading sandbox offers only
the bare Python standard library -- no Pillow -- so the program
submitted for grading does not repaint anything.  It takes the
finished picture that ships beside it in this repository and puts
it where the grader looks:

    $MAKEFUN_OUTPUT_DIR/entry.png   when the variable is set,
    /output/entry.png               otherwise.

Before reporting success it compares the delivered byte count with
the shipped file: a short copy is an error, never a shrug.
"""

import os
import sys

NAME = "entry.png"
CHUNK = 16 * 1024


def shipped_picture():
    """Path of the finished painting, next to this source file."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), NAME)


def destination():
    """Path the grader reads the entry from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, NAME)


def carry(source, target):
    """Copy source to target in chunks; return the byte count moved."""
    moved = 0
    with open(source, "rb") as fin, open(target, "wb") as fout:
        while True:
            block = fin.read(CHUNK)
            if not block:
                break
            fout.write(block)
            moved += len(block)
    return moved


def main():
    source = shipped_picture()
    target = destination()
    if not os.path.isfile(source):
        sys.stderr.write("no painting to deliver: %s\n" % source)
        return 1
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    moved = carry(source, target)
    expected = os.path.getsize(source)
    if moved != expected:
        sys.stderr.write("delivery shrank: %d of %d bytes\n"
                         % (moved, expected))
        return 1
    print("delivered %s (%d bytes)" % (target, moved))
    return 0


if __name__ == "__main__":
    sys.exit(main())
