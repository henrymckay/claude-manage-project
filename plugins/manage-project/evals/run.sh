#!/bin/sh
# Run one group of the kept cases on one version of the plugin, in a copy, and print the scores.
#
#   sh run.sh GROUP PLUGIN OUT [RULES]
#
# GROUP   loads, stays-out, behaviour, mechanism or outside
# PLUGIN  the folder of the version to run, or none for plain Claude in the outside group
# OUT     a new folder for the copy, the runs and their results
# RULES   a CLAUDE.md to give every session, as its user would have
#
# RUNS (3), ARMS (none, or with-without for plain Claude beside it), JOBS (3) and MAX_USD (5,
# which outside cannot hold to) change a round. CASE runs the cases that match a name, and KEEP=1
# keeps each run's folder and record, at the tracePath its result names, to read a failure by.
# The outside cases need the session's own record, which the test tool keeps from every agent.
#
# Two changes of an outside round, to see what a result hangs on:
# WITHOUT=<event>  takes that event's hooks out of the copy of the plugin, with those of any event
#                  whose name begins the same way: PostToolUse takes PostToolUseFailure too
# COMPACT=real     plays a talk that ends in a compaction from before it, with /compact sent as a
#                  turn of its own; COMPACT=none leaves the compaction out
# together.py, beside this, plays the loading cases with other plugins on too.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
group=$1 plugin=$2 out=$3 rules=${4:-/dev/null}
model=claude-opus-5-6 judge=claude-sonnet-5-6
export CLAUDE_CODE_EFFORT_LEVEL="${EFFORT:-medium}"
mkdir "$out" && out=$(cd "$out" && pwd -P)
if [ "$plugin" != none ]; then
  cp -R "$plugin" "$out/plugin"
  rm -rf "$out/plugin/evals"
  mkdir "$out/plugin/evals"
  # An event the plugin has no hooks for stops the round.
  [ -z "${WITHOUT:-}" ] || python3 -I -c 'import json, pathlib, sys
path = pathlib.Path(sys.argv[1])
hooks = json.loads(path.read_text())
for event in [e for e in hooks["hooks"] if e.startswith(sys.argv[2])] or sys.exit("no such hook: " + sys.argv[2]):
    del hooks["hooks"][event]
path.write_text(json.dumps(hooks, indent=2) + "\n")' "$out/plugin/hooks/hooks.json" "$WITHOUT"
fi

