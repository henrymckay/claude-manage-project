# Read a plugin before proposing it

What plugins may do, and what each marketplace checks, is at code.claude.com/docs/en/plugins/security.md; what follows was read on 2026-12-30.

- **Who publishes it**: `claude plugin marketplace list` prints each marketplace's source.
  The official names (`claude-plugins-official`) are accepted only from `github.com/anthropics/`, the community names pin nearly every entry to a commit, and every other marketplace is third-party, whatever its name suggests.
  A listing is not a review: Anthropic's install warning says it does not verify what a plugin includes.
- **What it runs**: clone its source at the version the listing names, and read `hooks/hooks.json`, `.mcp.json`, any language-server configuration and every file in `bin/`.
  `claude --plugin-dir <clone> plugin details <name>` lists its parts without starting a session.
  A plugin of skills alone runs nothing; a hook, monitor or server runs in every session it is enabled in.
- **Its licence and upkeep**: the licence allows the use, and the source is maintained recently enough to follow the tool it covers.
- **Where it sends data**: a server or hook that calls an outside service is one in the class table, so a project holding private data names it in a signed decision or does without it.
- **What was installed**: record the version or commit.
  Official marketplaces update by themselves and the rest do not, so a vetted plugin can change on disk: a review reads the installed version again (`claude plugin list`).
