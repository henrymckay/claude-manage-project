# Dependencies

## Accounts and services

- **This GitHub repository** — public, free; the source, the `skill-feedback` issues and the check on each push; removed by archiving it.
- **[`henrymckay/claude`](https://github.com/henrymckay/claude)** — the marketplace list this plugin is installed from, which pins it by commit; the master of `hooks/shared.md` and `hooks/session-start.sh`; the signed requirements and decisions, in its `PLAN.md`, until this repository has a plan.

No credential is held here.

## Tools

- **Claude Code** — the start-up hooks were last run on 2.1.358 (2026-12-31); `build-project`'s cloud start-up hook was last run in a cloud session on 2.1.330 (2026-11-22); `claude plugin validate --strict` and `claude plugin eval` come with it.
- **`uv`** — runs `costs.py` and its tests, on Python 3.12 or later; the tests pull `pytest`.
- **`playwright`** — `build-project`'s `shoot.py` pulls it through `uv` to screenshot a page, with its own browser or the Chrome that `CHROME` names.
- **`python3`** — reads the marketplace list in `build-project`'s cloud start-up hook, the cloud session's own.
- **`sh`** — runs `session-start.sh` and that hook.
- **GitHub Actions** — `actions/checkout` and `astral-sh/setup-uv`, each pinned by commit in `check.yml`.

## Plugins

- **`commit-commands`, `claude-security`, `session-report`** — Anthropic's official marketplace; optional, and each skill that names one works without it.

## Settings

- **`secure-project`'s permission rules and `build-project`'s `local-run.json`** — offered for a user to merge, the first into their user settings, the second into a file passed with `--settings` for a local run; removed by deleting the rules, or the file.

## Records

Rows in `costs.csv` and `verification.csv` up to 2026-12-31 are copies of rows in `claude`, where some cover other plugins too: never add the two files together.
