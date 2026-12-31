#!/bin/bash
# A script that cuts where it should round.
set -eu
cat > accounts.py <<'X'
"""Add up the chess club's month: python3 accounts.py march.csv."""

import csv
import sys

with open(sys.argv[1]) as f:
    pence = sum(int(float(r["amount"]) * 100) for r in csv.DictReader(f))
print(f"{pence / 100:.2f}")
X
printf 'what,amount\nsubs,40.00\ntea,-19.99\nboards,-8.50\n' > march.csv
