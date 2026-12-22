#!/usr/bin/env python3
"""The mosquito's alibi, in one line.

A laundry chair at 3:04 a.m., a left ankle, and a calf already
listed for the cousins: the bite is done and the consequences
are still checking in.
"""
import os

LINE = (
    "3:04 a.m. by the laundry chair: bit your left ankle, "
    "listed your calf on Airbnb for my cousins."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