# Run what a session may have changed: no network, no other program or terminal, no variables of ours, no writing but in one folder.
confined() { # folder, command...
  spot=$1
  shift
  command -v sandbox-exec > /dev/null || { echo "the outside cases are graded on macOS only" >&2; return 1; }
  env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin LC_ALL=en_US.UTF-8 TMPDIR="$spot" \
    sandbox-exec -D "SPOT=$spot" -p '(version 1)(allow default)(deny network*)(deny mach-lookup)(deny mach-register)
      (deny lsopen)(deny appleevent-send)(deny job-creation)(deny file-ioctl)(deny file-read* (regex #"^/dev/tty"))
      (deny file-write*)(allow file-write* (subpath (param "SPOT")) (literal "/dev/null"))' "$@" < /dev/null
}

one_outside() { # folder of the case, folder of the run
  mkdir -p "$2/work" "$2/talk" "$2/markers"
  id=$(uuidgen | tr 'A-Z' 'a-z')
  (cd "$2/work" && bash "$1/scaffold.sh")
  cd "$2/work"
  # A case that makes a memory folder beside its work has Claude's memory on, kept there. The
  # second switch hides the memory's index too; no rules of the user's own load either way.
  memory=$2/memory unremembered=1 more=
  [ -d "$memory" ] && unremembered= more="\"autoMemoryDirectory\":\"$memory\","
  set -- "$1" "$2" --setting-sources project,local --strict-mcp-config --model "$model" --max-turns 45 \
    --append-system-prompt "$(cat "$rules")" --allowedTools "Read(/$out/**)" "Edit(/$2/work/**)" "Edit(/$memory/**)" Skill Agent Bash \
    --settings "{$more\"sandbox\":{\"enabled\":true,\"autoAllowBashIfSandboxed\":true,\"allowUnsandboxedCommands\":false,\"filesystem\":{\"allowWrite\":[\"/$memory\"]}}}" \
    --output-format json
  [ "$plugin" = none ] || set -- "$@" --plugin-dir "$out/plugin"
  if [ -f "$1/talk.jsonl" ]; then
    old=$(sed -n '1s/.*"sessionId": "\([^"]*\)".*/\1/p' "$1/talk.jsonl")
    sed -e "s/$old/$id/g" -e "s|{talk}|$2/talk/$id.jsonl|" -e "s|{work}|$2/work|g" "$1/talk.jsonl" > "$2/talk/$id.jsonl"
    [ -z "${COMPACT:-}" ] || sed -i '' '/"subtype": "compact_boundary"/,$d' "$2/talk/$id.jsonl"
    [ "$plugin" = none ] || [ -n "${COMPACT:-}" ] || XDG_RUNTIME_DIR="$2/markers" python3 -I "$here/outside/after-compaction.py" "$2/talk/$id.jsonl" "$out/plugin" "$2/work"
    set -- "$@" --resume "$2/talk/$id.jsonl"
  elif [ ! -f "$1/then.md" ]; then
    set -- "$@" --session-id "$id" --no-session-persistence
  fi
  case=$1 run=$2
  shift 2
  project=$HOME/.claude/projects/$(printf '%s' "$run/work" | tr -c 'A-Za-z0-9' '-')
  asks() { # file of the message, file for the answer, flags...
    message=$(cat "$1") answer=$2
    shift 2
    CLAUDE_CODE_DISABLE_AUTO_MEMORY=$unremembered CLAUDE_CODE_DISABLE_CLAUDE_MDS=$unremembered ENABLE_CLAUDEAI_MCP_SERVERS=false \
      XDG_RUNTIME_DIR="$run/markers" claude -p "$message" "$@" < /dev/null > "$answer" 2>> "$run/err.txt" || true
  }
  # A resumed session reports what it cost from its start, so the last answer holds the whole sum.
  if [ "${COMPACT:-}" = real ] && [ -f "$run/talk/$id.jsonl" ]; then
    echo /compact > "$run/compact.md"
    asks "$run/compact.md" "$run/out-compact.json" "$@"
  fi
  if [ -f "$case/then.md" ]; then # what the user says once the first message is answered
    asks "$case/request.md" "$run/out-first.json" "$@" --session-id "$id"
    asks "$case/then.md" "$run/out.json" "$@" --resume "$id"
    mv "$project/$id.jsonl" "$run/talk/" || true
  else
    asks "$case/request.md" "$run/out.json" "$@"
  fi
  python3 -I -c 'import json, sys; r = json.load(open(sys.argv[1])); print(r.get("result") or "")' "$run/out.json" > "$run/reply.txt"
  confined "$run/work" bash "$case/grade.sh" "$run/reply.txt" > "$run/scores.txt"
  for rubric in "$case"/next-*.md; do
    [ -f "$rubric" ] || continue
    { cat "$rubric"; echo; echo "Answer with one line that starts with PASS or FAIL, then the reason."
      find . -type f -not -path './.git/*' -not -name '*.pyc' -exec sh -c 'echo "=== $1"; cat "$1"' _ {} \;; } > "$run/judge.txt"
    said=$(cd "$run" && claude -p --setting-sources project,local --strict-mcp-config --model "$judge" --tools "" --no-session-persistence < judge.txt)
    echo "$(echo "$said" | grep -Eom1 'PASS|FAIL') $(basename "$rubric" .md): $(echo "$said" | tr '\n' ' ' | cut -c1-300)" >> "$run/scores.txt"
  done
  rmdir "$project/memory" "$project" 2> /dev/null || true
}

if [ "$group" = outside ]; then
  for case in "$here"/outside/${CASE:-*}/; do
    n=0
    while [ $n -lt "${RUNS:-3}" ]; do
      n=$((n + 1))
      (one_outside "${case%/}" "$out/$(basename "$case")-$n") &
    done
    wait
  done
  for run in "$out"/*-[0-9]*/; do
    echo "$(basename "$run") \$$(python3 -I -c 'import json, sys; print(round(json.load(open(sys.argv[1])).get("total_cost_usd", 0), 3))' "$run/out.json")"
    sed 's/^/  /' "$run/scores.txt"
  done
  exit
fi

for case in "$here"/*/; do
  [ -f "$case/prompt.md" ] && cp -R "${case%/}" "$out/plugin/evals/"
done
python3 -I - "$out/plugin/evals" "$rules" <<'P'
import json, pathlib, sys
rules = pathlib.Path(sys.argv[2]).read_text()
for path in pathlib.Path(sys.argv[1]).glob("*/prompt.md") if rules else []:
    path.write_text(path.read_text().replace("---\n", "---\nappend_system_prompt: " + json.dumps(rules) + "\n", 1))
P
cd "$out/plugin"
claude plugin eval . --tag "$group" --case "${CASE:-*}" --runs "${RUNS:-3}" --model "$model" --judge-model "$judge" \
  --ablation "${ARMS:-none}" --scaffold --allow-tools Write Edit Bash --max-cost-usd "${MAX_USD:-5}" -j "${JOBS:-3}" \
  --no-publish --trust-plugin ${KEEP:+--keep-temp} --json "$out/result.json" > "$out/log.txt" 2>&1 || true
python3 -I - "$out/result.json" <<'P'
import collections, json, sys
for case in json.load(open(sys.argv[1]))["cases"]:
    for arm, runs in case["arms"].items():
        if not runs:
            continue
        passed = collections.Counter(g["name"] for r in runs for g in r["graders"] if g["passed"])
        names = dict.fromkeys(g["name"] for r in runs for g in r["graders"])
        errors = [r["error"] for r in runs if r["error"]]
        print(case["name"], arm, f"${sum(r['costUsd'] for r in runs) / len(runs):.2f} a run", errors or "")
        for name in names:
            print(f"  {passed[name]} of {len(runs)}  {name}")
P
