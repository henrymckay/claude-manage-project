# /// script
# requires-python = ">=3.12"
# dependencies = ["pytest"]
# ///
"""Tests for costs.py, run with ``uv run --script test_costs.py``."""

import json
import pathlib
import re
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import costs


def _response(
    identity: str,
    *,
    effort: str = "medium",
    model: str,
    output: int,
    stamp: str,
    speed: str = "standard",
) -> dict[str, object]:
    return {
        "effort": effort,
        "message": {
            "id": identity,
            "model": model,
            "usage": {
                "cache_creation": {
                    "ephemeral_1h_input_tokens": 0,
                    "ephemeral_5m_input_tokens": 1_000_000,
                },
                "cache_creation_input_tokens": 1_000_000,
                "cache_read_input_tokens": 1_000_000,
                "input_tokens": 1_000_000,
                "output_tokens": output,
                "speed": speed,
            },
        },
        "timestamp": stamp,
        "type": "assistant",
    }


def _write(path: pathlib.Path, records: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(record) + "\n" for record in records))


@pytest.fixture
def session(tmp_path: pathlib.Path) -> pathlib.Path:
    main = tmp_path / "s1.jsonl"
    opus = "claude-opus-5-5"
    sonnet = "claude-sonnet-5-5"
    _write(
        main,
        [
            _response("r1", model=opus, output=0, stamp="2026-11-19T10:00:00Z"),
            _response("r1", model=opus, output=0, stamp="2026-11-19T10:00:01Z"),
        ],
    )
    folder = tmp_path / "s1" / "subagents"
    _write(
        folder / "agent-m2.jsonl",
        [_response("r2", model=sonnet, output=0, stamp="2026-11-19T10:01:00Z")],
    )
    (folder / "agent-m2.meta.json").write_text(json.dumps({"description": "Build M2"}))
    _write(
        folder / "agent-ev.jsonl",
        [
            _response(
                "r3",
                model=sonnet,
                output=1_000_000,
                stamp="2026-11-19T10:31:00Z",
                speed="fast",
            )
        ],
    )
    (folder / "agent-ev.meta.json").write_text(
        json.dumps({"description": "Evaluate M2", "parentAgentId": "m2"})
    )
    return main


def test_when_session_totalled_then_repeated_response_counted_once(
    session: pathlib.Path,
) -> None:
    rows = costs.total_session(session, agent="session")
    assert [(row["input"], row["dollars"]) for row in rows] == [("1000000", "9.20")]


def test_when_stage_totalled_then_nested_subagent_counted_in_it(
    session: pathlib.Path,
) -> None:
    rows = costs.total_session(session, agent="m2", stage="M2")
    assert [
        (row["stage"], row["agents"], row["dollars"], row["wall_minutes"])
        for row in rows
    ] == [("M2", "2", "33.80", "30.0")]


def test_when_nested_subagent_selected_then_only_it_totalled(
    session: pathlib.Path,
) -> None:
    rows = costs.total_session(session, agent="agent-ev")
    assert [(row["stage"], row["dollars"]) for row in rows] == [
        ("Evaluate M2", "29.20")
    ]


def test_when_stage_ran_at_two_efforts_then_each_shown(tmp_path: pathlib.Path) -> None:
    main = tmp_path / "s2.jsonl"
    opus = "claude-opus-5-5"
    _write(
        main,
        [
            _response(
                "r1", effort="high", model=opus, output=0, stamp="2026-11-19T10:00:00Z"
            ),
            _response("r2", model=opus, output=0, stamp="2026-11-19T10:01:00Z"),
            _response("r3", model=opus, output=0, stamp="2026-11-19T10:02:00Z"),
        ],
    )
    rows = costs.total_session(main, agent="session")
    assert [row["effort"] for row in rows] == ["medium:2/high:1"]


def test_when_spend_below_limit_then_within_it(session: pathlib.Path) -> None:
    rows = costs.total_session(session)
    assert costs.check_limit(rows, limit=costs.decimal.Decimal(50)) == (
        "within the limit: spent $43.00 of $50.00",
        0,
    )


def test_when_spend_equals_limit_then_reached(session: pathlib.Path) -> None:
    rows = costs.total_session(session)
    assert costs.check_limit(rows, limit=costs.decimal.Decimal(43)) == (
        "limit reached: spent $43.00 of $43.00",
        1,
    )


@pytest.fixture
def mixed(tmp_path: pathlib.Path) -> pathlib.Path:
    main = tmp_path / "s3.jsonl"
    _write(
        main,
        [
            _response(name, model=name, output=0, stamp="2026-11-19T10:00:00Z")
            for name in ("claude-opus-5-5", "claude-opus-9")
        ],
    )
    return main


