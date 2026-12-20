#!/usr/bin/env python3
"""Toddler's One-Line Negotiation - make.fun one-line comedy entry.

Writes one funny line (at most 120 characters) spoken by a toddler
negotiating with a parent to /output/entry.txt, with no trailing
newline, and prints it. Deterministic, standard library only.

Draft candidates considered:
  a) I not sleepy, my eyes just practicing closing for tomorrow.
  b) One more story and I go sleep forever, promise, until morning.
  c) If I eat the broccoli it grows in my tummy and I become a tree.
  d) You said one more story, that was the title, it didn't start yet.
"""

import os
import stat
import tempfile

# Final: "so it doesn't count" is pure playground law and lands
# the punchline at the very end, where a toddler would put it.
# The cover loophole is the negotiation: the promised story, by
# toddler accounting, has not been spent yet.
LINE = (
    "Mommy, you said ONE more story - that was only the cover, "
    "the story didn't start yet, so it doesn't count!"
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def _write_atomic(path: str, text: str) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    try:
        _write_atomic(OUTPUT_PATH, LINE)
    except OSError:
        _write_atomic(FALLBACK_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
