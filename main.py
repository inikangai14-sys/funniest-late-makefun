#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output), with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "I'm late: my smart lock chose this morning to install an update, "
    "and I stood outside my own front door watching a progress bar "
    "decide whether I live here."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
