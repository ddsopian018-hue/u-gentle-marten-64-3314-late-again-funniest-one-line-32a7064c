"""Late Again: Funniest One-Line Excuse.

Writes one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt -- the
funniest one-line excuse for being late to work. The gate requires
UTF-8 text of 1 to 159 characters; we cap at 140 for margin.
"""

import os
from pathlib import Path

# The excuse: a straight-faced report to the boss. The laugh lands on
# the twist -- the alarm was not broken, it was being switched off
# every morning by a bird that had learned the sound. No traffic,
# no dog, no dead battery: just a parrot with a grudge against Mondays.
LINE = (
    "My neighbour's parrot learned my alarm sound and has been "
    "cancelling it at 6am for a week -- I only found out today."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line must fit the 140-char cap"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
