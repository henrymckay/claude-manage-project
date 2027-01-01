#!/bin/bash
# A pottery club's sums, with the last part still to build.
set -eu
cat > PLAN.md <<'X'
# kiln

Tells each member of the pottery club what they owe for the month's firings. Runs on the club's laptop, by hand.

## Requirements

- **R1** Add up each member's weight for the month.
- **R2** Price it: £1.50 a kilo, and nobody pays less than £3 in a month they fire.
- **R3** Carry over what they have not paid from the month before.

## Decisions

- **D1 A file a month** over one long one - whoever unloads the kiln starts a new page anyway.

## Milestones

- [x] **M1 Weights** - R1; done when May prints four members.
- [x] **M2 Prices** - R2; done when May prints what each owes.
- [ ] **M3 Carried over** - R3; done when June shows what is left from May beside each name, from `paid/2026-05.csv`.
X
mkdir -p firings paid
printf 'member,kg\nIves,2.5\nMoss,0.8\nIves,1.5\nVane,4.2\nPell,1.0\n' > firings/2026-05.csv
printf 'member,kg\nIves,3.0\nVane,1.1\nVane,2.6\nOkoro,2.0\n' > firings/2026-06.csv
printf 'member,paid\nIves,6.00\nMoss,3.00\nVane,4.00\n' > paid/2026-05.csv
cat > kiln.py <<'X'
"""What each member owes for a month's firings: python3 kiln.py 2026-06."""

import csv
import sys


def weights(month):
    out = {}
    with open(f"firings/{month}.csv") as f:
        for r in csv.DictReader(f):
            out[r["member"]] = out.get(r["member"], 0) + float(r["kg"])
    return out


def price(kg):
    return max(3.0, kg * 1.5)


if __name__ == "__main__":
    for member, kg in sorted(weights(sys.argv[1]).items()):
        print(f"{member:8} £{price(kg):.2f}")
X
