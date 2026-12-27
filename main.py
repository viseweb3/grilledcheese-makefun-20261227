"""One-line grilled cheese recipe entry.

Cookable as written: bread and the mayo crust trick, the two-cheese
blend plus Dijon, low heat with timing per side, one press, a short
rest, and the pull-apart finish. A single sentence, no title or list.
"""

import os
from pathlib import Path

# Finisher check 27 Dec: entry unchanged, gate re-verified before submit.

ENTRY = (
    "Mayo-crisp sourdough outside, sharp cheddar plus Gruyère and "
    "Dijon inside; cook on low 3 minutes per side, press once, rest "
    "1 minute, and pull apart for the cheese stretch."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.endswith(".")
    assert ENTRY.strip() == ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
