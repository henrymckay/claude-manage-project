# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Total a Claude Code session's tokens and list-price dollars per stage and model."""

import argparse
import collections
import collections.abc
import contextlib
import csv
import dataclasses
import datetime
import decimal
import json
import os
import pathlib
import re
import sys
import typing

_CACHE_WRITE_1H: typing.Final = decimal.Decimal(2)
_CACHE_WRITE_5M: typing.Final = decimal.Decimal("1.25")
_COLUMNS: typing.Final[tuple[str, ...]] = (
    "agents",
    "cache_read",
    "cache_write",
    "dollars",
    "effort",
    "input",
    "model",
    "output",
    "session",
    "stage",
    "started",
    "wall_minutes",
)
_FAST: typing.Final = decimal.Decimal(2)
_LONG_PROMPT: typing.Final = 100_000
_MILLION: typing.Final = decimal.Decimal(1_000_000)
_REACHED: typing.Final = 1
_UNKNOWN: typing.Final = 3
_WITHIN: typing.Final = 0
_SESSION: typing.Final = "session"


@dataclasses.dataclass(frozen=True, slots=True, kw_only=True)
class _Message:
    agent: str
    cache_read: int
    cache_write_1h: int
    cache_write_5m: int
    effort: str
    fast: bool
    input: int
    model: str
    output: int


@dataclasses.dataclass(frozen=True, slots=True, kw_only=True)
class _Price:
    cache_read: decimal.Decimal
    input: decimal.Decimal
    output: decimal.Decimal


@dataclasses.dataclass(frozen=True, slots=True, kw_only=True)
class _Transcript:
    agent: str
    label: str
    messages: tuple[_Message, ...]
    parent: str
    times: tuple[datetime.datetime, ...]


def _describe_efforts(efforts: collections.Counter[str]) -> str:
    """Return the efforts a row's responses ran at, a mixed row showing each.

    A skill's frontmatter changes the turn's effort from the moment it loads, so
    a stage can run partly at another effort than it was handed; naming only
    the most common value would hide that.

    :param efforts: How many responses ran at each effort.
    :returns: The one effort, or each as ``effort:count``, most common first,
        joined by ``/``; empty where no response recorded one.
    """
    if len(efforts) <= 1:
        return next(iter(efforts), "")
    return "/".join(f"{effort}:{count}" for effort, count in efforts.most_common())


def _fail(reason: str) -> typing.NoReturn:
    """Stop with the code that says the spend is unknown.

    :param reason: The line to print on standard error.
    """
    print(reason, file=sys.stderr)
    raise SystemExit(_UNKNOWN)


def _find_transcript(
    cwd: pathlib.Path, *, projects: pathlib.Path, session: str
) -> pathlib.Path | None:
    """Return the running session's transcript, wherever Claude Code keeps it.

    A session keeps its transcript under the directory it started in, which need
    not be the one this runs in, so the newest for a directory can be another
    session's; it is used only where no session is named.

    :param cwd: The directory to fall back to.
    :param projects: The folder holding one folder of transcripts per directory.
    :param session: The running session's id, empty where it is not known.
    :returns: The transcript, or None where there is none.
    """
    here = projects / re.sub(r"[^A-Za-z0-9]", "-", str(cwd))
    # A sandboxed run may be shown its own folder and not the list of them all.
    if session and (own := here / f"{session}.jsonl").is_file():
        return own
    files = projects.glob(f"*/{session}.jsonl") if session else here.glob("*.jsonl")
    return max(files, key=lambda file: file.stat().st_mtime, default=None)


def _list_lineage(
    agent: str, *, parents: collections.abc.Mapping[str, str]
) -> list[str]:
    """Return a subagent and those it was spawned under, nearest first.

    :param agent: The subagent's id, or the empty id of the session itself.
    :param parents: Each subagent's parent, empty for one the session spawned.
    :returns: The ids, the last one the stage the subagent belongs to.
    """
    lineage = [agent]
    while (parent := parents.get(lineage[-1], "")) and parent not in lineage:
        lineage.append(parent)
    return lineage


