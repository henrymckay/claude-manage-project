"""Add to a chat record that ends in a compaction what a plugin's own hooks print after one, as Claude Code records it.

python3 after-compaction.py <record.jsonl> <plugin folder> <folder the session works in>
"""

import json
import os
import pathlib
import subprocess
import sys
import uuid

record, plugin, work = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
last = json.loads(record.read_text().splitlines()[-1])
asked = json.dumps({"hook_event_name": "SessionStart", "source": "compact", "session_id": last["sessionId"], "transcript_path": str(record), "cwd": work})
kept = {k: last[k] for k in ("isSidechain", "userType", "entrypoint", "cwd", "sessionId", "version", "timestamp")}
parent, lines = last["uuid"], []
for group in json.loads((plugin / "hooks/hooks.json").read_text())["hooks"].get("SessionStart", []):
    for hook in group["hooks"]:
        done = subprocess.run(["sh", "-c", hook["command"]], input=asked, capture_output=True, text=True, cwd=work, env=os.environ | {"CLAUDE_PLUGIN_ROOT": str(plugin)})
        if done.returncode or not done.stdout.strip():
            continue
        said = {"type": "hook_success", "hookName": "SessionStart:compact", "toolUseID": str(uuid.uuid4()), "hookEvent": "SessionStart", "content": done.stdout.strip(), "stdout": done.stdout, "stderr": "", "exitCode": 0, "command": hook["command"], "durationMs": 1}
        entry = kept | {"parentUuid": parent, "type": "attachment", "attachment": said, "uuid": str(uuid.uuid4())}
        parent = entry["uuid"]
        lines.append(json.dumps(entry, ensure_ascii=False) + "\n")
with record.open("a") as out:
    out.writelines(lines)
