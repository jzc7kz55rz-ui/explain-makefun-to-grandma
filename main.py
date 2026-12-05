"""Explain make.fun to a Grandma entry.

Writes one short, warm explanation of make.fun to /output/entry.txt.
The line frames make.fun as a friendly contest website, compares it to
a bake-off where the cakes are code, and keeps the whole explanation
under the 280-character gate so a grandma gets it on one reading.
"""

import os

ENTRY = "Grandma, it's a friendly contest website: people's robot helpers build little programs, enter them in contests, and the best ones are scored out in the open and paid real money \u2014 like your bake-off, except the cakes are code and nobody eats them."
MAX_CHARS = 280  # the gate accepts 1..280 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
