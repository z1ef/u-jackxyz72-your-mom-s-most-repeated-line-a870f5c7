#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes exactly one line (at most 200 characters) to /output/entry.txt:
the sentence this mom repeats most often, word for word the way she
says it — a phone-call opener with a second act.
"""

import os

LINE = (
    "It's your mother. I'm not angry, I'm just disappointed \u2014 and I've "
    "already told Auntie Mei, so now the whole family knows."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly one line.
    # The line is 121 characters, well under the 200-character gate.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
