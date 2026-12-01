"""One Pack, One Seriously Upgraded Bowl.

Writes a single funny line celebrating turning ONE pack of instant
noodles into a seriously upgraded bowl. Deterministic, stdlib-only,
no clock, no randomness, no network, no file reads outside the repo.
"""

import os
import sys

LINE = (
    "One noodle pack went in, and out came a steaming, "
    "egg-crowned, chilli-glossed bowl of pure comfort \u2014 "
    "instant noodles, but make it royalty."
)

MAX_CHARS = 140


def main():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        sys.stderr.write("error: entry must be exactly one line\n")
        return 1
    if len(line) > MAX_CHARS:
        sys.stderr.write(
            "error: entry is %d chars, over the %d limit\n"
            % (len(line), MAX_CHARS)
        )
        return 1
    if not line:
        sys.stderr.write("error: entry is empty\n")
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
