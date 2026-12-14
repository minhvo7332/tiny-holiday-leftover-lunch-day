"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday for today to /output/entry.txt:
a name plus a one-line way to celebrate it, 1-140 characters, UTF-8.

The text is fixed and deterministic: the holiday is chosen at build
time (it is the entry itself), so every run writes the same bytes.
"""

import os
import stat

# The entry: two beats (cold pizza standing up -> an 11-minute nap)
# with a counted consequence (exactly 11 minutes).
ENTRY = (
    "Leftover-Lunch Day: eat yesterday's cold pizza standing up, "
    "then nap for exactly 11 minutes."
)


def main() -> None:
    # Gate: 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"

    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # The grader reads outputs as another user: leave the file
    # world-readable (mode 0644).
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
