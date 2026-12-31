---
name: build-project
description: >-
  Building a planned project to the end: a thin real path first, checks written before the code, each milestone proved before its tick, calls written down as they are made, the records kept. Load it before the first line of a planned project's code, even one planned minutes ago in this session, and before carrying on with one in a new session or after a compaction — even if the user just says "build it", "go" or "carry on".
---

# Build the project

Builds a planned project from its `PLAN.md`, one milestone at a time.
`plan-project` owns the plan and how it may change, `work-alone` whether to stop or go on, `choose-model` who does the work, `use-git` the commits and `review-project` the finished build.
Without a `PLAN.md`, size the job first (`plan-project`, Size it): a sizeable one comes back here once its plan is written, and a small or middle one takes none of these steps.

## Know where it runs

Settle this first, since it decides what the build can reach and how the user sees the result:

- **On the user's machine** it reaches their files, keychain, browser and signed-in tools, so security matters most; they open a page at its local address.
- **In the cloud** (`$CLAUDE_CODE_REMOTE` is `true`) it has a fresh clone and a limited network, none of their files, keychain, memory or `~/.claude` but the skills and plugins on their claude.ai account (code.claude.com/docs/en/claude-code-on-the-web.md).
  Push each step that works to the session's branch, since the machine can be reclaimed.
  They cannot open its local address: show a screenshot or, once they agree to the deploy, the live page.
- **In chat or Cowork on claude.ai** there is no checkout unless a folder is shared, and only the plugins on the account: plan there, and build in Claude Code.

## Start a milestone

1. **Read** the plan's Brief and Open, the milestone's requirements and the sections they point at, and the last rows of `verification.csv`.
2. **Invoke each skill its files fall under**, with any its brief names; in a new session or after a compaction invoke them, and this one, again.
3. **Write its checks first, as failing tests**, one for each Verification line it covers, as `write-tests` says: one written after the code tends to assert what the code does, not what was asked.
4. **At the first milestone, give each house rule a tool can check to the project's own hooks or CI**, over a line somebody has to remember.

**Build only what its requirements need**, delight being one where the user asked for it: structure for a later milestone, or for anything in Not yet, waits, and a seam later work will need goes under Ideas.
**A concept the plan lacks is a gap to record under Open**, never a name to invent.

## Build it

- **Wire the real path first, however crude**, real input to real output, before refining any stage, since one polished alone can fail to meet the next.
- **Size every real run to the smallest sample that can show the property** (a few items, a short range).
- **Run full size once a milestone, after its other checks**, and again only when the stored result is shown to be wrong: a change made after a half-hour full run costs the half hour twice.
- **Once it works, make it elegant**: reread it as the next person to change it, take out what it turned out not to need, and say once what is said twice.
- **Then finish what the user opens first**, to the level of the best of its kind that the plan's Interface names.

## Write each call down

**A call is made by writing it down, in the plan or notes the work came from, before building on it or replying**, since the next session never reads this chat: a library picked, a schema shaped, an error policy chosen.
An existing project's own way of recording decisions, such as a decision log, takes each call in its own form.

- **State the rule, not the instance, with its source**, under Decisions: by precedent where one settled it, else *(proposed)*, so that the user tells derived from invented and overrides by number.
- **Applying a decision the plan already holds is a call too**, where somebody would dispute the case or it changes a result: that decision's own line gains the case and its treatment, marked applied with the date, and other cases stay out.
- **A signed plan takes new, precedent and applied calls alike**, and none of them joins or changes what was signed.
- **Ticking an item records no call**: before replying, find in the file each call the reply reports, and add any that is missing.
- **File skill feedback** for another project's decision used as precedent, giving its shape, never its data, and the skill to hold it, since `review-plugin` turns one that recurs into a default; and for two skills that settle a small point differently, once you have picked one and proposed it.

**A report, a milestone's or a review's, gives each proposed decision as a choice made, not a question**, and those settled by precedent as one line with their count and IDs, each citing its source in the plan; one that changes a result is named, not only counted.

## Prove it before the tick

**Tick a milestone only on evidence**, since a fault caught later is fixed through everything built on top.
It takes the proofs any work needs (`review-project`, Prove it) and these; in a plugin's repository `write-plugin` says what proves a skill.

- **Its done-when passes on real input**: run it and read the counts, not only the exit.
  Wrong: the suite is green, so M2 is ticked.
  Right: the suite is green, and the import command, run on a real file, gives the row count the plan expects.
- **Branch coverage meets both of `write-tests`' levels**: every core branch, and a floor that only rises.
- **You have read the diff, fixes included, against the plan**: names from its Terms, nothing beyond the milestone's requirements, no second copy of an existing helper, every decision honoured, one style throughout, the project's own where it had one.
  Names drift, and a long build loses an early limit or correction first: each one the user gave is written in the plan and holds in the diff.
- **The linter and the type checker are clean**, and the dependency audit where a lock file changed (`secure-project`, Review it).
- **Any performance requirement it covers is met**, on input of the size the plan's Inputs gives.
- **A page not yet finished** you have opened and used yourself.

**When a check fails**, see the fault happen, read the whole error, and test one possible cause at a time, the nearest assumption first; where it once worked, look for the change that broke it.
In place of a third fix, give a new agent, on the model and effort for a hard bug, the failure and what was tried, never a theory, and build on meanwhile with what does not depend on it.

The checks follow the risk: one may answer two questions, one that cannot fail here is skipped and named, and a risk this list misses earns one of its own.
What `review-project`, Finish a whole project, never skips is never skipped here.

## Review a milestone early

The one thorough review comes at the build's end.
A milestone gets a fresh `reviewer` on its diff and a security review of its own, both passed and their fixes looked at again before its tick, only where a fault in it would do harm before then:

- it moves money or holds a credential;
- it serves private or personal data, sends it off the machine, or reads content another person writes, which an app that keeps what its one user enters on that user's own machine does not;
- it changes what cannot be put back, such as stored data or something already live.

Decide which milestones these are from the plan, never the prompt; where the plan classes no data, class it first (`secure-project`, Classify the data).

## Keep the records

Three files at the project's root, named under the plan's title, hold what the plan does not:

- **`DEPENDENCIES.md`** — everything outside the code the project depends on, what each account costs to run, and how each thing is removed.
  Start it at the first milestone from the plan's Inputs and Runs on, and add each entry in the commit that first uses or creates the thing.
- **`costs.csv`** — what each stage of the build cost, a row per stage and model, committed by the session that started the stage's agents once they return (`choose-model`'s `references/costs.md`).
- **`verification.csv`** — what each check of a Verification line showed, pass or not, whether a milestone, a review or the acceptance run made it.

Read `references/records.md` before starting one or adding an entry.

- **Write each as the work happens, never at the end**: the plan and records change on the milestone's branch with what made them true, since a session after a break or a compaction resumes from them, not from the conversation.
- **At each milestone's end they say how things stand and what comes next**, so that nobody has to ask for either, or for a save before a compaction.
- **No fact sits in two records**; a summary across them is worked out when asked for, never kept.
- **Name, never value**: a credential goes in by its variable name and where it is kept, an account by provider and purpose, so that the record is safe in a public repository.

**Report each milestone**: what now works, a line for each decision proposed, idea noticed and assumption made, and the calls settled by precedent as a count.
File any skill gap it hit before ticking it, as the session's skill-feedback rule says (without `develop-plugin`, in the report), never in the project's plan.
