---
name: build-project
description: >-
  Load before the first line of a planned project's code, even one planned minutes ago in this session, and before carrying on with one in a new session or after a compaction: "build it", "go", "carry on". Not for a small or middle job. A thin real path first, checks written before the code, each milestone proved before its tick, calls written down as they are made, the README and records kept, and the finish.
---

# Build the project

Builds a planned project from its `PLAN.md`, one milestone at a time, unless the user or the project names a method plugin, which then takes this skill's place.
**In a project this session did not build, read `plan-project`'s `references/take-over.md` before anything else**, "finish this" and "carry on" included: it says how deep to go, and what to do where there is no plan.
Whether to stop or go on is `work-alone`'s, and the finished build `review-project`'s.
Where no milestone covers a job, size it by the start-up list.
A sizeable one comes back here once `plan-project` has planned it; a small or middle one, in a planned project too, takes none of these steps, and its choices go in the plan as that list says.

## Know where it runs

Settle this first, since it decides what the build can reach and how the user sees the result:

- **On the user's machine** it reaches their files, keychain, browser and signed-in tools, so security matters most; they open a page at its local address.
- **In the cloud** (`$CLAUDE_CODE_REMOTE` is `true`), or in chat or Cowork on claude.ai, read `references/off-the-machine.md`.

## Start a milestone

1. **Read** the plan's Brief and Open, the milestone's requirements and the sections they point at, and the last rows of `verification.csv`.
2. **Invoke each skill its files fall under**, with any its brief names.
   In a new session do both steps again, this skill included, and after a compaction whatever it did not bring back.
3. **Write its checks first, as failing tests**, one for each Verification line it covers: one written after the code tends to assert what the code does, not what was asked.
   One that hands a person, a model or an agent a task never tells them what it looks for (`plan-project`, Choose the checks).
4. **At the first milestone, give each house rule a tool can check to the project's own hooks or CI**, over a line somebody has to remember.

**Build only what its requirements need**, delight being one where the user asked for it: structure for a later milestone, or for anything in Not yet, waits, and a seam later work will need goes under Ideas.
**A concept the plan lacks is a gap to record under Open**, never a name to invent.

## Build it

- **Wire the real path first, however crude**, real input to real output, before refining any stage, since one polished alone can fail to meet the next.
- **Size every real run to the smallest sample that can show the property** (a few items, a short range).
- **Run full size once a milestone, after its other checks**, and again only when the stored result is shown to be wrong: a change made after a half-hour full run costs the half hour twice.
- **Once it works, make it elegant**, since the first version that runs is a draft: reread it as the next person to change it, take out what it turned out not to need, and say once what is said twice.
- **Then finish what the user opens first**, to the level of the best of its kind that the plan's Interface names.
- **Keep throwaway files in the session's own temporary folder, and note anything made outside it as it is made** (a branch, a worktree, a process, a test table, an installed tool, a memory note), since clearing up works from that note.

## Write each call down

**A call is made by writing it down, in the plan or notes the work came from, before building on it or replying**, since the next session never reads this chat: a library picked, a schema shaped, an error policy chosen.
An existing project's own way of recording decisions, such as a decision log, takes each call in its own form.

- **Write it under Decisions as a rule for every such case, not only this one, with what settled it**: the earlier answer it follows, such as a signed decision or a skill's default, else *(proposed)*.
  The user then sees which calls were derived and which invented, and overrides either by its number.
- **Using a decision the plan already holds is a call too, where somebody could dispute the case or it changes a result**: add the case and how it was treated to that decision's own line, with the date.
  A case nobody would dispute is not added.
- **An assumption goes under Assumptions and an idea under Ideas**, as each comes up.
- **A signed plan takes new calls too**, but they stand as unsigned and change nothing that was signed.
- **Ticking an item records no call**: before replying, find in the file each call the reply reports, and add any that is missing.

**A report, a milestone's or a review's, gives each proposed decision as a choice made, not a question**, so that the user reads only the calls that need them.
Calls that an earlier answer settled share one line, their count and IDs, each with its source in the plan; one that changes a result is named, not only counted.

## Prove it before the tick

**Tick a milestone only on evidence, run or read this session**, since a fault caught later is fixed through everything built on top.
In a plugin's repository, what proves a skill is for an installed skill on making plugins to say.

