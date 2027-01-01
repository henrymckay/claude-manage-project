"""Play the loading cases with several plugins on, as their user has them: the test tool loads one plugin only.

python3 together.py <new folder> <rules> <plugin folder>...    CASE=<glob> and JOBS=<n> narrow a round

A `loads` case is stopped as soon as its skill is called, since that is all it asks. A `stays-out` case is played
to its end, and only its marks on which tool was used are read. The folder keeps each run's record.
"""

import concurrent.futures
import fnmatch
import json
import os
import pathlib
import re
import subprocess
import sys
import typing
import uuid

HERE = pathlib.Path(__file__).resolve().parent
MODEL = "claude-opus-5-6"
SETTINGS = {"sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True, "allowUnsandboxedCommands": False}}


def head(path: pathlib.Path, *, key: str) -> str:
    """Return the value of one key of a file's opening lines, or an empty string."""
    found = re.search(rf"^{key}:\s*(.+)$", path.read_text().split("\n---\n")[0], re.MULTILINE)
    return found[1].strip().strip("'") if found else ""


def calls(line: str) -> typing.Iterator[tuple[str, str]]:
    """Yield the name and the input of each tool the main session called in one line of a record."""
    entry = json.loads(line)
    if entry.get("type") != "assistant" or entry.get("parent_tool_use_id"):
        return
    for block in entry["message"]["content"]:
        if block["type"] == "tool_use":
            yield block["name"], json.dumps(block["input"])


def play(case: pathlib.Path, *, out: pathlib.Path, rules: str, plugins: list[str]) -> tuple[str, str, float]:
    """Play one case once and return its name, what failed and what it cost."""
    prompt, work = case / "prompt.md", out / case.name / "work"
    work.mkdir(parents=True)
    if (case / "scaffold.sh").exists():
        subprocess.run(["bash", str(case / "scaffold.sh")], cwd=work, check=True, capture_output=True)
    loads = "stays-out" not in head(prompt, key="tags")
    marks = [
        (g.stem, head(g, key="tool"), head(g, key="input_match"))
        for g in sorted((case / "graders").glob("*.md"))
        if head(g, key="type") == "tool_used"
    ]
    command = [
        "claude", "-p", prompt.read_text().split("\n---\n", 1)[1].strip(), "--model", MODEL, "--effort", "medium",
        "--setting-sources", "project,local", "--strict-mcp-config", "--settings", json.dumps(SETTINGS),
        "--append-system-prompt", rules, "--max-turns", head(prompt, key="max_turns") or "15", "--max-budget-usd", "2",
        "--allowedTools", *re.findall(r"\w+", head(prompt, key="allowed_tools")), "--output-format", "stream-json", "--verbose",
    ]
    if refused := re.findall(r"\w+", head(prompt, key="disallowed_tools")):
        command += ["--disallowedTools", *refused]
    command += [part for plugin in plugins for part in ("--plugin-dir", plugin)]
    if (case / "talk.jsonl").exists():
        talk, session = (case / "talk.jsonl").read_text(), str(uuid.uuid4())
        old = json.loads(talk.splitlines()[0])["sessionId"]
        record = out / case.name / f"{session}.jsonl"
        record.write_text(talk.replace(old, session))
        command += ["--resume", str(record)]
    else:
        command += ["--no-session-persistence"]
    env = os.environ | {"CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "ENABLE_CLAUDEAI_MCP_SERVERS": "false"}
    used, cost, loaded = [], 0.0, 0
    with (out / case.name / "trace.jsonl").open("w") as kept, subprocess.Popen(
        command, cwd=work, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
    ) as run:
        for line in run.stdout or ():
            kept.write(line)
            if not line.startswith("{"):
                continue
            entry = json.loads(line)
            loaded = len(entry.get("plugins", ())) if entry.get("subtype") == "init" else loaded
            cost = entry.get("total_cost_usd", cost)
            used += calls(line)
            if loads and all(any(n == tool and re.search(match, given) for n, given in used) for _, tool, match in marks):
                run.terminate()
                break
    hit = {name: any(n == tool and re.search(match or "", given) for n, given in used) for name, tool, match in marks}
    failed = [name for name, was in hit.items() if was != loads] + ([] if loaded >= len(plugins) else [f"only {loaded} plugins loaded"])
    skills = [json.loads(given).get("skill", "") for n, given in used if n == "Skill"]
    return case.name, f"{'FAIL ' + ', '.join(failed) if failed else 'pass'}  loaded: {', '.join(skills) or 'nothing'}", cost


def main() -> None:
    """Play every loading case and print one line for each."""
    out, rules, plugins = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).read_text(), [str(pathlib.Path(p).resolve()) for p in sys.argv[3:]]
    out.mkdir()
    cases = [p.parent for p in sorted(HERE.glob("*/prompt.md")) if "trigger" in head(p, key="tags") and fnmatch.fnmatch(p.parent.name, os.environ.get("CASE", "*"))]
    with concurrent.futures.ThreadPoolExecutor(int(os.environ.get("JOBS", "4"))) as pool:
        for name, said, cost in pool.map(lambda case: play(case, out=out, rules=rules, plugins=plugins), cases):
            print(f"{name:46} {said}  ${cost:.2f}", flush=True)


if __name__ == "__main__":
    main()
