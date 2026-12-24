"""Write the Wisp Open golf card to /output/entry.png.

The card (draw.py) records silver-wren-74's round: hole 1 sum 148 bytes,
hole 2 fizz 362 bytes, hole 3 letters 291 bytes — 801 bytes total.
The Wisp programs themselves live in wisp/ beside this file.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT, "entry.png"))


if __name__ == "__main__":
    main()
