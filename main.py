"""Standup status: yesterday, today, blocked -- in one line.

The joke is structural, not a complaint about coworkers. The FAQ is
shipped, yet today's work is answering exactly what it was built to
prevent, and the blocker is approval to link to it. Each clause is a
recognizable standup beat, and the loop closes on the same artifact
that opened it, so the absurdity needs no extra setup.
"""

import os

ENTRY = (
    "Shipped the FAQ, today I'm answering the questions the FAQ was built "
    "to prevent; blocked on approval to link anyone to the FAQ."
)

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
