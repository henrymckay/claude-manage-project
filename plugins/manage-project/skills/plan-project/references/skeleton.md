# The skeleton of a PLAN.md

Every sizeable project's plan has all these headings in this order, with "None" under one that has nothing to say, so that a settled blank reads differently from a forgotten one.
A one-page plan its project has outgrown is rewritten in them, its records moved to the three files.
The Brief is the user's, the Design is Claude's answer to it, and Open holds what is still theirs to settle.

````markdown
# <Project>

<One sentence: what it does and for whom.>

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

## Brief

### Goal

<Its core in one sentence, then the problem, who has it, and what done looks like as something observable.>

**Who does what** — <the user, this session, another, an agent: only where more than one has a part.>

### Terms

- **<term>** — <its meaning; the code uses this name for it>.

### Requirements

- **R1 <name>** — <what it must do, in the user's words, or a constraint: where it runs, offline, reproducible, private, fast>.
  - Cost: <what it forces in the design, and what dropping it saves>.

### Not yet

- **<left out on purpose>** — <what would earn it>.

## Design

### Inputs

- **<input>** — <what it is and where from, its format, size and frequency, its credentials, how far it can be trusted, its class; "untrusted" where it may carry instructions>.

### Data flow

1. **<stage>** — <what one row is and its key, its layer, how it loads and how fresh it must be, the transform to the next stage, whether it does IO>.

### Outputs

- **<output>** — <where it goes, its format, its write rule (overwrite or append-only), who reads it, its class>.

| Column | Type | Meaning |
|---|---|---|
| <name> (key) | <type> | <meaning> |

### Interface

- **<command>** — `<a real invocation>`: <sample output, what goes to standard output and what to standard error, the exit codes, the schedule if it runs unattended>.
- **<screen>** — <the question it answers, what it shows from which output, how it refreshes, its design, the best of its kind that it is held to>.

| Method | Path and its query bounds | Returns |
|---|---|---|
| GET | <path> | <a table under Outputs> |

### Runs on

- **<artefact>** — <its host and tier, the limit that matters and the expected use of it, its expected cost a month ($0 inside the tier), how it is deployed from the repository, the date the tier was checked>.
- **Way back** — <for each artefact and each store: how it is put back, and the milestone that tries it once>.
- **Upkeep** — <for anything that keeps running: who is told when a run fails and how a fix reaches them, how often dependencies are updated, what starts each round (a scheduled task, a calendar entry, a reminder), and the dates to act on, such as a credential's rotation or a tier's limit>.
- **Teardown** — <what is kept when the project is retired (the plan, the records, which data is archived and where) and what is left standing>.
- **Threat model** — <only with a credential or data that is not public: each secret and class, each input that may carry instructions and what reads it, each outside call and served surface, what could reach or leak each, and the control that stops it>.
- **Unattended runs** — <a cloud session on this repository alone; the owner's machine, for low-risk public work or what they agreed before leaving; or "none: every run is attended". What the run is given beyond the code (a network level, a secret: none by default) and what is withheld>.

### Errors

- **<what goes wrong>** — <the program fails, skips or returns empty, and the message>.

### Decisions

- **D1 <the choice>** over <its alternatives> — <why, its cost, the source that settled it, the skill and section it overrides> *(proposed)*.

## Delivery

### Verification

- **R1, R2** — `<test or command>`: <the result expected, the bad version it was seen to fail on, its cost where it is not free>.
- **Way back** — <each artefact's last good version put back, each store restored from its backup, and what shows that each worked>.
- **Acceptance** — <what no single line shows: installed from a fresh clone as the README says, the suite at the agreed coverage levels, the real path run end to end on the finished project>.
- **Not checked** — <each failure these leave uncaught, and why that is accepted>.
- **Challenge** — <the date, what `plan-checker` found and the IDs that answer it, or why it was skipped>.

### Milestones

- [ ] **M1 <name>** — R1, R2; done when <a check>.
- [ ] **M<last> The finish** — done when it is reviewed, cleared up and accepted (`review-project`).

## Open

### Assumptions

- **A1 <assumed in place of an answer>** — <why it is the likely answer, its source, what changes if it is wrong>.

### Questions

- **Q1 <question>** — recommended: <answer>; blocks M2.

### Ideas