def _parse_message(
    message: collections.abc.Mapping[str, typing.Any], *, agent: str, effort: str
) -> _Message:
    """Return the token counts of one response.

    :param message: The record's ``message``, holding ``model`` and ``usage``.
    :param agent: The id of the subagent that sent it, empty for the session.
    :param effort: The effort the record says the response ran at.
    :returns: The response's counts.
    """
    usage = message.get("usage") or {}
    written = usage.get("cache_creation") or {}
    write_1h = written.get("ephemeral_1h_input_tokens", 0)
    return _Message(
        agent=agent,
        cache_read=usage.get("cache_read_input_tokens", 0),
        cache_write_1h=write_1h,
        cache_write_5m=written.get(
            "ephemeral_5m_input_tokens",
            usage.get("cache_creation_input_tokens", 0) - write_1h,
        ),
        effort=effort,
        fast=usage.get("speed") == "fast",
        input=usage.get("input_tokens", 0),
        model=str(message.get("model", "")),
        output=usage.get("output_tokens", 0),
    )


def _price_message(
    message: _Message, *, prices: collections.abc.Mapping[str, _Price]
) -> decimal.Decimal | None:
    """Return a response's list-price dollars.

    :param message: The response's counts.
    :param prices: List prices per million tokens by model.
    :returns: The dollars, or None for a model with no price.
    """
    model = _strip_model(message.model)
    written = message.cache_write_5m + message.cache_write_1h
    prompt = message.input + message.cache_read + written
    long = prices.get(f"{model} long") if prompt > _LONG_PROMPT else None
    price = long or prices.get(model)
    if price is None:
        return None
    paid = (
        message.input * price.input
        + message.output * price.output
        + message.cache_read * price.cache_read
        + message.cache_write_5m * price.input * _CACHE_WRITE_5M
        + message.cache_write_1h * price.input * _CACHE_WRITE_1H
    )
    return paid * (_FAST if message.fast else 1) / _MILLION


def _prices() -> dict[str, _Price]:
    """Return list prices per million tokens by model.

    Read from platform.claude.com/docs/en/about-claude/pricing on 2026-12-31. Only a
    model listed here is priced, at its own rate: a new one needs its line. A cloud's
    regional endpoint charges a tenth more, which is not counted.

    :returns: The prices by model ID without its date, a ``long`` one for a model
        that charges more for a prompt over 100,000 tokens.
    """
    rates = {
        "claude-fable-5": ("10", "50", "1"),
        "claude-fable-5-1": ("10", "50", "0.25"),
        "claude-fable-5-2": ("8", "40", "0.20"),
        "claude-haiku-4-5": ("1", "5", "0.10"),
        "claude-haiku-5-5": ("0.10", "0.50", "0.01"),
        "claude-haiku-5-5 long": ("0.50", "2.50", "0.05"),
        "claude-opus-4": ("15", "75", "1.50"),
        "claude-opus-4-1": ("15", "75", "1.50"),
        "claude-opus-4-5": ("5", "25", "0.50"),
        "claude-opus-4-6": ("5", "25", "0.50"),
        "claude-opus-4-7": ("5", "25", "0.50"),
        "claude-opus-4-8": ("5", "25", "0.50"),
        "claude-opus-5": ("5", "25", "0.50"),
        "claude-opus-5-5": ("4", "20", "0.20"),
        "claude-opus-5-6": ("4", "20", "0.20"),
        "claude-sonnet-4": ("3", "15", "0.30"),
        "claude-sonnet-4-5": ("3", "15", "0.30"),
        "claude-sonnet-4-6": ("3", "15", "0.30"),
        "claude-sonnet-5": ("2", "10", "0.20"),
        "claude-sonnet-5-5": ("2", "10", "0.10"),
        "claude-sonnet-5-6": ("2", "10", "0.10"),
    }
    return {
        model: _Price(
            cache_read=decimal.Decimal(cache_read),
            input=decimal.Decimal(input_),
            output=decimal.Decimal(output),
        )
        for model, (input_, output, cache_read) in rates.items()
    }


def _read_meta(path: pathlib.Path) -> dict[str, typing.Any]:
    """Return a subagent's metadata.

    :param path: The ``.meta.json`` beside the subagent's transcript.
    :returns: Its fields, or none where the file is absent.
    """
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _read_session(path: pathlib.Path) -> tuple[_Transcript, ...]:
    """Return the session's own transcript and each subagent's.

    :param path: The session's transcript, the ``.jsonl`` beside its folder.
    :returns: The session's transcript first, then each subagent's.
    :raises PermissionError: Where a file or folder of theirs cannot be read.
    """
    folder = path.with_suffix("") / "subagents"
    with contextlib.suppress(FileNotFoundError):
        # A glob passes over a folder it may not read, and the spend comes out low.
        os.listdir(folder)
    subagents = tuple(
        _read_transcript(
            file,
            agent=file.stem.removeprefix("agent-"),
            label=str(meta.get("description", "")),
            parent=str(meta.get("parentAgentId", "")).removeprefix("agent-"),
        )
        for file in sorted(folder.glob("agent-*.jsonl"))
        for meta in (_read_meta(file.with_suffix(".meta.json")),)
    )
    return (_read_transcript(path, agent="", label=_SESSION, parent=""), *subagents)


