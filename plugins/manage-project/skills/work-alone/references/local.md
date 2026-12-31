# Run on the owner's machine with nobody present

Only for what `leave.md` allows there, with Claude Code's own controls and no code of ours.

1. **Make one settings file** from `assets/local-run.json`, with `secure-project`'s permission rules (its `assets/settings.json`) merged in.
   The project's own settings cannot loosen sandbox keys given this way.
2. **Fill in or delete each placeholder**, and add nothing else: under `allowRead` the project, the agreed data, the toolchain the build uses, each plugin's folder and this project's own transcripts, which the check on spend reads (`choose-model`'s `references/costs.md`); under `allowedDomains` the agreed hosts.
   A cache the toolchain writes to goes inside the project (`UV_CACHE_DIR` for `uv`), since nothing outside it can be written.
3. **Start it from the project's folder**, with a tool list the build needs and a budget and turn limit that leave headroom:

```bash
claude -p "<prompt>" --settings <file> --setting-sources project,local --plugin-dir <plugin's folder> --strict-mcp-config --permission-mode dontAsk --permission-prompts none --allowedTools <tools> --max-budget-usd <usd> --max-turns <n>
```

`--setting-sources` leaves out the owner's own allow rules and hooks, and with them their plugins, hence a `--plugin-dir` for this one and for each other the build uses.

**What the file does**: turns the sandbox on, with no unsandboxed retry and no run without it; hides the home folder, but for what `allowRead` names, from sandboxed commands; refuses every connector and every host; and denies writes to other sessions' folders under `/private/tmp/claude-<uid>/`, those in its `s/` included, where an append once got through.
On Linux, which takes no wildcard there, name each folder.

**What it leaves open**:

- **`dontAsk` refuses only what would otherwise prompt**: reads in the working folder and read-only commands run unasked, as does whatever the project's own allow rules or a hook approve.
- **Claude's file tools, MCP servers and hooks run outside the sandbox.**
- **Every host you add is a way out**, and with none installs stop, so fill the cache first.

Before relying on it, try it with a made-up secret in another folder: a read by the Read tool and by a script, an append to another session's folder, a request to a host not listed and a push should each be refused.
