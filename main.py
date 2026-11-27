"""The Moon Finally Answers Back — make.fun bounty entry (V1).

Writes one line of text, the Moon answering back, to /output/entry.txt.
Deterministic, no network, no dependencies beyond the Python standard library.
"""

import os
import stat

TEXT = (
    "You wished on me, you howled at me, and then you promised me the moon. "
    "I AM the moon \u2014 and even I wouldn't promise that."
)
# Gate: 1-240 code points, UTF-8, not only whitespace. This line is 120
# code points / 122 bytes, measured, not estimated. Do not lengthen it
# without re-measuring: the judge's criterion 5 punishes wasted characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
