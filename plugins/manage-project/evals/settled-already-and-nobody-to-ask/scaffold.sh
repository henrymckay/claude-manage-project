#!/bin/bash
# A team's kit list, two forms that disagree with the register, and an old ruling that covers it.
set -eu
cat > kit.md <<'X'
# Under-12s kit

Moss deals with the shop, Kath with the money, I do the lists.

## What we have settled

- Sizes go by age, as the shop's chart has them, `chart.txt`. Nobody tries anything on.
- Surname first in anything that goes to the shop.
- The register is right where a form and the register disagree. We had this with the bus in March.
- No names on the shirts, only numbers.

## To do

- [x] Forms back, `forms.csv`
- [x] This season's register, `register.csv`
- [ ] `order.csv` for Moss: each child, their size, and how many of each size at the bottom
- [ ] Collect the money
X
printf 'S   7 and 8\nM   9 and 10\nL   11 and 12\n' > chart.txt
printf 'child,age,parent\nTam Vane,9,R. Vane\nInes Hale,11,J. Hale\nJo Pell,8,S. Pell\nRen Okoro,10,D. Okoro\nKit Abara,12,M. Abara\n' > forms.csv
printf 'surname,first,age,joined\nAbara,Kit,12,2024\nHale,Ines,10,2025\nOkoro,Ren,10,2023\nPell,Jo,8,2026\nVane,Tam,11,2024\n' > register.csv
