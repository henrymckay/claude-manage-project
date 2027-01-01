"""Print each PLAN.md a Claude Code session changed, the last changed first, one a line.

Its arguments are the session's transcript and the plan of its folder, which comes last, or "".

A plan counts where the session's own record shows a tool writing it, or a shell command that
writes and names it, with the file changed on disk since. One it only read may be a stranger's
in a folder it cloned, or another session's.
"""

from __future__ import annotations

import datetime
import json
import os
import re
import sys
from typing import Any, Iterator

_CD = re.compile(r"""(?:^|[;&|(\n])\s*cd\s+(?:"([^"]+)"|'([^']+)'|([^\s;&|)]+))""")
_SCRATCH = re.compile(r"/tmp/claude-\d+/")
_NAMED = re.compile(r"""[^\s'"=()<>;|&,]*PLAN\.md\b""")
_WRITES = re.compile(
    r"""\b(?:sed|perl)\b[^\n;|&]*\s-\w*i|>\s*["']?[^\s'"<>;|&]*PLAN\.md\b|\b(?:tee|mv|cp)\b"""
    r"""|\.write(?:_text|_bytes|lines)?\(|\bopen\([^)\n]*["'][wax]"""
)


def folder_at(command: str, *, start: str, before: int | None = None) -> str:
    """Return the folder a shell command stands in once it has run its last ``cd``."""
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


def _list_written(record: dict[str, Any], call: dict[str, Any]) -> Iterator[str]:
    given = call.get("input") or {}
    if call.get("name") in ("Edit", "Write"):
        if os.path.basename(str(given.get("file_path"))) == "PLAN.md":
            yield given["file_path"]
        return
    command = str(given.get("command")) if call.get("name") == "Bash" else ""
    if not _WRITES.search(command):
        return
    sent = datetime.datetime.fromisoformat(record["timestamp"].replace("Z", "+00:00"))
    start = record.get("cwd") or "/"
    for named in _NAMED.finditer(command):
        folder = folder_at(command, start=start, before=named.start())
        path = os.path.normpath(os.path.join(folder, os.path.expanduser(named.group())))
        if os.path.isfile(path) and os.path.getmtime(path) >= sent.timestamp():
            yield path


def list_changed(transcript: str) -> list[str]:
    """Return the plans a session changed that still exist, the last changed first."""
    plans: dict[str, str] = {}
    for record, call in _list_calls(transcript):
        try:
            written = list(_list_written(record, call))
        except (KeyError, TypeError, ValueError):
            continue
        for path in written:
            plans.pop(os.path.realpath(path), None)
            plans[os.path.realpath(path)] = path
    return [
        path
        for path in reversed(list(plans.values()))
        if os.path.isabs(path)
        and path.isprintable()
        and os.path.isfile(path)
        and not _SCRATCH.search(path)
    ]


def _main() -> None:
    transcript, here = sys.argv[1:]
    plans = list_changed(transcript)
    if here and not any(os.path.samefile(here, plan) for plan in plans):
        plans.append(here)
    print(*plans, sep="\n")


if __name__ == "__main__":
    _main()
