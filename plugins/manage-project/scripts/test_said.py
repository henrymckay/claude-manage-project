# /// script
# requires-python = ">=3.12"
# dependencies = ["pytest"]
# ///
"""Tests for said.py, run with ``uv run --script test_said.py``."""

import json
import pathlib
import subprocess
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import said


def _user(content: object, *, uuid: str, **fields: object) -> str:
    return json.dumps(
        {
            "message": {"content": content, "role": "user"},
            "timestamp": f"2026-12-31T10:0{uuid[-1]}:00Z",
            "type": "user",
            "uuid": uuid,
            **fields,
        }
    )


@pytest.fixture
def transcript() -> list[str]:
    skill = {"input": {"skill": "plan-project"}, "name": "Skill", "type": "tool_use"}
    other = {"input": {"command": "ls"}, "name": "Bash", "type": "tool_use"}
    return [
        _user("Build me a till", uuid="u1", origin={"kind": "human"}),
        _user("Build me a till", uuid="u1", origin={"kind": "human"}),
        json.dumps({"message": {"content": [skill, other]}, "type": "assistant"}),
        json.dumps({"message": {"content": [skill]}, "type": "assistant"}),
        _user([{"type": "text", "text": "In euros"}], uuid="u2"),
        _user([{"type": "tool_result", "content": "a.txt"}], uuid="u3"),
        _user(
            [{"type": "tool_result", "content": "answered"}],
            toolUseResult={"answers": {"Which till?": "The small one"}},
            uuid="u4",
        ),
        _user("<command-name>/compact</command-name>", uuid="u5"),
        _user("Summary of the session", isCompactSummary=True, uuid="u6"),
        _user("Loaded text of a skill", isMeta=True, uuid="u7"),
        _user("A brief for an agent", isSidechain=True, uuid="u8"),
        _user("Report of an agent", origin={"kind": "agent"}, uuid="u9"),
        '{"type": "user", "message": {"content": "cut sho',
    ]


def test_when_lines_parsed_then_only_typed_words_kept(transcript: list[str]) -> None:
    messages, _ = said.parse_lines(transcript)
    assert [text for _, text in messages] == [
        "Build me a till",
        "In euros",
        "[asked: Which till?]\nThe small one",
    ]


def test_when_lines_parsed_then_each_skill_listed_once(transcript: list[str]) -> None:
    _, skills = said.parse_lines(transcript)
    assert skills == ["plan-project"]


def test_when_run_on_a_transcript_then_words_printed_oldest_first(
    tmp_path: pathlib.Path, transcript: list[str]
) -> None:
    path = tmp_path / "session.jsonl"
    path.write_text("\n".join(transcript), encoding="utf-8")
    printed = subprocess.run(
        [sys.executable, said.__file__, path],
        capture_output=True,
        check=True,
        text=True,
    ).stdout
    assert printed.index("Build me a till") < printed.index("In euros")


def test_when_no_session_named_then_error_code(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.setattr(sys, "argv", ["said.py"])
    with pytest.raises(SystemExit) as stopped:
        said.main()
    assert stopped.value.code == 2


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q", "-p", "no:cacheprovider"]))
