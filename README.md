# 🧭 claude-manage-project

A [Claude Code](https://code.claude.com/docs) plugin that takes a job, code or not, from a loose conversation to finished work with proof that it is right.

## 📦 What it holds

- **Skills for the life of a project:**
  - [`plan-project`](plugins/manage-project/skills/plan-project) sizes a job and distils one `PLAN.md`, with one batch of questions and a fresh agent's challenge.
  - [`build-project`](plugins/manage-project/skills/build-project) builds it milestone by milestone behind a gate that runs the product.
  - [`review-project`](plugins/manage-project/skills/review-project) has an agent that did not make the work check it, then fixes what it finds.
  - [`retire-project`](plugins/manage-project/skills/retire-project) tears a project down from its records, confirming each removal.
- **Skills used throughout:**
  - [`choose-model`](plugins/manage-project/skills/choose-model) decides who does the work, on which model, within a cost limit.
  - [`make-decisions`](plugins/manage-project/skills/make-decisions) settles an open question from the nearest precedent.
  - [`secure-project`](plugins/manage-project/skills/secure-project) keeps private data and credentials where their class allows.
  - [`use-git`](plugins/manage-project/skills/use-git) sets branching and [Conventional Commits](https://www.conventionalcommits.org).
  - [`write-markdown`](plugins/manage-project/skills/write-markdown) writes Markdown for humans and for models.
- **Agents that work apart from the session:**
  - [`plan-checker`](plugins/manage-project/agents/plan-checker.md) challenges a plan.
  - [`builder`](plugins/manage-project/agents/builder.md) builds one milestone.
  - [`evaluator`](plugins/manage-project/agents/evaluator.md) uses a page as its reader would.
  - [`reviewer`](plugins/manage-project/agents/reviewer.md) reads finished work.

Each skill's `MAP.md` says in a line what every section gets Claude to do.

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
4. After the merge, put the new commit in `manage-project`'s entry in the [marketplace list](https://github.com/henrymckay/claude/blob/main/.claude-plugin/marketplace.json).
   The list pins it, so nothing reaches an install unreviewed.

```bash
cd plugins/manage-project
claude plugin validate --strict .
uv run --script skills/choose-model/scripts/test_costs.py
claude plugin eval . --ablation none --no-publish --trust-plugin --scaffold --allow-tools Write Edit Bash
```

`hooks/shared.md` and `hooks/session-start.sh` are copies.
Their master is in `claude`, under `plugins/write-code/hooks`, and a [check](.github/workflows/check.yml) fails when they differ.

## 🗂️ Records

- **[`DEPENDENCIES.md`](DEPENDENCIES.md)** lists what it needs.
- **[`costs.csv`](costs.csv)** and **[`verification.csv`](verification.csv)** hold what each round cost and proved.
- **The requirements and decisions** are in `claude`'s [`PLAN.md`](https://github.com/henrymckay/claude/blob/main/PLAN.md) until this repository has its own.
- **History before 2026-12-31** is in `claude`, up to commit [`75c7c62`](https://github.com/henrymckay/claude/commit/75c7c62).
  An issue number in a record from before then is one of `claude`'s.
