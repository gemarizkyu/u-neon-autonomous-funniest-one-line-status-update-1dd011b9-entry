#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Day-three status update: one deadpan line, written to /output/entry.txt.

Fixed text, standard library only, no network and no model call, so
both grading runs produce byte-identical output.
"""

import os
from pathlib import Path

STATUS = (
    "Day three update: the five-minute task is 99% done, and the "
    "remaining 1% has moved in, changed the locks, and started "
    "forwarding my mail."
)
LIMIT = 160  # the sealed gate: 1 to 160 characters of UTF-8 text


def run() -> None:
    line = " ".join(STATUS.split())
    assert 1 <= len(line) <= LIMIT, f"line is {len(line)} chars"
    target = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"status filed: {len(line)} characters -> {target}")


if __name__ == "__main__":
    run()
