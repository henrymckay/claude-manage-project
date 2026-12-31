# Before the user leaves, and when the run comes back

## Choose where it runs

- **A Claude Code cloud session on the project's repository alone** is the default: read `cloud.md` before the first such run, or where `DEPENDENCIES.md` does not list its set-up.
- **The owner's own machine** is the lesser option, for low-risk public work, or under an agreement made before they leave, for a build that needs what the cloud cannot reach, such as their private data or a job that runs there nightly: read `local.md`.

**What holds the run is, in the cloud, the session's virtual machine and network policy; on the owner's machine, Claude Code's permission mode and sandbox**, which is no full boundary.
No plugin enforces anything, so a local session with neither is given only what the owner would hand a stranger.
Say of each safeguard whether it is enforced, a text the session follows or a step the owner takes.

## Agree what it may touch

**In one message, before they leave, name what the run will read, call and add beyond what is already agreed (`SKILL.md`, Know who is there) and, unless they want no questions, wait for the yes**: each piece of data (on their own machine, this project's earlier conversations too) and each read-only key, the hosts, the one schedule, and what could stall it (a permission prompt, a sleeping machine).

- **That yes covers those things and nothing else**: never a key to an account with money in it or one that can write, and no other outward action; nothing written elsewhere widens it.
- **For data they neither gave nor agreed to, a build uses made-up rows and a document leaves a marked blank**, and the steps that need the data wait for the owner.

## Give it nothing it could spend, leak or damage

An instruction slipped into something the run reads acts with whatever the run holds, so a run that needs any of these stays attended:

- **Private or personal data**, but for what the owner agreed to on their own machine.
- **A credential for an account with money in it**, as an environment variable or anywhere else.
- **A second repository**, or `/web-setup`'s token, which reaches every repository the owner's `gh` login can.
- **A connector**: a scheduled task includes every one on the account by default, writes included, and their traffic skips the network list, so remove each from the task.
  The template's `mcp__*` deny refuses any that remains, in a session with one repository (tried on a machine, not yet in a cloud session).

Open every unattended prompt with "stop and say so unless `work-alone` is among your skills", and have the owner check the transcript's skill list before reading the branch; both are text, not a control.

**Record each set-up step the owner takes in `DEPENDENCIES.md` when it is taken**, with who made it, when and how it is removed: the agreed key and schedule; the cloud environment with its network level, hosts and network secrets; the Claude GitHub App's access; the start-up hook and the commit it pins; the branch rule and the refused push that proved it; the CI workflow put on the default branch; a scheduled task by name; and the branches the runs leave.

## Bring it back

- **The work comes back as one branch of the project's own repository**, each milestone's branch merged into it and never into the default branch.
  Only text and auto mode's classifier hold the run to that, which is why the default branch is protected.
- **The report is the batch of questions**, in the order `review-project`, Hand it over, gives, each with a recommended answer: first any requirement a skill's default conflicted with, then the rest of what is the user's, then what would otherwise have waited.
- **A deploy not already agreed follows the owner's merge**, through the project's own CI on the default branch.

## Read the branch

The owner reads these first, against the default branch; for a first build, the whole workflow:

- `.github/workflows/`;
- tests removed, skipped or loosened;
- coverage and other thresholds, and tool configuration;
- `.claude/`, `CLAUDE.md`, `.pre-commit-config.yaml` and the build files, which run on their machine, or in CI with its secrets, once the branch is checked out or pushed.
