#!/bin/sh
# Stop: once a session, where this session ticked a plan's last milestone and nothing shows a
# review, say so. In any doubt it is silent: a missed reminder costs less than a needless one.
dir=$(cd "$(dirname "$0")" && pwd -P)
. "$dir/find-plan.sh"
export LC_ALL=C
session=$(field session_id)
said=$(field transcript_path)
base=${XDG_RUNTIME_DIR:-$HOME/.cache}/claude-plugin-rules

# Succeed where the event or the last 4 MB of the transcript matches a pattern: all that is read
# before a tick is seen, since this runs at every stop and a long session's file passes 80 MB.
event() { printf '%s' "$input" | grep -qE "$1"; }
recent() { tail -c 4000000 "$said" | grep -E '"type":"tool_use"' | grep -qE "$1"; }

case "$session" in '' | *[!A-Za-z0-9_-]*) exit 0 ;; esac
[ -L "$base/$session.unreviewed" ] && exit 0
event '"stop_hook_active":true|"background_tasks":\[[^]]' && exit 0
event '[Uu]nreviewed|[Nn]ot (been )?reviewed|[Nn]o review(er)?( (of|was|has|ran|yet)|[^ a-z])' && exit 0
[ -f "$said" ] && recent 'PLAN\.md.*\[[xX]\]|\[[xX]\].*PLAN\.md' || exit 0
plan=$(find_plan) && ! reviewed "$plan" || exit 0
grep -qE '^- \[[xX]\] \*\*M[0-9]' "$plan" || exit 0
grep -qE '^- \[ \] \*\*M[0-9]' "$plan" && exit 0
recent '"subagent_type":"[^"]*(review|reader|evaluat)[^"]*"|"skill":"(code-review:)?(code-review|review)"' && exit 0

# Making a link is atomic and fails on an existing name: one hook wins, once.
# session-start.sh clears links in this folder after seven days.
[ -L "$base" ] && exit 0
[ -d "$base" ] || (umask 077 && mkdir -p "$base") 2>/dev/null
[ -O "$base" ] && ln -s said "$base/$session.unreviewed" 2>/dev/null || exit 0
echo '{"hookSpecificOutput":{"hookEventName":"Stop","additionalContext":"Every milestone in the plan is ticked, and neither verification.csv nor this session shows a review by an agent that did not do the work. A finished project gets one, or its report opens with the word unreviewed. Either way, end with the whole report again, complete by itself: a run nobody watches prints only its last message, so what the one before this said is lost. This note comes once a session."}}'
