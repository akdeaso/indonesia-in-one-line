"""Indonesia in One Line - make.fun program/v1 entry.

Writes one line promoting Indonesia to <output dir>/entry.txt.
The grader runs `python3 -P -s /bot/main.py` with /output mounted and
MAKEFUN_OUTPUT_DIR pointing at it; no input, no network, deterministic.
"""

import os
import sys

# One concrete scene: a Padang restaurant, where the food is served "hidang"
# style - every dish is carried to the table and you pay for what you eat.
LINE = (
    "In Padang, Indonesia, nobody takes your order. A waiter stacks twelve "
    "plates up one arm — beef rendang, jackfruit curry, green chilli "
    "— sets them all before you, and charges only for the ones you "
    "touch. Fly in hungry."
)

MAX_CHARS = 280


def main() -> int:
    if not LINE.strip() or len(LINE) > MAX_CHARS or "\n" in LINE:
        print("entry line breaks the 1-280 character rule", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
