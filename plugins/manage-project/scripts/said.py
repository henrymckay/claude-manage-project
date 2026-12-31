# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Print what the user typed in a Claude Code session, word for word, and its skills."""

import argparse
import collections.abc
import json
import os
import pathlib
import typing

_NOT_TYPED: typing.Final = (
    "<command-",
    "<local-command",
    "<system-reminder",
    "<task-notification",
    "Caveat:",
)


def _find_transcripts() -> list[pathlib.Path]:
    """Return the running session's transcript, or none where no session is named.

    :returns: The one file whose name is the session's id, wherever it is kept.
    """
    session = os.environ.get("CLAUDE_CODE_SESSION_ID")
    config = os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude"
    projects = pathlib.Path(config) / "projects"
    return sorted(projects.glob(f"*/{session}.jsonl")) if session else []


def _is_typed(record: collections.abc.Mapping[str, typing.Any], *, text: str) -> bool:
    """Return whether a user record holds the user's own words.

    :param record: The transcript's record.
    :param text: The text it carries.
    :returns: False for what a command, a tool, a reminder, a summary or another
        agent wrote; the record's own ``origin`` decides where it has one.
    """
    if record.get("isMeta") or record.get("isCompactSummary") or not text.strip():
        return False
    origin = record.get("origin")
    if isinstance(origin, dict):
        return origin.get("kind") == "human"
    return not text.lstrip().startswith(_NOT_TYPED)


def _list_blocks(
    record: collections.abc.Mapping[str, typing.Any], *, kind: str
) -> list[dict[str, typing.Any]]:
    """Return a message's content blocks of one kind.

    :param record: The transcript's record.
    :param kind: The block type wanted, ``text`` or ``tool_use``.
    :returns: Its blocks, a plain string counting as one of text.
    """
    content = (record.get("message") or {}).get("content") or []
    blocks = (
        [{"text": content, "type": "text"}] if isinstance(content, str) else content
    )
    return [b for b in blocks if isinstance(b, dict) and b.get("type") == kind]


def _read_answers(record: collections.abc.Mapping[str, typing.Any]) -> str:
    """Return the user's answers to a question prompt, each under its question.

    :param record: The transcript's record.
    :returns: The answers, empty where the record holds none.
    """
    result = record.get("toolUseResult")
    answers = result.get("answers") if isinstance(result, dict) else None
    pairs = answers.items() if isinstance(answers, dict) else ()
    return "\n".join(f"[asked: {question}]\n{answer}" for question, answer in pairs)


def main() -> None:
    """Print each named session's typed messages, or the running session's."""
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="The output is the user's private text: never put it in a "
        "repository, an issue or a message.",
    )
    parser.add_argument("transcript", nargs="*", type=pathlib.Path)
    paths = parser.parse_args().transcript or _find_transcripts()
    if not paths:
        parser.error("no transcript found; name one")
    for path in paths:
        with path.open(encoding="utf-8", errors="replace") as lines:
            messages, skills = parse_lines(lines)
        words = sum(len(text.split()) for _, text in messages)
        print(f"# {len(messages)} messages the user typed, {words} words\n")
        for sent, text in messages:
            print(f"## {sent[:16].replace('T', ' ')} UTC\n\n{text.strip()}\n")
        print(f"# Skills the session loaded\n\n{', '.join(skills) or 'none'}")


def parse_lines(
    lines: collections.abc.Iterable[str],
) -> tuple[list[tuple[str, str]], list[str]]:
    """Return what the user typed in a transcript and the skills it loaded.

    :param lines: The transcript's lines, one JSON record each; a broken one, such
        as the last line of a session still running, is passed over.
    :returns: Each message with the time it was sent, oldest first and counted once
        where a resumed session repeats its record, then the skills' names.
    """
    messages: dict[str, tuple[str, str]] = {}
    skills: dict[str, None] = {}
    for line in lines:
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if not isinstance(record, dict) or record.get("isSidechain"):
            continue
        if record.get("type") == "assistant":
            for block in _list_blocks(record, kind="tool_use"):
                name = (block.get("input") or {}).get("skill")
                if block.get("name") == "Skill" and name:
                    skills[name] = None
        elif record.get("type") == "user":
            blocks = _list_blocks(record, kind="text")
            text = "\n".join(block.get("text", "") for block in blocks)
            said = _read_answers(record) or (
                text if _is_typed(record, text=text) else ""
            )
            if said:
                key = record.get("uuid") or f"line {len(messages)}"
                messages.setdefault(key, (record.get("timestamp", ""), said))
    return list(messages.values()), list(skills)


if __name__ == "__main__":
    main()
