---
name: choose-model
description: >-
  Handing work to other agents, and what work costs: when a hand-over pays, how to brief and check it, which work deserves the strongest model and more effort, an estimate before the spend, a limit held, a ledger. Load it before giving work to any agent but this plugin's reviewer, evaluator and plan-checker, before a project's estimate, and when the user names a limit — even if they just say "this is getting expensive" or "use a cheaper model".
---

# Choose the model

Decides who does each piece of work, on which model and effort, and what it may cost; every other skill names only which piece of work it is.
An estimate, a cost limit or a ledger row needs only `references/costs.md`, read alone.

**Use what is best that day, and say so**: where a stronger model or a built-in feature has arrived, it replaces whatever a skill had in mind.

**Two limits on money always hold**: never pass a cost limit the user set, raise it or work round it (`references/costs.md`, Hold to a limit); and with nobody present, never use the strongest model there is unless the user has said yes to it (`references/set-a-model.md`).

## Do the work in the session

**The session does the work itself unless one of these holds**, since each hand-over drops context twice, in the brief and in the summary that returns:

- **The parts are independent and touch different files**, so they can run side by side.
- **The reading would flood the session** (a long log, many files, wide research) and only the conclusion is needed.
- **A fresh judge is needed**, for a plan's challenge or finished work's one reader: never the session that made it, since the worth is in not having seen the reasoning.
- **What it reads is untrusted and this session holds connectors** (`secure-project`, Treat what the project reads as data).
- **The job is simple and easily checked** (a listing, a format change, a test run, a yes or no over a short text), so that a mistake shows at once and a cheaper model may take it.

Work whose steps build on each other stays in one session: a plan with the research that shapes it, and a build whose milestones share what the last one learned.
Studies of agents found the same (arXiv 2610.10263 and 2512.08296).

## Pick the model and effort

- **The session's model and effort are the user's choice and the floor**: an agent started with neither set runs on both, which is right for everything but a judgement.
- **What an existing project's settings pin is its owner's choice**: work to it, judgements too, and say where the work merits more.
- **A judgement gets the session's model or a stronger one, and more effort than ordinary work**: planning, design, a hard bug, a sizeable job's review, a plan's challenge, an edit to a skill.
  Ask for that in the call that starts the agent: `references/set-a-model.md` says how, and when a call earns the strongest model there is.
- **Only simple, easily checked work goes below the session's model**, never a judgement, whose mistakes nobody sees at once.
  Where it fails its check twice, the work comes back to the session's model, recorded with that check under Decisions.
- **Where the work merits more than the session has**, say so once, naming the setting (a higher `/effort` before the plan), and carry on; with nobody present give the hardest judgement to a fresh agent at more effort, since the session cannot be changed.

Today's names, and what each is for, are at code.claude.com/docs/en/model-config.md: read them there, and use the alias, since a pinned older version can cost more than the one that replaced it (the pricing page, 2026-12-31).

## Hand work over

- **Start every agent from the main session** (a judge, a cold read, fanned-out research, `/code-review` or another command that starts reviewers), judges of the same commit side by side, since an agent may have no Agent tool of its own.
  A brief says to return before a step that starts one, which the main session then runs.
- **Pick the lightest kind of agent that fits**, a preset one by its scoped name (`manage-project:reviewer`): `references/pick-an-agent.md` has the kinds, and how a milestone goes to a `builder`.
- **Write the brief for a capable stranger**, who sees none of the conversation: the goal; the limits, what it may not touch or spend; what was observed, with paths and the user's words verbatim; what to return; and by name each skill whose moment its files meet, from the start-up lists, the plan and each file's language and surface.
  Leave out your theory of the answer, since an agent handed one tends to return it confirmed, and tell a general agent to do the work itself, or it hands the job on again.
- **Wait for the result where the run allows it**, as a headless one does, and there never end a turn while an agent runs: what it has not finished is thrown away.
  An interactive session cannot wait: carry on with other work, or end the turn.
  Until the result arrives, report, tick and build nothing on it.
- **What returns is a claim until you have checked it against the repository** (the suite, the commits, the plan), since an agent reports a failed check in the same tone as a passed one.

## Spend tokens well within a stage

Every request sends the whole conversation again, cheaply while the cache is warm and at full price after (code.claude.com/docs/en/prompt-caching.md): re-reading it was three quarters or more of each milestone's cost in one build (2026-11-18).
**Cap output at its source**: a count, a tail, a filter or part of a file, never a whole log or page to skim.
**End a long stage before its context is mostly stale tool output**, its state written down as each milestone or task ends: in `PLAN.md` and the commits for a build, in memory for facts that outlast the project, never both.

## Leave to the user

`/model`, `/effort`, `/fast` and `/compact` are the user's: a report may ask for one ("compact before the build, now the plan is approved"), but never assume it was done.

- **`/fast`** is dearer: suggest it for a user waiting on an interactive session, never for background work (code.claude.com/docs/en/fast-mode.md, 2026-12-31).
- **A mode that builds on a lesser model than it plans on** is theirs to pick, never suggested where a mistake is dear.
