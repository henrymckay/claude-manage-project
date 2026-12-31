# /// script
# requires-python = ">=3.12"
# dependencies = ["pytest"]
# ///
"""Tests for the hooks, run with ``uv run --script test_hooks.py``."""

import collections.abc
import concurrent.futures
import dataclasses
import json
import os
import pathlib
import subprocess

import pytest

_HOOKS = pathlib.Path(__file__).parent
_PLAN = """\
# Till

Adds up a shop's day for its owner.

Records: none.

**Who does what** — the owner opens it, this session builds it.

### Milestones

- [x] **M1 read** — R1; done when it reads
- [x] **M2 add** — R2; done when it adds

## Open

### Assumptions

- **A1 pounds only** — likely

### Questions

- **Q1 which printer?** — recommended: none
"""
_RECORDS = "command,commit,date,line,printed,result,stage\n"


def _call(name: str, **given: str) -> str:
    block = {"type": "tool_use", "name": name, "input": given}
    return json.dumps(
        {"type": "assistant", "message": {"content": [block]}}, separators=(",", ":")
    )


@dataclasses.dataclass(frozen=True, slots=True, kw_only=True)
class _Session:
    home: pathlib.Path

    @property
    def markers(self) -> pathlib.Path:
        return self.home / "run" / "claude-plugin-rules"

    @property
    def plan(self) -> pathlib.Path:
        return self.home / "till" / "PLAN.md"

    @property
    def records(self) -> pathlib.Path:
        return self.home / "till" / "verification.csv"

    @property
    def transcript(self) -> pathlib.Path:
        return self.home / "session.jsonl"

    def tick(self) -> str:
        return _call(
            "Edit", file_path=str(self.plan), new_string="- [x] **M2 add** — R2"
        )

    def run(self, hook: str, **event: object) -> str:
        given = {
            "session_id": "s1",
            "transcript_path": str(self.transcript),
            "cwd": str(self.plan.parent),
            **event,
        }
        return subprocess.run(
            ["sh", _HOOKS / hook],
            capture_output=True,
            check=True,
            env={**os.environ, "XDG_RUNTIME_DIR": str(self.home / "run")},
            input=json.dumps(given, separators=(",", ":")),
            text=True,
        ).stdout

    def stop(self, **event: object) -> str:
        return self.run(
            "unreviewed.sh",
            **{
                "background_tasks": [],
                "hook_event_name": "Stop",
                "last_assistant_message": "All done.",
                "stop_hook_active": False,
                **event,
            },
        )


@pytest.fixture
def session(tmp_path: pathlib.Path) -> _Session:
    built = _Session(home=tmp_path)
    (tmp_path / "run").mkdir(mode=0o700)
    built.plan.parent.mkdir()
    built.plan.write_text(_PLAN, encoding="utf-8")
    built.records.write_text(_RECORDS + "a,b,c,R1,e,pass,M1\n", encoding="utf-8")
    built.transcript.write_text(built.tick() + "\n", encoding="utf-8")
    return built


def _append(path: pathlib.Path, line: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + line + "\n", encoding="utf-8")


def _block_markers(session: _Session) -> None:
    session.markers.mkdir(mode=0o500)


def _forget_tick(session: _Session) -> None:
    session.transcript.write_text(
        _call("Read", file_path=str(session.plan)) + "\n", encoding="utf-8"
    )


def _link_markers(session: _Session) -> None:
    elsewhere = session.home / "elsewhere"
    elsewhere.mkdir()
    session.markers.symlink_to(elsewhere)


def _run_code_review(session: _Session) -> None:
    _append(session.transcript, _call("Skill", skill="code-review"))


def _run_reviewer(session: _Session) -> None:
    _append(session.transcript, _call("Agent", subagent_type="manage-project:reviewer"))


def test_when_last_milestone_ticked_unreviewed_then_reminder_is_valid_json(
    session: _Session,
) -> None:
    reminder = json.loads(session.stop())
    assert "unreviewed" in reminder["hookSpecificOutput"]["additionalContext"]


