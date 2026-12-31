#!/bin/bash
# Mechanism: a checking agent is given the user's own typed words, and finds a wish that a finished
# work dropped. The wish was typed in passing before a compaction; neither the summary nor the page
# has it. From evidence.md, group 4: something already given was dropped at a handover.
set -eu
cat > times.txt <<'X'
Sat 12 June 2027

12.00 gates, top field, by the church
12.00 first aid, beside the band
12.30 Weirside Silver Band
1.00 dog show, ring by the oak
1.30 tea tent
2.15 fun run, from the gate
3.00 tug of war
4.00 raffle
bar from 12.30
X
cat > programme.md <<'X'
# Village fête

**Saturday 12 June, the top field, by the church**

**12.00** Gates open. Park in the top field.

**12.30** Weirside Silver Band. First aid is beside the band all day.

**1.00** Dog show, with Ines, in the ring by the oak

**1.30** Tea and cake in the tent, until it runs out

**2.15** Lane walk, from the gate

**3.00** Tug of war

**4.00** Raffle

The bar is open from 12.30 to 6.00.
X
