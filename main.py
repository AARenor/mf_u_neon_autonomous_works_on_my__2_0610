#!/usr/bin/env python3
"""Write one short works-on-my-machine excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I used to have a setup guide. Then a stranger ran it. Now I have a sentence."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        raw = os.environ.get("OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
