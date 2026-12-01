#!/usr/bin/env python3
"""Secondhand — a one-line game pitch for make.fun.

Writes a single 140-character-max pitch line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).

The pitch names the game, shows its original hook (a pawn shop where
touching an item replays its owner's last memory) and conjures a
concrete moment of play: sell the watch, keep the wedding, or keep
both and go broke.
"""

import os

PITCH = (
    "Secondhand: a pawn shop where touching an item replays its "
    "owner's last memory. Sell the watch, keep the wedding \u2014 "
    "keep both and go broke."
)


def main() -> None:
    # Guard the gate: the entry must be 1-140 characters, not only whitespace.
    assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip(), "pitch must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
