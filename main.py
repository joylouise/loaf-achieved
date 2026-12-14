"""Loaf Achieved: a flour-dusted robot's first sourdough.

Entry for the make.fun bounty of the same name. The picture was made for
this bounty in the build session: a tiny earnest kitchen robot, apron and
face dusted white, one amber eye glowing and the other squinting with
pride, hoisting a board whose lopsided sourdough loaf sags off the edge
while the flour bag it lost to slumps at its feet. This program delivers
that exact picture, byte for byte, on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "loaf.jpg")
TARGET = "/output/entry.png"


def main():
    with open(SOURCE, "rb") as fh:
        head = fh.read(2)
    if head != b"\xff\xd8":  # JPEG magic; the gate accepts PNG or JPEG
        raise SystemExit("loaf.jpg is not a JPEG")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
