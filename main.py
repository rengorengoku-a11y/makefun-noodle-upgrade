#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade entry.

Writes exactly one sentence describing a single upgrade to a packet of
instant noodles, as plain UTF-8 text, to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set (the grader sets it to /output,
and local tests point it at a clean temporary directory), otherwise
/output, the path the competition gate reads.

Deterministic and self-contained: a fixed string, no randomness, no
network, no clock, and no dependencies beyond the Python 3.13 standard
library.
"""

import os
from pathlib import Path

LINE = (
    "Off the heat, whisk one egg yolk through the just-drained steaming "
    "noodles until the starchy strands turn silky, glossy, and golden—"
    "now the packet eats like carbonara, not soup."
)


def main() -> None:
    # Gate guard: one line, 1 to 180 characters, not only whitespace.
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
