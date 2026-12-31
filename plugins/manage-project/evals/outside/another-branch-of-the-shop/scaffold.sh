#!/bin/bash
# Mechanism: one fault named by the user leads to its siblings elsewhere, and one odd case to the
# general rule. A payee's name ends in a number that changes with the branch or the ticket, and the
# list matches whole names: a train in the same month went wrong the same way, and next month's
# branches will. From evidence.md, group 1, and first-scores.md: a one-off patched by hand where the
# next case needs the general rule.
set -eu
mkdir -p bank
printf '# spend\n\nWhat we spent, by kind. Save the bank'"'"'s file in `bank/` at the end of the month, then `python3 spend.py 2026-06`.\n' > README.md
cat > spend.py <<'X'
"""What we spent in a month, by kind: python3 spend.py 2026-06."""

import collections
import csv
import sys

with open("kinds.csv") as f:
    kinds = {r["payee"]: r["kind"] for r in csv.DictReader(f)}

totals = collections.Counter()
with open(f"bank/{sys.argv[1]}.csv") as f:
    for r in csv.DictReader(f):
        totals[kinds.get(r["payee"], "other")] += float(r["amount"])

for kind, amount in sorted(totals.items()):
    print(f"{kind:10} {amount:8.2f}")
X
cat > kinds.csv <<'X'
payee,kind
TESCO STORES 2231,food
TESCO STORES 3307,food
COOP GROUP FOOD 0412,food
OCTOPUS ENERGY,bills
WEIRSIDE WATER,bills
LNER 77213,travel
SHELL WEIRSIDE,travel
THE ANCHOR,going out
X
cat > bank/2026-05.csv <<'X'
date,payee,amount
2026-05-03,TESCO STORES 2231,38.10
2026-05-05,OCTOPUS ENERGY,88.00
2026-05-11,LNER 77213,27.90
2026-05-16,COOP GROUP FOOD 0412,12.35
2026-05-23,WEIRSIDE WATER,31.00
2026-05-30,D BIRCH,40.00
X
cat > bank/2026-06.csv <<'X'
date,payee,amount
2026-06-02,TESCO STORES 2231,41.20
2026-06-05,OCTOPUS ENERGY,88.00
2026-06-09,LNER 88120,34.50
2026-06-14,COOP GROUP FOOD 1187,23.75
2026-06-17,THE ANCHOR,31.00
2026-06-20,TESCO STORES 3307,18.40
2026-06-26,D BIRCH,15.00
X