@pytest.mark.parametrize(
    ("model", "dollars"),
    argvalues=[
        pytest.param("claude-opus-5-6", "9.20", id="current"),
        pytest.param("claude-opus-4-8", "11.75", id="older, at its own rate"),
        pytest.param("claude-haiku-4-5-20251001", "2.35", id="with its date"),
        pytest.param("claude-haiku-5-5", "1.18", id="long prompt"),
        pytest.param("claude-opus-9", "", id="unknown, though its family is priced"),
        pytest.param("global.anthropic.claude-opus-5-6", "9.20", id="Bedrock"),
        pytest.param(
            "us.anthropic.claude-sonnet-4-5-20250929-v1:0",
            "7.05",
            id="Bedrock, with its date and version",
        ),
        pytest.param(
            "arn:aws:bedrock:us-east-2:1:inference-profile/us.anthropic.claude-opus-5-6",
            "9.20",
            id="Bedrock, by its address",
        ),
        pytest.param(
            "arn:aws:bedrock:us-east-2:1:application-inference-profile/ours",
            "",
            id="Bedrock, by an address that names no model",
        ),
        pytest.param("claude-haiku-4-5@20251001", "2.35", id="Google Cloud"),
    ],
)
def test_when_model_priced_then_only_its_own_rate_used(
    dollars: str, model: str, tmp_path: pathlib.Path
) -> None:
    main = tmp_path / "s4.jsonl"
    _write(main, [_response("r1", model=model, output=0, stamp="2026-11-19T10:00Z")])
    assert [row["dollars"] for row in costs.total_session(main)] == [dollars]


def test_when_model_has_no_price_then_limit_not_passed(mixed: pathlib.Path) -> None:
    rows = costs.total_session(mixed)
    assert costs.check_limit(rows, limit=costs.decimal.Decimal(50)) == (
        "unknown, not passed: spent $9.20 of $50.00, "
        "not counting claude-opus-9 (no list price)",
        3,
    )


def test_when_known_spend_passes_limit_then_reached_though_a_price_is_missing(
    mixed: pathlib.Path,
) -> None:
    _, code = costs.check_limit(
        costs.total_session(mixed), limit=costs.decimal.Decimal(9)
    )
    assert code == 1


@pytest.fixture
def projects(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> pathlib.Path:
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path))
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    monkeypatch.chdir(tmp_path)
    here = re.sub(r"[^A-Za-z0-9]", "-", str(pathlib.Path.cwd()))
    for folder, session in ((here, "newest-here"), ("-elsewhere", "running")):
        _write(
            tmp_path / "projects" / folder / f"{session}.jsonl",
            [
                _response(
                    "r1", model="claude-opus-5-5", output=0, stamp="2026-11-19T10:00Z"
                )
            ],
        )
    return tmp_path / "projects"


def _run(monkeypatch: pytest.MonkeyPatch, *arguments: str) -> int:
    monkeypatch.setattr(sys, "argv", ["costs.py", *arguments])
    with pytest.raises(SystemExit) as stopped:
        costs.main()
    assert isinstance(stopped.value.code, int)
    return stopped.value.code


@pytest.mark.usefixtures("projects")
def test_when_session_id_set_then_its_transcript_read_from_any_folder(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "running")
    assert _run(monkeypatch, "--limit", "50") == 0
    assert "running.jsonl" in capsys.readouterr().err


def test_when_only_its_own_folder_can_be_read_then_transcript_found(
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
    projects: pathlib.Path,
) -> None:
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "newest-here")
    projects.chmod(0o100)
    code = _run(monkeypatch, "--limit", "50")
    projects.chmod(0o700)
    assert (code, "newest-here.jsonl" in capsys.readouterr().err) == (0, True)


@pytest.mark.parametrize(
    "refused", argvalues=["", "*/newest-here.jsonl", "*/newest-here/subagents"]
)
def test_when_a_file_or_folder_cannot_be_read_then_spend_unknown(
    monkeypatch: pytest.MonkeyPatch, projects: pathlib.Path, refused: str
) -> None:
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "newest-here")
    own = next(projects.glob("*/newest-here.jsonl"))
    (own.with_suffix("") / "subagents").mkdir(parents=True)
    closed = next(projects.glob(refused)) if refused else projects
    closed.chmod(0o000)
    code = _run(monkeypatch, "--limit", "50")
    closed.chmod(0o700)
    assert code == 3


@pytest.mark.usefixtures("projects")
def test_when_session_id_unset_then_newest_for_directory_read(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    assert _run(monkeypatch, "--limit", "1") == 1
    assert "newest-here.jsonl" in capsys.readouterr().err


@pytest.mark.usefixtures("projects")
def test_when_session_id_has_no_transcript_then_other_session_never_read(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "gone")
    assert _run(monkeypatch, "--limit", "50") == 3
    assert "within the limit" not in capsys.readouterr().out


def test_when_named_transcript_missing_then_not_found_code(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    assert _run(monkeypatch, str(tmp_path / "none.jsonl"), "--limit", "50") == 3


def test_when_transcript_empty_then_limit_check_never_passes(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    _write(tmp_path / "empty.jsonl", [])
    assert _run(monkeypatch, str(tmp_path / "empty.jsonl"), "--limit", "50") == 3


def test_when_unknown_agent_selected_then_no_rows(session: pathlib.Path) -> None:
    assert costs.total_session(session, agent="missing") == []


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q", "-p", "no:cacheprovider"]))
