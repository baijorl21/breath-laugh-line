#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

The joke turns on a witness twist: the speaker lies to the dentist
about flossing, and his own gums volunteer as witnesses against him.
"""

import os

LINE = "I told my dentist I floss daily, and my gums immediately asked to be sworn in."


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    assert text, "entry must not be blank"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
