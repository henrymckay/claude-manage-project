# What Claude Code's controls leave open

What each does today is in its docs, under code.claude.com/docs/en/: `permission-modes.md`, `permissions.md`, `sandboxing.md` and `settings.md`.
What follows is what they do not stop, read on 2026-12-31.

## Modes and rules

- **`auto`, the mode a session may start in, does not guarantee safety**, by its own docs.
- **`dontAsk` refuses whatever would otherwise prompt**, though an installed mod can still approve some; it is the mode for a local run nobody watches, where an ask rule becomes a refusal.
- **`bypassPermissions` asks about almost nothing**, though no mode approves a tool that an explicit ask rule matches.
- **A Bash rule that constrains arguments is fragile** (`*` matches spaces, and few wrappers are stripped), so it is never the only thing between a command and a secret.
- **Managed settings override every other level**, and only they can set `allowManagedPermissionRulesOnly`, `allowManagedHooksOnly` and `strictKnownMarketplaces`, so a project's own settings cannot loosen them (`managed-settings.md` there, which gives where the file goes).
  A cloud session reads none of a device's.

## The sandbox

**Only the sandbox, with its unsandboxed retry off and the secret's path under `sandbox.filesystem.denyRead`, keeps a script from a secret**: a deny rule stops Claude's file tools and the commands it recognises, not a one-liner that opens the file another way.

- **It is off by default**, and turned on with `/sandbox` or `sandbox.enabled`.
- **Claude's file tools, MCP servers and hooks run outside it.**
- **A refused command may be tried again outside it** unless `allowUnsandboxedCommands` is false.
- **Where the platform has none**, such as native Windows, commands run without it unless `failIfUnavailable` is true.
- **It reads most of the machine and inherits the environment**, exported secrets included, unless `sandbox.filesystem.denyRead` and `sandbox.credentials` narrow it.
  It hides the common credential folders, but not the keychain, the `npm`, GitHub CLI, Docker and Kubernetes credentials or a project's `.env`: name those, one by one on Linux, which takes no wildcard such as `//**/.env`.
- **Its temporary folder is the user's, not the session's** (`/tmp/claude-<uid>`), so a command in it can change a script another session will later run outside it, unless `sandbox.filesystem.denyWrite` names those folders.
- **Most of `.git` stays writable**, where a planted file can run a program outside the sandbox on the next git command, unless `denyWrite` names the folder, which also stops a sandboxed `git commit`.
- **"Bash sandboxing isn't a security boundary"**: whoever chooses the commands can get round it, so what must be contained runs in a container or a virtual machine.

## The settings template

`assets/settings.json` is a starting set of denies and asks, permission rules and nothing else.
**The owner merges it** into their user settings, or into the `--settings` file of a local run nobody watches, never into a project's settings, where its asks would stop a cloud run for an answer it cannot get.

It does not stop:

- a command that reads a file without naming it, which only the sandbox does;
- a shell write (`echo >`, `cp`) into a file whose edit it asks about;
- `git restore <path>`, which throws that file's changes away, since a pattern for it would also ask at each harmless `git restore --staged`; it asks where the command names `.`, `--`, a source or the working tree, and `SKILL.md`, Hold these in every session, covers the rest;
- a rebase or an amend, which reach nobody until the force-push it does ask about;
- an edit to a project's own `.claude/`, `CLAUDE.md` or `.pre-commit-config.yaml`, which the report names instead (`SKILL.md`, Hold these in every session);
- a git command written another way (`git -C . push`, `git -C . credential fill`, a push of `:branch`), since its patterns catch a slip and are no boundary;
- a connector's tool named otherwise, since they match case and spelling: list each tool a connector offers that acts, by its exact name.
