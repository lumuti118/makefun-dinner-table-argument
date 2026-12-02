"""make.fun entry: The Dinner Table Argument Line.

Writes the one-line unpopular food opinion to entry.txt in OUTPUT_DIR.
"""

import os

ENTRY = """Nobody at this table actually likes the stuffing — we all just agreed to lie to Grandma in 1998, and now we're too scared to stop."""
# The line above is the final entry line: do not edit it. It must stay
# within the competition's 1-180 character gate (130 characters) and be
# written byte-identical, with no trailing newline, to entry.txt.


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
