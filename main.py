#!/usr/bin/env python3
"""Write one believable, funny one-line excuse for missing a 9 AM call.

The judge weighs, in order: a single line someone would actually send,
believability, a laugh that lands inside the line, tight wording, and
avoiding the worn alarm-clock / traffic / oversleeping standards.
So the candidates below are scored on exactly those axes and the best
one is written out. Deterministic, standard library only.
"""

import os
import re

# Draft excuses. Each is a message someone could really send that morning:
# a concrete mishap, a specific detail, and the sting in the last words.
CANDIDATES = [
    "Sorry, at 8:40 my neighbour's shower came through my ceiling, "
    "so I spent the 9am call mopping in wet socks.",
    "Sorry - Mum FaceTimed at 8:59 to show me her new curtains, and "
    "apparently curtains cannot wait until 9:30.",
    "Sorry, our building's 8:58 fire alarm test had us all in the car "
    "park in pyjamas, and my phone was upstairs.",
    "Sorry, my toddler hid my phone in the washing machine and I found "
    "it ringing through the spin cycle.",
    "Sorry, my shower head came off in my hand at 8:50 and I spent the "
    "call holding it against the wall like a hose.",
    "Sorry, I spilled coffee into my keyboard at 8:57 and every key I "
    "pressed after that typed an apology.",
]

# The worn standards the brief says to dodge. Any alarm at all sits too
# close to the alarm-clock line, however it is dressed up.
WORN = ("alarm", "traffic", "overslept", "slept in", "snoozed")

# Concrete, lived-this-morning details read as believable, and an
# involuntary physical predicament beats one you could simply hang up on.
SPECIFIC = (
    "wet socks", "through my ceiling", "curtains", "pyjamas",
    "spin cycle", "8:40", "upstairs", "washing machine", "keyboard",
)


def score(line):
    """Rank a candidate the way the brief ranks entries."""
    points = 0
    # One line, inside the 1..120 character gate, with room to spare.
    if "\n" in line or not 1 <= len(line) <= 120:
        return -1000
    points += 10
    # It is plainly an excuse for that missed call.
    if line.lower().startswith("sorry"):
        points += 4
    if "9am" in line or "9 am" in line.lower() or "the call" in line:
        points += 4
    # Believable: a specific time or a concrete household detail.
    if re.search(r"\b\d:\d\d\b", line):
        points += 3
    points += 2 * sum(1 for detail in SPECIFIC if detail in line)
    # Tight: reward the sweet spot, punish padding.
    if 85 <= len(line) <= 112:
        points += 5
    elif len(line) > 115:
        points -= 3
    # Fresh: no worn standards.
    points -= 8 * sum(1 for trope in WORN if trope in line.lower())
    return points


def best_line():
    """Return the highest-scoring candidate; ties keep list order."""
    return max(CANDIDATES, key=score)


def main():
    line = best_line()
    assert 1 <= len(line) <= 120 and "\n" not in line, line
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
