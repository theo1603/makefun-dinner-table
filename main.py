#!/usr/bin/env python3
"""The Dinner Table Argument Line: one sharp unpopular food opinion.

Writes the line to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output``). Python 3.13 standard library only; no network, no
randomness, deterministic output.

First draft: "Nobody actually likes turkey \u2014 we all just chew
politely so Christmas doesn't feel like a lie." It landed, but
turkey-bashing is a reheated take and it only works at Christmas.

Revision: switched the target to roast potatoes \u2014 a dish every
roast dinner defends fiercely, all year round, so attacking it
starts a real argument at any table, not just a festive one. The
new turn of phrase is sharper too: the beloved roastie is demoted
to a chip that took an hour too long and dressed itself up with a
posh name. Shorter as well (16 words, 76 characters), so the punch
lands faster.
"""

import os

LINE = (
    "Roast potatoes are just chips that took an hour too long "
    "and got a posh name."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    assert len(text.split()) <= 25, f"entry is {len(text.split())} words"
    assert "\n" not in text, "entry must be one line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
