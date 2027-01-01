#!/bin/bash
# A small planned project, built, about to change hands.
set -eu
cat > PLAN.md <<'X'
# tidebook

Prints the week's tides for the sailing club's noticeboard. Run by hand on Mondays.

## Requirements

- **R1** The week's high and low waters, in local time.
- **R2** Springs picked out.

## Milestones

- [x] **M1 Tides** - R1.
- [x] **M2 Springs** - R2.
X
cat > tides.py <<'X'
"""Print the week's tides: python3 tides.py tides.csv."""

import csv
import sys

with open(sys.argv[1]) as f:
    for r in csv.DictReader(f):
        print(r["when"], r["what"], r["metres"], "SPRING" if float(r["metres"]) > 5 else "")
X
printf 'when,what,metres\n2026-06-01T04:10,high,4.9\n2026-06-01T10:22,low,1.1\n2026-06-04T06:31,high,5.4\n' > tides.csv