- **Its done-when passes on real input**: run it and read the counts, not only the exit.
  Wrong: the suite is green, so M2 is ticked.
  Right: the suite is green, and the import command, run on a real file, gives the row count the plan expects.
- **What passed before still passes**, earlier milestones' tests included.
- **A figure worked out by a rule and acted on agrees with an outside source**, or a line says that none was reached: `review-project`'s `references/prove.md` says how, and what proves a library, content or what cannot be reached.
- **Branch coverage holds at both levels**: every core branch, and a floor for the whole that only rises.
- **You have read the diff, fixes included, against the plan**: names from its Terms, nothing beyond the milestone's requirements, no second copy of an existing helper, every decision honoured, one style throughout, the project's own where it had one.
  A long build loses an early limit or correction first: each one the user gave is in the plan and holds in the diff.
- **The linter and the type checker are clean**, and the dependency audit where a lock file changed (`secure-project`'s `references/review.md`).
- **Any performance requirement it covers is met**, on input of the size the plan's Inputs gives.
- **You have opened and used any page or screen it touches**; its `evaluator` comes at the build's end.

**When a check fails**, see the fault happen, read the whole error, and test one possible cause at a time, the nearest assumption first; where it once worked, look for the change that broke it.
In place of a third fix, give a new agent, on the model and effort for a hard bug, the failure and what was tried, never a theory, and build on meanwhile with what does not depend on it.

The checks follow the risk: one may answer two questions, one that cannot fail here is skipped and named, and a risk this list misses earns one of its own.
Never skipped are that outside source, or the line in its place, and a review the next section asks for.

## Review a milestone early

The one thorough review comes at the build's end (`review-project`, Have it read).
A milestone gets a fresh `reviewer` on its diff and a security review of its own (`secure-project`'s `references/review.md`), both passed before its tick, only where a fault in it would do harm before the build's end:

- it moves money or holds a credential;
- it serves private or personal data, sends it off the machine, or reads content another person writes (an app that keeps its one user's own entries on their machine does none of these);
- it changes what cannot be put back, such as stored data or something already live.

Decide which milestones these are from the plan, never the prompt; where the plan classes no data, class it first (`secure-project`, Classify the data).

## Keep the records

Four files at the project's root hold what the plan does not, the last three named under its title (in a project that is not the user's own, only if asked):

- **`README.md`** — what this is, who it is for, how to set it up and use it, and where the plan and the records are; why it is built this way and what comes next stay in the plan.
  Start it with the first version somebody can run, and change it in the commit that changes what its user does.
  One the project already has keeps its form.
- **`DEPENDENCIES.md`** — everything outside the code the project depends on, what each account costs to run, and how each thing is removed.
  Start it at the first milestone from the plan's Inputs and Runs on, and add each entry in the commit that first uses or creates the thing.
- **`costs.csv`** — what each stage of the build cost, a row per stage and model, committed by the session that started the stage's agents once they return (`choose-model`'s `references/costs.md`).
- **`verification.csv`** — what each check of a Verification line showed, pass or not, whether a milestone, a review or the acceptance run made it.

Read `references/records.md` before starting one or adding an entry.

- **Write each as the work happens, never at the end**: the plan and these files, on the milestone's branch, in the commit that made them true, since a later session resumes from them, not from the conversation.
- **At each milestone's end they say how things stand and what comes next**, so that nobody has to ask for either, or for a save before a compaction.

**Report each milestone**: what now works, a line for each idea and assumption it added to the plan, and its decisions as Write each call down says.
Once the first slice of several runs, say what to open and carry on without waiting: a wrong turn seen at the first milestone costs one milestone.

**Record each fault of a skill before the tick, never in the plan**, by the installed skill for that or, without one, in the report:

- a gap the milestone hit;
- two skills that settle a small point differently, once you have picked one and proposed it;
- another project's decision that settled a call here, by its shape, never its data, with the skill to hold it, since one that recurs becomes a default.

## Go to the finish

**With every milestone but the last ticked, load `review-project` before anything else**: before the merge, install or release that ends the project, and before a reply calls it merged, installed or done.
The last milestone is the finish, and has its own steps there; add it to a plan that lacks it.
What is skipped here stays undone, since nothing after it looks: the fresh review, the clear-up, the acceptance run, the open boxes.
