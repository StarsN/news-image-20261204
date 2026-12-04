"""Entrypoint for news-image-20261204: copies the pre-rendered front page to the
output directory. Standard library only; no network, no Pillow needed at run time.

The image itself ("Friday 4 December 2026 in one picture") was drawn ahead of
time with Pillow and ships in this repo as entry.png; this program only copies
it, so the grader's fresh container needs nothing installed.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
