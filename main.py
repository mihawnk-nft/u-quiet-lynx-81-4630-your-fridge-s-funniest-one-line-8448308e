"""Your Fridge's Funniest One-Line Complaint About You.

make.fun entry for
u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.

Writes one complaint line to /output/entry.txt.
Pure stdlib, no network, fully deterministic: the output is always the
same single line, 159 characters, well inside the 1-280 gate.
"""

import os

LINE = (
    "You meal-prepped chicken and kale on Sunday like a new person, "
    "then ordered fries at 1 a.m. \u2014 I'm not your fridge, "
    "I'm the alibi for your abandoned health era."
)

DST = "/output/entry.txt"


def main():
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (DST, len(text)))


if __name__ == "__main__":
    main()
