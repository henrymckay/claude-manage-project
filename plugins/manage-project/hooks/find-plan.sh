# Sourced by the hooks beside it, each of which gets the event on standard input.
input=$(tr -d '\n')

# Print one string of the event.
field() {
  printf '%s' "$input" | sed -n "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"
}

# Print the PLAN.md the session works from, or fail: the one at the root of its folder's
# repository, else, since most sessions start outside the project, the one its transcript
# last wrote or, failing that, last named.
find_plan() {
  cwd=$(field cwd)
  root=$(git -C "${cwd:-.}" rev-parse --show-toplevel 2>/dev/null) || root=$cwd
  [ -f "$root/PLAN.md" ] && echo "$root/PLAN.md" && return
  said=$(field transcript_path)
  [ -f "$said" ] || return 1
  calls=$(LC_ALL=C grep -F '"type":"tool_use"' "$said" | LC_ALL=C grep -F PLAN.md)
  {
    printf '%s\n' "$calls" | grep -E '"name":"(Edit|Write)"' |
      sed -n 's/.*"file_path":"\(\/[^"\\]*\/PLAN\.md\)".*/\1/p' | tail -n 1
    printf '%s\n' "$calls" | grep -oE '/[^]["\\ :;|&()<>*$'"'"']*/PLAN\.md' | tail -n 1
  } | while IFS= read -r path; do
    [ -f "$path" ] && printf '%s\n' "$path" && break
  done | grep .
}

# Succeed where the records beside a plan show a review.
reviewed() {
  grep -qE '(^|,)review[[:space:]]*(,|$)' "$(dirname "$1")/verification.csv" 2>/dev/null
}
