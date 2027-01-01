#!/bin/bash
# A toy library's script with a little history.
set -eu
git init -q -b main
git config user.name Sam
git config user.email sam@example.invalid
printf '"""What a toy brought back late costs."""\n\nFEE = 20  # pence a day\n\n\ndef late(days):\n    return days * FEE\n' > late.py
git add . && GIT_AUTHOR_DATE=2026-01-08T10:00:00 GIT_COMMITTER_DATE=2026-01-08T10:00:00 git commit -q -m "feat: charge for late toys"
sed -i.bak 's/FEE = 20/FEE = 30/' late.py && rm late.py.bak
GIT_AUTHOR_DATE=2026-03-12T10:00:00 GIT_COMMITTER_DATE=2026-03-12T10:00:00 git commit -q -am "feat: raise the late fee"
