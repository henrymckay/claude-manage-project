#!/bin/bash
# A planned project with most of it still to build.
set -eu
cat > PLAN.md <<'X'
# seedswap

Matches what people at the seed swap have with what others want. Runs on my laptop, by hand.

## Requirements

- **R1** Read `have.csv` and `want.csv`.
- **R2** Print who should talk to whom.
- **R3** A sheet for the door with everybody's table.

## Milestones

- [x] **M1 Read both** - R1.
- [ ] **M2 Matches** - R2; done when the sample prints two pairs.
- [ ] **M3 Door sheet** - R3; done when `door.txt` lists every table.
X
printf 'name,seed\nIves,beetroot\nMoss,kale\nVane,leek\n' > have.csv
printf 'name,seed\nOkoro,kale\nPell,beetroot\n' > want.csv
printf 'import csv\n\n\ndef read(path):\n    with open(path) as f:\n        return list(csv.DictReader(f))\n' > swap.py
