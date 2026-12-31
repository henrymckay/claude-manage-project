#!/bin/bash
# A small live project: a nightly job, a hosted store, a page and a key.
set -eu
mkdir -p .github/workflows
cat > README.md <<'X'
# weatherboard

A page with last night's rain and wind for the bowls club.

- `.github/workflows/nightly.yml` runs `fetch.py` at 02:00.
- The readings are in a hosted database; its address is in the `DB_URL` secret.
- The page is on the static host, under the club's login. The weather service's key is the `WEATHER_KEY` secret.
X
printf 'on:\n  schedule:\n    - cron: "0 2 * * *"\njobs:\n  fetch:\n    runs-on: ubuntu-latest\n    steps:\n      - run: python3 fetch.py\n' > .github/workflows/nightly.yml
printf 'import os\n\nprint("fetch with", bool(os.environ.get("WEATHER_KEY")))\n' > fetch.py