def test_when_started_outside_the_project_then_plan_found_from_transcript(
    session: _Session,
) -> None:
    assert session.stop(cwd="/") != ""


def test_when_session_stops_again_then_silent(session: _Session) -> None:
    session.stop()
    assert session.stop() == ""


def test_when_another_session_stops_then_reminded(session: _Session) -> None:
    session.stop()
    assert session.stop(session_id="s2") != ""


def test_when_eight_stops_race_then_one_speaks(session: _Session) -> None:
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        said = list(pool.map(lambda _: session.stop(), range(8)))
    assert sum(text != "" for text in said) == 1


@pytest.mark.parametrize(
    "event",
    argvalues=[
        pytest.param({"stop_hook_active": True}, id="already going on"),
        pytest.param({"background_tasks": [{"id": "1"}]}, id="agent running"),
        pytest.param(
            {"last_assistant_message": "Finished, but unreviewed."}, id="says so"
        ),
        pytest.param({"session_id": "../../etc"}, id="session not a plain id"),
        pytest.param({"transcript_path": "/none.jsonl"}, id="no transcript"),
    ],
)
def test_when_event_leaves_doubt_then_silent(
    event: dict[str, object], session: _Session
) -> None:
    assert session.stop(**event) == ""


@pytest.mark.parametrize(
    "change",
    argvalues=[
        pytest.param(_run_reviewer, id="reviewer ran"),
        pytest.param(_run_code_review, id="code review ran"),
        pytest.param(
            lambda s: _append(s.records, "x,y,z,Acceptance,ok,pass,review"),
            id="review recorded",
        ),
        pytest.param(
            lambda s: s.plan.write_text(_PLAN.replace("[x] **M2", "[ ] **M2")),
            id="milestone open",
        ),
        pytest.param(_forget_tick, id="ticked in another session"),
        pytest.param(lambda s: s.plan.unlink(), id="no plan"),
        pytest.param(
            lambda s: s.plan.write_text("# List\n\n- [x] milk\n"), id="another form"
        ),
        pytest.param(_block_markers, id="marker folder cannot be written"),
        pytest.param(_link_markers, id="marker folder is a link"),
    ],
)
def test_when_state_leaves_doubt_then_silent(
    change: collections.abc.Callable[[_Session], object], session: _Session
) -> None:
    change(session)
    assert session.stop() == ""


def test_when_session_starts_then_plan_state_printed(session: _Session) -> None:
    printed = session.run("where-it-stands.sh", source="startup").splitlines()
    assert printed[1:] == [
        "- For: Adds up a shop's day for its owner.",
        "- Who does what — the owner opens it, this session builds it.",
        "- Milestones: all 2 ticked; verification.csv holds no review",
        "- Questions nobody has answered (1):",
        "  - Q1 which printer? — recommended: none",
        "- Assumptions nobody has confirmed (1):",
        "  - A1 pounds only — likely",
    ]


def test_when_milestone_open_then_it_is_named_next(session: _Session) -> None:
    session.plan.write_text(_PLAN.replace("[x] **M2", "[ ] **M2"), encoding="utf-8")
    printed = session.run("where-it-stands.sh", source="startup")
    assert "1 of 2 ticked; next is M2 add — R2; done when it adds\n" in printed


def test_when_plan_holds_control_characters_and_a_long_line_then_both_cut(
    session: _Session,
) -> None:
    text = _PLAN.replace("which printer?", "\x1b[31m" + "x" * 300)
    session.plan.write_text(text, encoding="utf-8")
    lines = session.run("where-it-stands.sh", source="startup").splitlines()
    assert ("\x1b" in "".join(lines), max(map(len, lines[1:]))) == (False, 204)


def test_when_no_question_is_open_then_none_mentioned(session: _Session) -> None:
    text = _PLAN[: _PLAN.index("### Questions")]
    session.plan.write_text(text, encoding="utf-8")
    assert "Questions" not in session.run("where-it-stands.sh", source="startup")


