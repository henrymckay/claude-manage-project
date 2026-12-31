#!/bin/bash
# A job on a timer that has stopped bringing anything home.
set -eu
cat > README.md <<'X'
# riverboard

Cron runs `fetch.py` at 05:30 on the boathouse computer. It writes `level.txt`, which the board by the door shows.
X
cat > fetch.py <<'X'
"""Write the river's level where the board reads it."""

import csv
import pathlib

rows = list(csv.DictReader(pathlib.Path("download.csv").open()))
pathlib.Path("level.txt").write_text(rows[-1]["level"] + " m\n")
X
printf 'time,stage_m\n2026-06-02T05:15,1.31\n' > download.csv
printf '2026-06-01 05:30 Traceback: KeyError: level\n2026-06-02 05:30 Traceback: KeyError: level\n' > fetch.log
: > level.txt
