"""The Dinner Table Argument Line — writes one sharp, funny, unpopular
food opinion to /output/entry.txt.

Stdlib only. The line is written directly by this program (no input
file is read), as a single plain-text sentence under 180 characters.
"""

import os

ENTRY = (
    "If you photograph your food before you taste it, "
    "you're not eating dinner, you're filing a report."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert len(line.split()) <= 25, "entry must be at most 25 words"
    assert line == line.strip(), "entry must not have leading/trailing space"
    assert line.endswith("."), "entry must be one complete sentence"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
