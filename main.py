"""Write the cold-email subject line formula entry to entry.txt.

Design: the formula merges a personal trigger with peer proof. "saw
[trigger]" shows the note was written for this recipient, not blasted;
"[peer] cut [pain] by [metric]" replaces a bare promise with a named
peer and a measured result; "Worth a look?" keeps the ask small enough
to answer in one word. Every slot is fillable from public signals.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], saw [trigger] — [peer] cut [pain] by [metric]. Worth a look?\n"
    "Example: Maya, saw Harbor Dental added Saturdays — Brightpath cut no-shows by 31%. Worth a look?\n"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    assert len(ENTRY.split()) < 40, f"entry must be under 40 words, got {len(ENTRY.split())}"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
