#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message (under 159 characters) that an empty desk
coffee mug would send its owner at 3 PM, begging for an afternoon refill.
"""

import os
from pathlib import Path

# The mug has carried its owner's personality all morning; by 3 PM it is
# coffee rings and resentment, and it knows what the 4 PM version does
# to an inbox. One beat, punchline last: refill me, or reply-all happens.
TEXT = (
    "3 PM. Your mug here. I've carried your personality since 9; now I'm "
    "coffee rings and resentment. Refill me before 4 PM you hits reply-all."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