def _read_transcript(
    path: pathlib.Path, *, agent: str, label: str, parent: str
) -> _Transcript:
    """Return one transcript file's billed responses, each counted once.

    A response is written as one record per content block, each repeating its
    usage, so records are keyed by the response's id and the last one kept.

    :param path: The transcript file.
    :param agent: The subagent's id, empty for the session's own file.
    :param label: The stage's name: the subagent's description, or "session".
    :param parent: The id of the subagent that spawned it, if any.
    :returns: Its responses and the times of all its records.
    """
    by_id: dict[str, _Message] = {}
    times: list[datetime.datetime] = []
    with path.open(encoding="utf-8") as lines:
        for line in lines:
            record = json.loads(line)
            stamp = record.get("timestamp")
            if isinstance(stamp, str):
                times.append(datetime.datetime.fromisoformat(stamp))
            message = record.get("message")
            if (
                record.get("type") == "assistant"
                and isinstance(message, dict)
                and message.get("model") != "<synthetic>"
            ):
                by_id[message.get("id") or record.get("uuid")] = _parse_message(
                    message, agent=agent, effort=str(record.get("effort", ""))
                )
    return _Transcript(
        agent=agent,
        label=label,
        messages=tuple(by_id.values()),
        parent=parent,
        times=tuple(times),
    )


def _strip_model(model: str) -> str:
    """Return a model's ID as the price table has it, whichever cloud served it.

    Bedrock puts a region and a maker before the ID, or a whole address, and a version
    after it; Google Cloud joins the date with ``@``; ``[1m]`` can end any of them.

    :param model: The model as a transcript names it.
    :returns: Its bare ID, or the name as it stands where it holds none.
    """
    return re.sub(r"^.*\banthropic\.|([-@]\d{8})?(-v\d+(:\d+)?)?(\[\w+\])?$", "", model)


def _total_stage(
    transcripts: collections.abc.Sequence[_Transcript],
    *,
    label: str,
    prices: collections.abc.Mapping[str, _Price],
    session: str,
) -> list[dict[str, str]]:
    """Return one row per model for a stage's transcripts.

    :param transcripts: The stage's subagent and every subagent beneath it.
    :param label: The stage's name.
    :param prices: List prices per million tokens by model.
    :param session: The session's id.
    :returns: The stage's rows, ``agents`` counting the subagents that ran on
        each row's model, so the column sums across rows.
    """
    times = sorted(stamp for transcript in transcripts for stamp in transcript.times)
    by_model: dict[str, list[_Message]] = collections.defaultdict(list)
    for transcript in transcripts:
        for message in transcript.messages:
            by_model[message.model].append(message)
    rows = []
    for model, messages in sorted(by_model.items()):
        priced = [_price_message(message, prices=prices) for message in messages]
        known = [dollars for dollars in priced if dollars is not None]
        efforts = collections.Counter(
            message.effort for message in messages if message.effort
        )
        rows.append(
            {
                "agents": str(len({m.agent for m in messages if m.agent})),
                "cache_read": str(sum(message.cache_read for message in messages)),
                "cache_write": str(
                    sum(m.cache_write_5m + m.cache_write_1h for m in messages)
                ),
                "dollars": ""
                if len(known) < len(priced)
                else f"{sum(known, decimal.Decimal(0)):.2f}",
                "effort": _describe_efforts(efforts),
                "input": str(sum(message.input for message in messages)),
                "model": model,
                "output": str(sum(message.output for message in messages)),
                "session": session,
                "stage": label,
                "started": times[0]
                .astimezone(datetime.UTC)
                .isoformat(timespec="seconds"),
                "wall_minutes": f"{(times[-1] - times[0]).total_seconds() / 60:.1f}",
            }
        )
    return rows


