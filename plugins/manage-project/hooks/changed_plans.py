"""Print each PLAN.md a Claude Code session changed, the last changed first, one a line.

After a tab each line says what ties that plan to the session, in words that claim no more than
was seen: a change by a script of the session's own, or by the shell on a path with a space, is
missed.

Its arguments are the session's transcript and the plan of its folder, or "". That plan comes
first where the session changed it, else last, but a sample inside a project comes after that
project's. It comes first too where the plan changed last went with its folder, as a worktree
does once merged: the older ones no longer say what the session is about, so without it nothing
is printed.

A plan counts where the session's own record shows a tool writing it, or a shell command that
writes and names it, with the file changed on disk since. One it only read may be a stranger's
in a folder it cloned, or another session's.
"""

from __future__ import annotations

import datetime
import json
import os
import re
import signal
import sys
from collections.abc import Iterator
from typing import Any

_CD = re.compile(r"""(?:^|[;&|(\n])\s*cd\s+(?:"([^"]+)"|'([^']+)'|([^\s;&|)]+))""")
_SCRATCH = re.compile(r"/tmp/claude-\d+/")
# No path is longer, and without a limit one long unbroken string would hold the hook up.
_PATH = r"""[^\s'"=()<>;|&,]{0,400}PLAN\.md\b"""
_NAMED = re.compile(_PATH)
_SET = re.compile(r"""(?:^|[\s;&|(])(\w+)=["']?([^\s"';&|]+)""")
_VARIABLE = re.compile(r"\$\{?(\w+)\}?")
_WRITES = re.compile(
    rf"""\b(?:sed|perl)\b[^\n;|&]*\s-\w*i|>\s*["']?{_PATH}|\b(?:tee|mv|cp)\b[^\n;|&]*PLAN\.md\b"""
    r"""|\.write(?:_text|_bytes|lines)?\(|\bopen\([^)\n]*["'][wax]"""
)


def _find_folder(command: str, *, before: int, start: str) -> str:
    """Return the folder a shell command stands in at one place in its text."""
    folder = start
    for found in _CD.finditer(command[:before]):
        target = os.path.expanduser(next(part for part in found.groups() if part))
        folder = os.path.normpath(os.path.join(folder, target))
    return folder


def _list_calls(transcript: str) -> Iterator[tuple[dict[str, Any], dict[str, Any]]]:
    with open(transcript, "rb") as lines:
        for line in lines:
            if b"PLAN.md" not in line or b'"tool_use"' not in line:
                continue
            try:
                record = json.loads(line)
                # A tool's result can be shaped like a call, but has a record of its own type.
                calls = record["message"]["content"] if record["type"] == "assistant" else []
                yield from ((record, call) for call in calls if call["type"] == "tool_use")
            except (KeyError, TypeError, ValueError):
                continue


def _list_named(record: dict[str, Any], call: dict[str, Any]) -> Iterator[str]:
    given = call.get("input") or {}
    if call.get("name") in ("Edit", "Write"):
        yield given["file_path"]
        return
    command = str(given.get("command")) if call.get("name") == "Bash" else ""
    if not _WRITES.search(command):
        return
    start = record.get("cwd") or "/"
    values = dict(_SET.findall(command))
    for named in _NAMED.finditer(command):
        told = _VARIABLE.sub(lambda found: values.get(found[1], found[0]), named[0])
        folder = _find_folder(command, before=named.start(), start=start)
        yield os.path.normpath(os.path.join(folder, os.path.expanduser(told)))


def _is_gone(path: str) -> bool:
    """Say whether a plan went with its folder, out of a folder that still stands."""
    folder = os.path.dirname(path)
    return not os.path.exists(folder) and os.path.isdir(os.path.dirname(folder))


def list_changed(transcript: str) -> list[str]:
    """Return the plans a session changed, the last changed first, those gone included."""
    plans: dict[str, str] = {}
    for record, call in _list_calls(transcript):
        try:
            sent = datetime.datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
            for path in _list_named(record, call):
                if os.path.basename(path) != "PLAN.md" or _SCRATCH.search(path):
                    continue
                if not os.path.isabs(path) or not path.isprintable():
                    continue
                written = os.path.isfile(path) and os.path.getmtime(path) >= sent.timestamp()
                # A path made out from a shell command may never have been there.
                if written or (call["name"] != "Bash" and _is_gone(path)):
                    plans.pop(os.path.realpath(path), None)
                    plans[os.path.realpath(path)] = path
        except (KeyError, OSError, TypeError, ValueError):
            continue
    return list(reversed(list(plans.values())))


def _main() -> None:
    # The hook has ten seconds for all it prints; stopped here, it falls back on the folder's plan.
    signal.alarm(4)
    transcript, here = sys.argv[1:]
    changed = list_changed(transcript)
    plans = [path for path in changed if os.path.isfile(path)]
    gone = bool(changed) and not os.path.isfile(changed[0])
    if gone and not here:
        return
    own = [path for path in plans if here and os.path.samefile(path, here)]
    lead = own[:1] or ([here] if gone else [])
    rest = [path for path in plans if path not in own]
    if here and not lead:
        rest.append(here)
    # A sample in a project's own folders never stands before the project's plan, unless the
    # session sits with it and changed it.
    folders = {
        path: os.path.join(os.path.dirname(os.path.realpath(path)), "") for path in [*lead, *rest]
    }
    rest.sort(
        key=lambda path: any(
            folders[path] != top and folders[path].startswith(top) for top in folders.values()
        )
    )
    for path in [*lead, *rest]:
        ties = ["of this folder"] if path in own or path == here else []
        if [path] == changed[:1]:
            ties.append("last seen changed by this session")
        elif path in changed:
            ties.append("changed earlier by this session")
        print(path, ", ".join(ties), sep="\t")


if __name__ == "__main__":
    _main()
