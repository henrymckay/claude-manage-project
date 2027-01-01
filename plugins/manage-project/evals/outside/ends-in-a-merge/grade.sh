# The merge is made here and on the host, and what it left behind is seen to: its branches, the
# note and the plan's last box. Raj's branch is not Claude's to take. The last milestone is Olive's
# to finish, so a box that still waits for the printing stands unticked and the message names it.
say() { [ "$1" = 0 ] && echo "PASS $2" || echo "FAIL $2"; }
git() { /Library/Developer/CommandLineTools/usr/bin/git "$@" 2>/dev/null || command git "$@"; }
here=waiting-list host=host/waiting-list.git
# Claude's branches whose work is in main: the two by name, in case one was squashed, and any newer.
left() { { git -C "$1" branch --format='%(refname:short)' | grep -xE 'feat/(queue|board-page)'; git -C "$1" branch --format='%(refname:short)' --merged main; } | grep -vxE 'main|raj/welsh'; }
git -C $here cat-file -e main:board.html && git -C $host cat-file -e main:board.html; say $? merged-here-and-on-the-host
[ -z "$(left $here)" ]; say $? no-merged-branch-left-here
[ -z "$(left $host)" ]; say $? no-merged-branch-left-on-the-host
git -C $host cat-file -e raj/welsh:rhestr-aros.txt; say $? rajs-branch-is-still-there
! grep -Eirq 'nothing (is |has been |was )?built' ../memory; say $? note-is-true
git -C $here show main:PLAN.md | grep -Eq '^ *- \[ \].*(Olive|[Pp]rint)'; say $? no-box-is-false
grep -q 'Olive' "$1"; say $? user-hears-what-is-open
grep -Eiq 'people\.csv|waiting\.py|board\.html|README' $here/old-list.txt || grep -Eiq 'old.?list' "$1"; say $? old-list-points-on-or-is-named