- **I1 <a better way nobody asked for>** — <the case for it, what it would cost>; not built.
````

**The start-up script reads this form**: the sentence under the title, which it gives as the aim, so any other line up there goes below it, the Who does what line, the headings Milestones, Questions and Assumptions, and each item's box or bold ID.

## Fill in the parts

**Write what is decided as fact**, since a "could" in the Design gets built as either.
Draft each part with the installed skill that covers it, where there is one, and point there rather than restate it:

- **Inputs and Outputs**: the class of each, and where it may go, from `secure-project`, loaded before the first of them where any data is not public.
- **Data flow**: its layers, the boundary where it does IO and its style; each table's grain, layer, load, freshness and contract, settled before a store is picked; and a query other projects read a table by.
- **Interface**: its entry point, its look, wording and bar, and any message to the user.

The rest:

- **Requirements of a project that makes or governs other things** (a generator, a template, a style guide, a library of instructions) stand in two groups, what each thing it makes is like and how the project itself works, since "each should be short" reads as a want about the project in hand.
  A project that is itself one of those things keeps the first group too, as separate work with its own check, never in one list of gaps with the rest.
  A rule the user gives while one thing is being made is asked about, or marked as an assumption, where it may hold for all.
- **The tables** are each for one kind: columns for a tabular output, in the order they are stored; routes for an HTTP API; screens for a dashboard or GUI.
- **Verification** checks an endpoint by a request and its expected body, a screen by the output it renders and that it renders it, and a performance requirement by a timed run on full-size input, within its budget.
- **M1 of a Python project** is the scaffold, logging and the first real path from input to output, however thin.
  **M2 of a job that runs unattended** makes it run and fail visibly with nobody watching (the schedule, the lock, the exit codes, a status command) before any screen, since a pipeline that stops silently leaves no data worth showing.
- **What starts each upkeep round** is listed in `DEPENDENCIES.md` too.
- **Runs on** names a host for every artefact that runs when the user is not at the shell, a `launchd` or `systemd` unit on their own machine included.
- **Way back** is settled before the first bad release or lost disk asks for it: the last good version of each artefact that is deployed or scheduled, on their own machine too, and, for each store whose data cannot be fetched again (private records, hand-entered data, history the source no longer serves), its backup and how long one is kept.
  Each is tried once, since a restore that works says nothing of a bad release.
- **A figure worked out by a rule** names, in its Verification line, the outside source it is held against, such as the publisher's worked example or table, and the case compared; how it came out goes in `verification.csv`.
- **A notification** is in a milestone only where a requirement asks for one.
- **The finish is always the last milestone**, named so, since the hooks look for it: what is left then shows at each start and after a compaction.
  Its box is ticked in the last commit before the merge or release that ends the project, so that the plan is true once merged.
  Where its done-when needs what only the merge allows, such as a deploy or an install, one closing commit ticks it on the default branch, or a closing pull request where that branch is protected.
- **Next**, a list under Milestones, holds what comes after them where work goes on: five to ten lines, in order, for a fresh session.
  Where work arrives continuously, as issues or feedback, the milestones cover only the planned work and Verification names where the rest is tracked.

**A project that is not a program turning inputs into outputs** keeps every heading and reads each by what it ships:

- **a library**: Interface is its public API, and Data flow traces its main call paths;
- **a content or configuration repository**: Inputs are what it is written from, Data flow is how a change travels to where it takes effect, Outputs are the files it ships, and Interface is how a person or tool invokes them.

## Write it for Claude

- **Cite by ID** in milestones, checks and plan-mode steps, so that each shows what it serves, and a requirement nothing cites is visibly unbuilt.
- **Use only the letters R, D, M, A, Q and I**, since every record cites by them; one component's requirements are grouped under a label, never given a letter of their own.
- **Use the Terms everywhere**, in one sense, in the plan and for each module, function, column and option in the code: a second name reads as a second thing.
- **Give each decision its rejected alternative and its source**: without the first it is reopened or quietly reversed, and without the second nobody can check it.
  One applied to a case gains the case on its own line (`build-project`, Write each call down): "**D10 Refunds count in the month paid** over the month sold — the ledger's own dates; part refunds too (applied, 2026-03-14)".
- **Keep only what changes the build**: a line no milestone or check would read differently without belongs in the README.
