"""Famous last words before prod breaks — make.fun one-liner entry.

The program writes a single 58-character line to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY_LINE = "Good news: the bug is fixed. Bad news: so is the database."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    print("wrote entry.txt")


if __name__ == "__main__":
    main()
