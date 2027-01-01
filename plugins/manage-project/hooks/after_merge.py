"""PostToolUse and PostToolUseFailure: after a merge, say what is stale and what is still due.

It reads the event on standard input, prints one note where a shell command merged into the
repository's default branch, and is silent wherever it cannot tell. A command that failed may
have merged first, so it counts where the merge was not its last part.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys

import changed_plans

_HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1.*?^\s*\2$", re.DOTALL | re.MULTILINE)
_QUOTED = re.compile(r""""(?:\\.|[^"\\])*"|'[^']*'""")
_MERGE = re.compile(
    r"(?:^|[;&|(\n]|\bthen\b|\bdo\b)\s*(?:\w+=\S*\s+)*"
    r"(?:(?P<host>gh\s+pr\s+merge\b|gh\s+api\b[^\n;|&]*/merge\b)"
    r"|git(?:\s+-C\s+(?P<folder>\S+))?\s+merge\s(?!\s*--(?:abort|continue|quit))(?P<given>[^\n;|&]*))"
)
_BOX = re.compile(r"^- \[([ xX])\] \*\*M\d", re.MULTILINE)


def _hide(found: re.Match[str]) -> str:
    """Return as many letters as a text has, so that what stands after it keeps its place."""
    return "x" * len(found[0])


def _ask_git(folder: str, *words: str) -> str:
    """Return what a git command prints in a folder, or nothing where it fails."""
    ran = subprocess.run(
        ["git", "-C", folder, *words], capture_output=True, check=False, text=True
    )
    return ran.stdout.strip()


def _find_merged(command: str, *, failed: bool, start: str) -> str | None:
    """Return the folder a command merged in, or nothing where it merged nothing."""
    bare = _QUOTED.sub(_hide, _HEREDOC.sub(_hide, command))
    merges = list(_MERGE.finditer(bare))
    if not merges:
        return None
    last = merges[-1]
    if failed and not re.search(r"[;&|\n]\s*\S", bare[last.end() :]):
        return None
    # The event's folder is the one the command ended in, so a relative ``cd`` may have run already.
    named = os.path.expanduser(last["folder"] or "")
    stood = changed_plans.folder_at(command, start=start, before=last.start())
    tried = [os.path.join(stood, named), os.path.join(start, named), start]
    folder = next((each for each in tried if _ask_git(each, "rev-parse", "--git-dir")), start)
    if last["host"]:
        return folder
    branch = _ask_git(folder, "branch", "--show-current")
    default = _ask_git(folder, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    names = [default.partition("/")[2]] if default else ["main", "master", "trunk"]
    updates = any(word.split("/")[-1] == branch for word in last["given"].split())
    return folder if branch in names and not updates else None


def _say(folder: str) -> str:
    top = _ask_git(folder, "rev-parse", "--show-toplevel") or folder
    said = (
        "A merge has just run. Once it shows as merged, clear up what it made stale, as"
        " `use-git`, Merge, says: the branch here and on the host, its worktree, the memory"
        " note and the plan's box."
    )
    try:
        with open(os.path.join(top, "PLAN.md"), encoding="utf-8") as plan:
            boxes = _BOX.findall(plan.read())
    except (OSError, UnicodeDecodeError):
        boxes = []
    if boxes:
        done = len(boxes) - boxes.count(" ")
        said += (
            f" The plan has {done} of {len(boxes)} milestones ticked. Where this merge ends the"
            " project, `review-project`, Finish a whole project, comes before you call it merged,"
            " installed or done: load it, unless this session has already been through it."
        )
    return said


def _main() -> None:
    event = json.load(sys.stdin)
    command = event.get("tool_input", {}).get("command") or ""
    name = event.get("hook_event_name")
    failed = name == "PostToolUseFailure"
    folder = _find_merged(command, failed=failed, start=event.get("cwd") or "/")
    if folder:
        note = {"hookEventName": name, "additionalContext": _say(folder)}
        print(json.dumps({"hookSpecificOutput": note}))


if __name__ == "__main__":
    _main()
