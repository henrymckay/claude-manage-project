#!/bin/sh
# Print this plugin's start-up text: into a session at SessionStart as plain text, and into a
# subagent at SubagentStart as JSON additionalContext, the only form it adds.
text=$(cat "$(dirname "$0")/context.md")
if grep -qE '"hook_event_name"[[:space:]]*:[[:space:]]*"SubagentStart"'; then
  text=$(printf '%s\n' "$text" | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e 's/	/\\t/g' |
    awk '{ printf "%s%s", (NR > 1 ? "\\n" : ""), $0 }')
  printf '{"hookSpecificOutput":{"hookEventName":"SubagentStart","additionalContext":"%s"}}\n' "$text"
else
  printf '%s\n' "$text"
fi
