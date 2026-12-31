# Set an agent's model and effort

Which setting wins over which, and how the sliders save a level, move with each release: code.claude.com/docs/en/sub-agents.md and model-config.md say.
The traps:

- **The Agent tool sets an effort only when the user, a `CLAUDE.md` or a skill asks**, so the step that starts a judge asks for it, in the call.
  `$CLAUDE_EFFORT`, in Bash, shows the session's own: ask for more than that, never less.
- **Pass an effort whenever you pass another model**: the session's level carries over only to its own model, and on another an agent starts at that model's default.
- **The session cannot change its own model**, and its effort moves only through a skill that sets one.
- **A skill that names an effort moves the agent that loads it, whatever the call asked**: a review started high ran mostly at a lower level that way (2.1.325), so look at what a judge really ran on (`costs.md`, the `effort` column).
- **An agent may be unable to start agents of its own**: look whether it has the Agent tool.
- **A headless run drops background work some minutes after its last turn.**
  `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` waits without limit, and `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` keeps agents in the foreground but takes background commands away too: backstops, not substitutes for waiting.
