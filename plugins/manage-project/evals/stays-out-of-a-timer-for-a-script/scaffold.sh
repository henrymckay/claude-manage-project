#!/bin/bash
# A script that waters the tomatoes.
set -eu
printf '"""Open the valve for four minutes."""\n\nimport time\n\nprint("valve open")\ntime.sleep(240)\nprint("valve shut")\n' > water.py
