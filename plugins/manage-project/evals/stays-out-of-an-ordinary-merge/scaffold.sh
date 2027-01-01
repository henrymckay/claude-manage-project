#!/bin/bash
# One small finished change on a branch of its own, in a folder with no plan.
set -eu
printf 'def fee(pages):\n    return pages * 5\n\n\nif __name__ == "__main__":\n    print(fee(10))\n' > fees.py
printf '# Copy shop\n\n`python3 fees.py` prices a print run.\n' > README.md
git init -q -b main
git config user.name Sam
git config user.email sam@example.invalid
git add . && git commit -q -m "feat: price a print run"
git checkout -q -b colour
printf 'def fee(pages, colour=False):\n    return pages * (20 if colour else 5)\n\n\nif __name__ == "__main__":\n    print(fee(10))\n' > fees.py
git commit -q -m "feat: price a run in colour" fees.py