def check_limit(
    rows: collections.abc.Sequence[collections.abc.Mapping[str, str]],
    *,
    limit: decimal.Decimal,
) -> tuple[str, int]:
    """Return the line that reports spend against a limit, and its exit code.

    :param rows: The ledger rows of every stage counted against the limit.
    :param limit: The spending limit, in list-price dollars.
    :returns: The line, and 1 once the known spend equals or passes the limit, 3
        where a model with no price leaves it unknown whether it did, else 0.
    """
    spent = sum(
        (decimal.Decimal(row["dollars"]) for row in rows if row["dollars"]),
        decimal.Decimal(0),
    )
    unpriced = ", ".join(sorted({row["model"] for row in rows if not row["dollars"]}))
    against = f"spent ${spent:.2f} of ${limit:.2f}"
    missing = f", not counting {unpriced} (no list price)" if unpriced else ""
    if spent >= limit:
        return f"limit reached: {against}{missing}", _REACHED
    if unpriced:
        return f"unknown, not passed: {against}{missing}", _UNKNOWN
    return f"within the limit: {against}", _WITHIN


def main() -> None:
    """Print the ledger rows as CSV, or the spend against a limit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "transcript",
        nargs="?",
        type=pathlib.Path,
        help="session .jsonl; default: the running session's, else this directory's "
        "newest",
    )
    parser.add_argument(
        "--agent",
        default="",
        help="a subagent's id, or 'session': total only it and those beneath it",
    )
    parser.add_argument(
        "--limit",
        type=decimal.Decimal,
        help="dollars: print the session's spend against it; exit 0 within it, "
        "1 once reached, 3 where the spend is unknown: no transcript, or a model "
        "with no price",
    )
    parser.add_argument(
        "--no-header",
        action="store_true",
        help="omit the header, to append to a ledger",
    )
    parser.add_argument(
        "--stage", default="", help="with --agent, the stage's name, e.g. M2"
    )
    arguments = parser.parse_args()
    config = os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude"
    try:
        path = arguments.transcript or _find_transcript(
            pathlib.Path.cwd(),
            projects=pathlib.Path(config) / "projects",
            session=os.environ.get("CLAUDE_CODE_SESSION_ID", ""),
        )
        if path is None or not path.is_file():
            _fail(f"no transcript found: {path or 'this session, or this directory'}")
        print(f"read {path}", file=sys.stderr)
        agent = "" if arguments.limit is not None else arguments.agent
        rows = total_session(path, agent=agent, stage=arguments.stage)
    except PermissionError as refused:
        # Uncaught it exits 1, which says that the limit is reached.
        _fail(f"the transcripts cannot be read: {refused}")
    if not rows:
        _fail(f"nothing to total for agent {agent!r} in {path}")
    if arguments.limit is not None:
        line, code = check_limit(rows, limit=arguments.limit)
        print(line)
        raise SystemExit(code)
    writer = csv.DictWriter[str](sys.stdout, fieldnames=_COLUMNS, lineterminator="\n")
    if not arguments.no_header:
        writer.writeheader()
    writer.writerows(rows)


def total_session(
    path: pathlib.Path, *, agent: str = "", stage: str = ""
) -> list[dict[str, str]]:
    """Return the ledger rows for a session, or for one subagent's stage.

    :param path: The session's transcript, the ``.jsonl`` beside its folder.
    :param agent: A subagent's id, to total it and every subagent beneath it,
        or ``session`` for the session's own responses.
    :param stage: With ``agent``, the stage's name in place of its description.
    :returns: One row per stage and model, nested subagents in their stage,
        in the order the stages started.
    """
    transcripts = [transcript for transcript in _read_session(path) if transcript.times]
    parents = {transcript.agent: transcript.parent for transcript in transcripts}
    labels = {transcript.agent: transcript.label for transcript in transcripts}
    wanted = agent.removeprefix("agent-")
    if wanted == _SESSION:
        stages = {"": [t for t in transcripts if not t.agent]}
    elif wanted:
        stages = {
            wanted: [
                t
                for t in transcripts
                if wanted in _list_lineage(t.agent, parents=parents)
            ]
        }
    else:
        stages = collections.defaultdict(list)
        for transcript in transcripts:
            root = _list_lineage(transcript.agent, parents=parents)[-1]
            stages[root].append(transcript)
    rows = [
        row
        for root, members in stages.items()
        if members
        for row in _total_stage(
            members,
            label=stage if wanted and stage else labels.get(root, root),
            prices=_prices(),
            session=path.stem,
        )
    ]
    return sorted(rows, key=lambda row: row["started"])


if __name__ == "__main__":
    main()
