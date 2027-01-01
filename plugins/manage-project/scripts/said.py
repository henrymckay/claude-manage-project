# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""Print what the user typed in a Claude Code session, word for word, and its skills."""

import argparse
import collections.abc
import dataclasses
import json
import os
import pathlib
import re
import typing

_ABOUT: typing.Final = """\
Every line of a message starts with "> ", under the time it was sent.
"the user" heads only what the session's record says they typed or answered.
"source not confirmed" heads text whose record names no sender, such as the prompt a
script started the run with: check the work against it too, and say so where a fault
rests on it alone.
Text between <pasted_content> tags is something the user pasted: what they were looking
at, not their instruction.
"""
_HARNESS: typing.Final = re.compile(
    r"\s*(<[a-z]|\[request interrupted|caveat:)", re.IGNORECASE
)


@dataclasses.dataclass(frozen=True)
class Message:
    """A message of the session, and who its record says it is from."""

    sender: str
    sent: str
    text: str


def _find_transcripts() -> list[pathlib.Path]:
    """Return the running session's transcript, or none where no session is named.

    :returns: The one file whose name is the session's id, wherever it is kept.
    """
    session = os.environ.get("CLAUDE_CODE_SESSION_ID")
    config = os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude"
    projects = pathlib.Path(config) / "projects"
    if not session:
        return []
    here = re.sub(r"[^A-Za-z0-9]", "-", str(pathlib.Path.cwd()))
    # A sandboxed run may be shown its own folder and not the list of them all.
    own = projects / here / f"{session}.jsonl"
    return [own] if own.is_file() else sorted(projects.glob(f"*/{session}.jsonl"))


def _list_blocks(content: object, *, kind: str) -> list[dict[str, typing.Any]]:
    """Return a message's content blocks of one kind.

    :param content: The message's content, a plain string counting as one text block.
    :param kind: The block type wanted, such as ``text`` or ``tool_use``.
    :returns: Its blocks.
    """
    if isinstance(content, str):
        content = [{"text": content, "type": "text"}]
    blocks = content if isinstance(content, list) else []
    return [b for b in blocks if isinstance(b, dict) and b.get("type") == kind]


def _name_sender(record: collections.abc.Mapping[str, typing.Any], *, text: str) -> str:
    """Return who a message is from, as its heading says it.

    :param record: The transcript's record.
    :param text: The text it carries.
    :returns: The user only where the record says so, and nothing for what a command,
        a tool, a summary or another agent wrote.
    """
    if record.get("isMeta") or record.get("isCompactSummary") or not text.strip():
        return ""
    origin = record.get("origin")
    if origin is None:
        return "" if _HARNESS.match(text) else "source not confirmed"
    human = isinstance(origin, dict) and origin.get("kind") == "human"
    return "the user" if human else ""


def _read_answers(result: collections.abc.Mapping[str, typing.Any]) -> str:
    """Return the user's answers to a question prompt, each under its question.

    :param result: What the question tool returned.
    :returns: The answers, with the note the user typed beside one.
    """
    notes = result.get("annotations") or {}
    lines = []
    for question, answer in (result.get("answers") or {}).items():
        note = (notes.get(question) or {}).get("notes")
        lines += [
            f"[asked: {question}]",
            f"{answer}",
            f"[noted: {note}]" if note else "",
        ]
    return "\n".join(filter(None, lines))


def _unwrap(record: dict[str, typing.Any]) -> dict[str, typing.Any]:
    """Return a message sent while Claude was at work in the form of one that waited.

    :param record: The transcript's record.
    :returns: The message an attachment holds, any other record as it stands.
    """
    queued = record.get("attachment") or {}
    if queued.get("type") != "queued_command":
        return record
    message = {"content": queued.get("prompt")}
    return {**record, **queued, "message": message, "type": "user"}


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
        words = sum(len(message.text.split()) for message in messages)
        print(f"# {len(messages)} messages, {words} words\n\n{_ABOUT}")
        for message in messages:
            quoted = "\n".join(
                f"> {line}" for line in message.text.strip().splitlines()
            )
            sent = message.sent[:16].replace("T", " ")
            print(f"## {sent} UTC, {message.sender}\n\n{quoted}\n")
        print(f"# Skills the session loaded\n\n{', '.join(skills) or 'none'}")


def parse_lines(
    lines: collections.abc.Iterable[str],
) -> tuple[list[Message], list[str]]:
    """Return what the user typed in a transcript and the skills it loaded.

    :param lines: The transcript's lines, one JSON record each; a broken one, such
        as the last line of a session still running, is passed over.
    :returns: Each message, oldest first and counted once where a resumed session
        repeats its record, then the skills' names.
    """
    asked: set[str] = set()
    messages: dict[str, Message] = {}
    skills: dict[str, None] = {}
    for line in lines:
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if not isinstance(record, dict) or record.get("isSidechain"):
            continue
        record = _unwrap(record)
        content = (record.get("message") or {}).get("content")
        if record.get("type") == "assistant":
            for block in _list_blocks(content, kind="tool_use"):
                name = (block.get("input") or {}).get("skill")
                if block.get("name") == "Skill" and name:
                    skills[name] = None
                elif block.get("name") == "AskUserQuestion":
                    asked.add(block.get("id"))
        elif record.get("type") == "user":
            result = record.get("toolUseResult")
            calls = {
                b.get("tool_use_id") for b in _list_blocks(content, kind="tool_result")
            }
            if calls and calls <= asked and isinstance(result, dict):
                sender, text = "the user", _read_answers(result)
            else:
                text = "\n".join(
                    b.get("text", "") for b in _list_blocks(content, kind="text")
                )
                sender = _name_sender(record, text=text)
            if sender and text:
                key = record.get("uuid") or f"line {len(messages)}"
                sent = record.get("timestamp") or ""
                messages.setdefault(key, Message(sender=sender, sent=sent, text=text))
    return list(messages.values()), list(skills)


if __name__ == "__main__":
    main()
