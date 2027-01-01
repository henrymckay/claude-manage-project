#!/bin/bash
# Two finished changes that belong to different pieces of work, not yet committed.
set -eu
printf 'def fee(pages):\n    return pages * 5\n' > fees.py
printf '# Copy shop\n\n`python3 fees.py` prices a print run.\n' > README.md
git init -q -b main
git config user.name Sam
git config user.email sam@example.invalid
git add . && git commit -q -m "feat: price a print run"
printf 'def fee(pages, colour=False):\n    return pages * (20 if colour else 5)\n' > fees.py
printf '# Copy shop\n\n`python3 fees.py` prices a print run.\n\nWe shut at four on Fridays.\n' > README.md
