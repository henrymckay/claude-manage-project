# Dependencies

## Accounts and services

- **This GitHub repository** — public, free; the source, the `skill-feedback` issues and the check on each push; removed by archiving it.
- **[`henrymckay/claude`](https://github.com/henrymckay/claude)** — the marketplace list this plugin is installed from, which pins it by commit; the master of `hooks/shared.md` and `hooks/session-start.sh`; the decisions made before this repository had its own `PLAN.md`.

No credential is held here.

## Tools

- **Claude Code** — the hooks were last run on 2.1.358 (2026-12-31); `work-alone`'s cloud start-up hook was last run in a cloud session on 2.1.330 (2026-11-22); `claude plugin validate --strict` and `claude plugin eval` come with it.
  `said.py`, `costs.py` and the hooks read its session transcripts, whose form can change with a release.
- **`git`** — finds the top of the repository, where `where-it-stands.sh` and `unreviewed.sh` stop looking upward for the plan.
- **`playwright`** — `review-project`'s `shoot.py` pulls it through `uv` to screenshot a page, with its own browser or the Chrome that `CHROME` names.
- **`python3`** — runs `said.py`, on 3.9 or later, with nothing installed; reads the marketplace list in `work-alone`'s cloud start-up hook, there the cloud session's own.
- **`sh`** — runs the hooks, with the system's `awk`, `grep`, `od` and `sed`.
- **`uv`** — runs `costs.py` and the three test files, on Python 3.12 or later; the tests pull `pytest`.
- **GitHub Actions** — `actions/checkout` and `astral-sh/setup-uv`, each pinned by commit in `check.yml`.

## Plugins

- **`commit-commands`, `claude-security`, `session-report`** — Anthropic's official marketplace; optional, and each skill that names one works without it.

## Settings

- **`secure-project`'s permission rules and `work-alone`'s `local-run.json`** — offered for a user to merge, the first into their user settings, the second into a file passed with `--settings` for a local run; removed by deleting the rules, or the file.

- **`work-alone`'s project settings** — `assets/settings.json` and `assets/load-plugins.sh`, offered for a project whose cloud sessions nobody watches; removed by deleting both from the project's `.claude/`.

## Files it leaves

- **`~/.cache/claude-plugin-rules/`**, or the same folder under `$XDG_RUNTIME_DIR` — empty links that mark what a session has already been told; the start-up hook deletes those over seven days old, and removing the folder is safe.

## Records

Rows in `costs.csv` and `verification.csv` up to 2026-12-31 are copies of rows in `claude`, where some cover other plugins too: never add the two files together.
