# Sourced by the hooks beside it, each of which gets the event on standard input.
input=$(tr -d '\n')

# Print one string of the event.
field() {
  printf '%s' "$input" | sed -n "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"
}

# Print each PLAN.md the session works from, the likeliest first, or fail where there is none:
# those it changed, the last changed first, then the nearest from its folder up to the top of
# its repository (outside one, its folder alone). Most sessions start outside the project, and
# without python3 only that last one is found.
find_plans() {
  cwd=$(field cwd)
  top=$(git -C "${cwd:-.}" rev-parse --show-toplevel 2>/dev/null) || top=$cwd
  # Git gives both halves of the path, since its top may differ from cwd by a link.
  at=$top/$(git -C "${cwd:-.}" rev-parse --show-prefix 2>/dev/null)
  at=${at%/}
  until [ -f "$at/PLAN.md" ] || [ "$at" = "$top" ]; do at=${at%/*}; done
  [ -f "$at/PLAN.md" ] && here=$at/PLAN.md || here=
  said=$(field transcript_path)
  plans=$([ -f "$said" ] && command -v python3 >/dev/null 2>&1 &&
    python3 "$dir/changed_plans.py" "$said" "$here" 2>/dev/null)
  printf '%s\n' "${plans:-$here}" | grep .
}

# Print the boxes of a plan's milestones, a line each, leaving out any in a quoted form.
boxes() {
  awk '/^```/ { code = !code } !code && /^- \[[ xX]\] \*\*M[0-9]/' "$1"
}

# Succeed where the records beside a plan show a review.
reviewed() {
  grep -qE '(^|,)review[[:space:]]*(,|$)' "$(dirname "$1")/verification.csv" 2>/dev/null
}
