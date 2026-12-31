#!/bin/bash
# The folder the talk was about.
set -eu
printf 'day,slot,who\n2026-06-03,am,Ives\n2026-06-03,pm,Vane\n' > court.csv
printf 'import csv\n\nwith open("court.csv") as f:\n    for r in csv.DictReader(f):\n        print(r["day"], r["slot"], r["who"])\n' > court.py
