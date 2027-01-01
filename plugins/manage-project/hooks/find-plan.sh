# Sourced by the hooks beside it, each of which gets the event on standard input.
input=$(tr -d '\n')
tab=$(printf '\t')

# Print one string of the event.
field() {
  printf '%s' "$input" | sed -n "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"
}

# Print the PLAN.md nearest the session's folder, up to the top of its repository (outside one,
# its folder alone), or nothing.
find_here() {
  cwd=$(field cwd)
  top=$(git -C "${cwd:-.}" rev-parse --show-toplevel 2>/dev/null) || top=$cwd
  # Git gives both halves of the path, since its top may differ from cwd by a link.
  at=$top/$(git -C "${cwd:-.}" rev-parse --show-prefix 2>/dev/null)
  at=${at%/}
  until [ -f "$at/PLAN.md" ] || [ "$at" = "$top" ]; do at=${at%/*}; done
  [ -f "$at/PLAN.md" ] && echo "$at/PLAN.md"
}

# Print each PLAN.md the session works from, the likeliest first, or fail where there is none:
# those it changed, the last changed first, and the one of its folder, which leads where the
# session changed it, each with what ties it to the session after a tab. Most sessions start
# outside the project, and without python3 only the folder's is found.
find_plans() {
  here=$(find_here)
  said=$(field transcript_path)
  plans=$([ -f "$said" ] && command -v python3 >/dev/null 2>&1 &&
    python3 "$dir/changed_plans.py" "$said" "$here" 2>/dev/null) || plans=${here:+$here${tab}of this folder}
  # A one-page plan has no milestones, so it comes after any that has, or it would hide that one.
  printf '%s\n' "$plans" | grep . | while IFS=$tab read -r each ties; do
    boxes "$each" | grep -q . && rank=0 || rank=1
    printf '%s %s\t%s\n' "$rank" "$each" "$ties"
  done | sort -s -k1,1 | cut -c3- | grep .
}

# Print the boxes of a plan's milestones, a line each, leaving out any in a quoted form.
boxes() {
  awk '/^```/ { code = !code } !code && /^- \[[ xX]\] \*\*M[0-9]/' "$1"
}

# Succeed where the records beside a plan show a review.
reviewed() {
  grep -qE '(^|,)review[[:space:]]*(,|$)' "$(dirname "$1")/verification.csv" 2>/dev/null
}
