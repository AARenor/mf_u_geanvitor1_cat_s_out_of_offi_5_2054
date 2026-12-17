#!/usr/bin/env python3
"""Write the cat out-of-office line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "She left Sunday and took the good blanket. I have been sleeping in the laundry basket. Nothing in this inbox is urgent enough to get me out of it."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
