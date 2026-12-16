"""Write one funny excuse for hitting snooze to entry.txt.

The bounty gate accepts exactly one line of 1 to 120 characters, so the
excuse is checked against that limit before it is written out.
"""

import os
from pathlib import Path

EXCUSE = (
    "The cat is asleep on my feet, so legally I'm furniture now "
    "— and furniture doesn't answer alarms."
)


def main() -> None:
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 120
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
