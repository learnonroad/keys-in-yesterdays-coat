"""Entry for make.fun bounty: The Funniest One-Line Late Excuse.

Writes the late excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os
from pathlib import Path

CAUSE = "I'm late because my keys hid in yesterday's coat, "
DETAIL = (
    "which was hanging exactly where I swore "
    "I would never put it again."
)
ENTRY_TEXT = CAUSE + DETAIL


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
