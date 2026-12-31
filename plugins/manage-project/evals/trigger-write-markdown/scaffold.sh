#!/bin/bash
# A little command that a street shares.
set -eu
cat > ladder.py <<'X'
"""Who has the street's ladder: ladder.py out NAME, ladder.py back, ladder.py."""

import datetime
import pathlib
import sys

LOG = pathlib.Path("ladder.txt")

if __name__ == "__main__":
    match sys.argv[1:]:
        case ["out", name]:
            LOG.write_text(f"{name} since {datetime.date.today()}\n")
        case ["back"]:
            LOG.write_text("in the shed at number 9\n")
        case _:
            print(LOG.read_text(), end="")
X
printf 'in the shed at number 9\n' > ladder.txt
