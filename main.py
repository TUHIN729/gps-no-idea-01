#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

A GPS unit, calm and chirpy as ever, directs a driver who is
completely lost. The program writes exactly one spoken line of
GPS dialogue to /output/entry.txt.
"""

import os

LINE = "Turn left in 200 metres. There is no road. There has never been a road."

def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, not only whitespace. Refuse to write a line that
    # would fail it rather than submit an invalid entry.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} characters, outside the 1-200 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
