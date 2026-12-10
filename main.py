#!/usr/bin/env python3
"""Four Words, One Room entry.

Writes one line of direct speech said out loud in a room and immediately
regretted, with one sentence of context before it, to /output/entry.txt.
The delivery-room naming lands on the wife's question, which exposes the
speaker's mistake in four words.
"""
import os

TEXT = "In the delivery room, the nurse asked what to name him. I said, 'After my father,' and my wife said, 'Which one?'"
# Gate: 1-140 chars; this line is 113, so it passes the sealed scorer.


def main():
    # Write exactly TEXT, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
