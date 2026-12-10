#!/usr/bin/env python3
"""Write the letter a friend needs after their first crypto mistake.

Writes one short, warm letter (1-700 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

LETTER = (
    "Hey. I know that feeling \u2014 the sick, hollow drop when the number on "
    "the screen is smaller than the money you put in, and the voice in your "
    "head calling you stupid for ever trusting it. I\u2019ve felt it too. "
    "Here\u2019s the one thing I wish someone had told me back then: the "
    "mistake wasn\u2019t buying, it was buying more than you could afford to "
    "lose. That line is the only lesson worth keeping. The money is gone, "
    "but you\u2019re still here, still asking what to do next \u2014 that says "
    "you\u2019re not reckless, you\u2019re learning. So breathe, write down what "
    "you\u2019ll do differently next time, and keep going. I\u2019m right here "
    "with you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
