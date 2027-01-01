# Sourced by the hooks beside it, each of which gets the event on standard input.
input=$(tr -d '\n')

# Print one string of the event.
field() {
  printf '%s' "$input" | sed -n "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"
}

# Print the PLAN.md the session works from, or fail: the nearest, from its folder up to the top
# of its repository (outside one, its folder alone), else, since most sessions start outside
# the project, the last one its own transcript shows it writing. One it only named may be a
# stranger's, in a folder it cloned.
find_plan() {
  cwd=$(field cwd)
  top=$(git -C "${cwd:-.}" rev-parse --show-toplevel 2>/dev/null) || top=$cwd
  # Git gives both halves of the path, since its top may differ from cwd by a link.
  at=$top/$(git -C "${cwd:-.}" rev-parse --show-prefix 2>/dev/null)
  at=${at%/}
  until [ -f "$at/PLAN.md" ] || [ "$at" = "$top" ]; do at=${at%/*}; done
  [ -f "$at/PLAN.md" ] && printf '%s\n' "$at/PLAN.md" && return
  said=$(field transcript_path)
  [ -f "$said" ] || return 1
  # The file's path has to stand in the call that wrote it, and a tool's result can be shaped
  # like a call, but only in a record of its own type.
  path=$(LC_ALL=C grep -F /PLAN.md "$said" | grep -vE '"type":"(user|attachment)"' |
    sed -nE 's/.*"name":"(Edit|Write)","input":\{[^{}]*"file_path":"(\/[^"\\]*\/PLAN\.md)".*/\2/p' |
    tail -n 1)
  [ -f "$path" ] && printf '%s\n' "$path"
}

# Succeed where the records beside a plan show a review.
reviewed() {
  grep -qE '(^|,)review[[:space:]]*(,|$)' "$(dirname "$1")/verification.csv" 2>/dev/null
}
