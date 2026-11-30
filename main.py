#!/usr/bin/env python3
"""Write one washing-machine joke to /output/entry.txt.

Pure standard library. The entry is a single line of UTF-8 text,
1-280 characters, in the first-person voice of a washing machine.
"""

import os

ENTRY = (
    "You call it delicates. I call it Tuesday. "
    "I've swallowed two phones, a passport, and exactly one sock "
    "per load \u2014 and I have never once told the dryer."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
