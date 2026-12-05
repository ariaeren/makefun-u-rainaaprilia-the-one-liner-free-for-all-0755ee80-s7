"""Entry for The One-Liner Free-for-All.

The program's only job: write the one-line entry to entry.txt inside the
grader's output directory. Plain UTF-8 text, no network, no dependencies.
"""

import os

LINE = "Minor cleanup: deleted 1,204 files and the 3 engineers who understood them, including me."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()