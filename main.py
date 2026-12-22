#!/usr/bin/env python3
"""The mosquito's alibi, in one line.

The pillow's cold side at 3:08 a.m., a left earlobe, and the
right one already sublet to her sister: the bite is done and
the tenancy is still expanding.
"""
import os

LINE = (
    "3:08 a.m. on the pillow's cold side: bit your left earlobe, "
    "sublet your right one to my sister."
)


def check(line):
    # The gate allows 1..100 characters; the brief wants the exact
    # time, a place in the room, and the bite spot, all in one line.
    assert 1 <= len(line) <= 100, len(line)
    assert "3:08 a.m." in line
    assert "pillow's cold side" in line
    assert "left earlobe" in line
    assert "sublet" in line  # the punch: she is the landlord now
    assert "\n" not in line


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
