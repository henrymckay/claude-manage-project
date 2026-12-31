# Pick an agent

## The kinds

Take the lightest that fits; what there is today is at code.claude.com/docs/en/agents.md.

- **A preset agent's file carries the role's brief, tools and skills**; where it cannot be started, give a general agent that file's text.
- **`Explore` and `Plan` start without `CLAUDE.md`**, so they do not see the owner's instructions.
- **A fresh subagent with a brief, over a fork of a long session**, since a fork carries the whole conversation on every turn.
- **For one change across many files**, `/batch`; **for workers that must talk to each other**, agent teams (commands.md and agent-teams.md there).
- **A dynamic workflow** serves a job that outgrows a handful of agents, or findings that need cross-checking; try it on a small slice first, since one run can cost many sessions.

## A milestone's `builder`

A milestone goes to one only where a reason in `SKILL.md`, Do the work in the session, holds: side by side with others, or on a cheaper model.

1. **It** works from Start a milestone to Prove it before the tick, runs the suite, the done-when check and the dependency audit, commits, and returns the milestone unticked.
2. **The session that handed it over** checks the report against the repository, records included, and runs the other checks on its branch, since a builder running them all judges its own work.
3. **That session alone ticks it**, once every check passes.
   The one exception is a page that still fails after its last round: unless the failure breaks a requirement, it is listed for the user and the milestone ticked.
