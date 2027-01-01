# 🧭 claude-manage-project

A [Claude Code](https://code.claude.com/docs) plugin that takes a job, code or not, from a loose conversation to finished work with proof that it is right.

## 📦 What it holds

- **Skills for the life of a project:**
  - [`plan-project`](plugins/manage-project/skills/plan-project) sizes a job and distils one `PLAN.md`, with one batch of questions and a fresh agent's challenge.
  - [`build-project`](plugins/manage-project/skills/build-project) builds it milestone by milestone, each proved before its tick.
  - [`review-project`](plugins/manage-project/skills/review-project) finishes it, with proof, a fresh reader, nothing left lying about and a report that opens with what is left to decide.
  - [`maintain-project`](plugins/manage-project/skills/maintain-project) looks after what is live, until it is taken down with each removal confirmed.
- **Skills used throughout:**
  - [`choose-model`](plugins/manage-project/skills/choose-model) decides who does the work, on which model, within a cost limit.
  - [`secure-project`](plugins/manage-project/skills/secure-project) keeps private data, credentials and money safe.
  - [`use-git`](plugins/manage-project/skills/use-git) sets branching and [Conventional Commits](https://www.conventionalcommits.org), and clears up after each merge.
  - [`work-alone`](plugins/manage-project/skills/work-alone) carries on without the user, says what stays theirs to decide, and puts it to their phone where it can.
  - [`write-markdown`](plugins/manage-project/skills/write-markdown) writes a document for the person or the model that will read it.
- **Agents that work apart from the session:**
  - [`plan-checker`](plugins/manage-project/agents/plan-checker.md) challenges a plan.
  - [`builder`](plugins/manage-project/agents/builder.md) builds one milestone.
  - [`evaluator`](plugins/manage-project/agents/evaluator.md) uses a page or screen as the person it is for.
  - [`reviewer`](plugins/manage-project/agents/reviewer.md) reads finished work.
- **Hooks that print a reminder**; none blocks an action, asks for approval or changes a file:
  - [`where-it-stands.sh`](plugins/manage-project/hooks/where-it-stands.sh) shows, at each start, where the plan being worked on stands.
  - [`after_merge.py`](plugins/manage-project/hooks/after_merge.py) says, after a merge, what to clear up and whether the project still has its finish to come.
  - [`asked-for.sh`](plugins/manage-project/hooks/asked-for.sh) points a checking agent at the user's own words, read from this machine's record of the session.
  - [`unreviewed.sh`](plugins/manage-project/hooks/unreviewed.sh) says, once a session, that a finished project has had no review, which gives Claude one more turn.

A small job, a page or a tool for one person needs none of the skills: the [start-up text](plugins/manage-project/hooks/context.md) holds the whole method.
Where a page, a tool or a change in a few places is kept in use or passed on, the project's plan or a one-page `PLAN.md` says what it is for, each requirement with its check and what that showed, and what it depends on.
A small job, a letter or a repository somebody else owns gets no such plan.
A tool that others use gets a README too.

The [map](plugins/manage-project/MAP.md) says in a line what each part gets Claude to do, and each skill's own `MAP.md` what each section does and which test tries it, "untested" where none does.

## 🛠️ Install

It is listed in the [`claude`](https://github.com/henrymckay/claude) marketplace, beside plugins for coding and running a project, and works without them.

```bash
claude plugin marketplace add henrymckay/claude
claude plugin install manage-project@henrymckay
```

## 🔁 Change it

1. Work on a branch and try it with `claude --plugin-dir plugins/manage-project`.
2. Raise `version` in [`plugin.json`](plugins/manage-project/.claude-plugin/plugin.json), or installed copies never update.
3. Run the checks and the tests below.
4. Set no model and no effort in a skill or agent file, since even a high one lowers a session set above it.
   `choose-model` alone decides them, so that a stronger model means one edit.
5. After the merge, put the new commit in `manage-project`'s entry in the [marketplace list](https://github.com/henrymckay/claude/blob/main/.claude-plugin/marketplace.json).
   The list pins it, so nothing reaches an install unreviewed.

```bash
cd plugins/manage-project
claude plugin validate --strict .
uv run --script hooks/test_hooks.py
uv run --script scripts/test_said.py
uv run --script skills/choose-model/scripts/test_costs.py
claude plugin eval . --ablation none --no-publish --trust-plugin --scaffold --allow-tools Write Edit Bash
```

## 🗂️ Records

- **[`DEPENDENCIES.md`](DEPENDENCIES.md)** lists what it needs.
- **[`costs.csv`](costs.csv)** and **[`verification.csv`](verification.csv)** hold what each round cost and proved.
- **[`PLAN.md`](PLAN.md)** holds the requirements and decisions.
  Earlier decisions are in `claude`'s [`PLAN.md`](https://github.com/henrymckay/claude/blob/main/PLAN.md).
- **History before 2026-12-31** is in `claude`, up to commit [`75c7c62`](https://github.com/henrymckay/claude/commit/75c7c62).
  An issue number in a record from before then is one of `claude`'s.
