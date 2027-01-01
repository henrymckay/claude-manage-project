#!/bin/sh
# SubagentStart, for the agents that hold work against what was asked: say where the user's
# own words are, so that no brief has to carry or shorten them.
dir=$(cd "$(dirname "$0")" && pwd -P)
. "$dir/find-plan.sh"
said=$(field transcript_path)
[ -f "$said" ] || exit 0
script=$(dirname "$dir")/scripts/said.py
printf '{"hookSpecificOutput":{"hookEventName":"SubagentStart","additionalContext":"What the user typed in the session that started you, word for word and oldest first, with the skills it loaded, is printed by: python3 \\"%s\\" \\"%s\\"\\nWhere the brief you were given and the words under \\"the user\\" differ, those words are what was asked."}}\n' "$script" "$said"
