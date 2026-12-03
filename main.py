# This program writes a single one-line excuse for being late to work.
"""Write one line of text to <output dir>/entry.txt.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable, falling back to an `output/` folder next to this file.
The program is deterministic: it always writes the same line.
"""

import os

EXCUSE = "I left on time, then looked down and saw one slipper and one work shoe, so I had to run back home."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(entry_path, 0o644)

if __name__ == "__main__":
    main()
