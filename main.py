"""The GPS Has No Idea Where You Are — entry program.

Writes one joke line, in the voice of a GPS unit speaking to a driver
who is completely lost, to /output/entry.txt.
"""

import os

JOKE = "Turn left in 200 metres. There is no road. There has never been a road."


def main() -> None:
    # Enforce the sealed scorer's gate before writing: UTF-8 text of
    # 1 to 200 characters, not only white space.
    line = JOKE.strip()
    if not line or len(line) > 200:
        raise ValueError("entry line must be 1-200 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