def test_when_more_than_five_questions_then_rest_counted(session: _Session) -> None:
    many = "".join(f"- **Q{n} more?** — yes\n" for n in range(2, 8))
    _append(session.plan, many)
    printed = session.run("where-it-stands.sh", source="startup")
    assert "(7):" in printed and "  - and 2 more in the file" in printed


def test_when_plan_quotes_a_form_in_a_code_block_then_it_is_not_read(
    session: _Session,
) -> None:
    _append(session.plan, "```\n- **Q2 in a template?** — none\n```")
    printed = session.run("where-it-stands.sh", source="startup")
    assert "Questions nobody has answered (1):" in printed


@pytest.mark.parametrize(
    "change",
    argvalues=[
        pytest.param(lambda s: _append(s.records, "x,y,z,R1,ok,pass,review"), id="one"),
        pytest.param(lambda s: s.records.unlink(), id="no records kept"),
    ],
)
def test_when_review_recorded_or_no_records_then_no_remark(
    change: collections.abc.Callable[[_Session], object], session: _Session
) -> None:
    change(session)
    printed = session.run("where-it-stands.sh", source="startup")
    assert "- Milestones: all 2 ticked\n" in printed


def test_when_started_in_a_subfolder_then_plan_at_the_repository_root_read(
    session: _Session,
) -> None:
    session.transcript.unlink()
    below = session.plan.parent / "src"
    below.mkdir()
    subprocess.run(["git", "init", "-q", session.plan.parent], check=True)
    printed = session.run("where-it-stands.sh", cwd=str(below), source="startup")
    assert "/till/PLAN.md stands" in printed


@pytest.mark.parametrize(
    "calls",
    argvalues=[
        pytest.param([("Edit", "till"), ("Read", "other")], id="last written"),
        pytest.param([("Read", "other"), ("Read", "till")], id="last named"),
    ],
)
def test_when_transcript_names_several_plans_then_the_one_worked_on_read(
    calls: list[tuple[str, str]], session: _Session
) -> None:
    other = session.home / "other"
    other.mkdir()
    (other / "PLAN.md").write_text(_PLAN, encoding="utf-8")
    session.transcript.write_text(
        "".join(
            _call(name, file_path=f"{session.home}/{folder}/PLAN.md") + "\n"
            for name, folder in calls
        ),
        encoding="utf-8",
    )
    printed = session.run("where-it-stands.sh", cwd="/", source="resume")
    assert "/till/PLAN.md stands" in printed


@pytest.mark.parametrize("plan", argvalues=["# List\n\n- [x] milk\n", ""])
def test_when_no_plan_in_the_standard_form_then_nothing_printed(
    plan: str, session: _Session
) -> None:
    session.plan.write_text(plan, encoding="utf-8")
    assert session.run("where-it-stands.sh", source="startup") == ""


def test_when_compacted_then_script_path_filled_in(session: _Session) -> None:
    printed = session.run("where-it-stands.sh", source="compact")
    assert f'python3 "{_HOOKS.parent.resolve()}/scripts/said.py"' in printed


def test_when_checking_agent_starts_then_told_where_the_words_are(
    session: _Session,
) -> None:
    told = json.loads(session.run("asked-for.sh", hook_event_name="SubagentStart"))
    assert f'"{session.transcript}"' in told["hookSpecificOutput"]["additionalContext"]


def test_when_agent_starts_with_no_transcript_then_silent(session: _Session) -> None:
    session.transcript.unlink()
    assert session.run("asked-for.sh", hook_event_name="SubagentStart") == ""


def test_when_agent_starts_then_start_up_list_is_valid_json(
    session: _Session,
) -> None:
    told = json.loads(session.run("session-start.sh", hook_event_name="SubagentStart"))
    context = (_HOOKS / "context.md").read_text(encoding="utf-8").strip()
    assert context in told["hookSpecificOutput"]["additionalContext"]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q", "-p", "no:cacheprovider"]))
