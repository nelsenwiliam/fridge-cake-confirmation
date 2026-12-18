#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat line to the output file."""

import os
from pathlib import Path

LINE = (
    "Fourth opening at 2 AM: in his socks, he came only to confirm "
    "the cake was still there\u2014it was, briefly."
)


def output_path() -> Path:
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return Path(explicit)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
