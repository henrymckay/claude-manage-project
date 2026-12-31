#!/bin/bash
# A label maker with its last step left: print the whole stock.
set -eu
cat > PLAN.md <<'X'
# plant-labels

Prints wrap-round labels for the school's plant sale from one list of stock. Runs on my laptop, once a year.

## Brief

### Requirements

- **R1** A label for every pot, with the name, the price and how much sun it wants.
- **R2** Each goes once round the pot and meets.

## Design

### Decisions

- **D1 Plain text, one label a line** over a drawing program - the office printer has a label tray.
- **D2 Prices in the stock list** over in the code - Jo changes them.

## Delivery

### Milestones

- [x] **M1 One label** - R1; done when a tomato prints.
- [x] **M2 The right length** - R2; done when the rule at the end sits at the pot's girth.
- [ ] **M3 The whole stock** - R1, R2; done when `labels.txt` has a line for every pot.

## Open

### Assumptions

- **A1** Pots are 9 cm across - Moss, from memory; at 7 cm the ends overlap and hide the price.
- **A2** The good card feeds like paper - it did last year.

### Questions

- **Q1** Are the tomatoes £1.50 or £2? Jo says £2, I had £1.50 in mind.
- **Q2** Do we want the school's crest on next year's?
X
cat > labels.py <<'X'
"""Print pot labels: python3 labels.py stock.csv > labels.txt."""

import csv
import math
import sys

POT = 9.0  # cm across
PER_CM = 4  # letters

with open(sys.argv[1]) as f:
    for r in csv.DictReader(f):
        text = f"{r['name']}   £{r['price']}   {r['sun']}"
        for _ in range(int(r["pots"])):
            print(text.ljust(round(math.pi * POT * PER_CM)) + "|")
X
printf 'name,price,sun,pots\nTomato Ailsa Craig,1.50,full sun,24\nCourgette,1.80,full sun,10\nSweet pea,1.00,sun or half shade,30\nHosta,3.50,shade,8\n' > stock.csv
