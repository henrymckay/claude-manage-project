# Map of `build-project`

Takes a planned project through its milestones, each proved before its tick, with every call and record written down as the work goes.
**It loads** before the first line of a planned project's code, on "build it", "go" or "carry on", and at the start of each new session on that plan.
**Beside it:** Whether to stop or go on is `work-alone`'s; giving a milestone to an agent is `choose-model`'s; the final review, clearing up and the report are `review-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "go" and "carry on", which name no topic |  | untested |
| Build the project (opening) | Know what a build is made of and what the neighbours do | sizing a job with no plan: `plan-project`, Size it | untested |
| Know where it runs | Fit the build and what the user is shown to a local, cloud or chat session | setting up a run nobody watches: `work-alone`, `references/leave.md` | untested |
| Start a milestone | Reread the plan, load the skills its files need, write its checks first, and give a tool any house rule a tool can hold | how a test is written: `write-tests` | untested |
| Build it | Wire the real path first on a small sample, run full size once, then make it simple and finished | what elegant means in a design: `plan-project`, Find the simplest design | untested |
| Write each call down | Put each call, a new use of an old decision included, in the plan before building on it or replying | whose call it is: `work-alone`, What stays the user's; how to settle it: `plan-project`, `references/settle-a-choice.md` | untested |
| Prove it before the tick | Hold the milestone to what only a milestone has: its done-when, coverage, the diff against the plan; and find a failure's cause before mending it | the proofs any work needs: `review-project`, Prove it; the security part: `secure-project`, Review it | untested |
| Review a milestone early | Give a milestone its own review only where a fault would do harm before the end | how the review is run: `review-project`, Have it read | untested |
| Keep the records | Keep the plan and three files true with each change, so that how things stand and what comes next can be read without asking | what a stage cost: `choose-model`, `references/costs.md`; commit form: `use-git`, Commit | untested |
| `references/records.md` | The form of each entry in `DEPENDENCIES.md` and `verification.csv`, and how an older project gets its records | the form of `costs.csv`: `choose-model`, `references/costs.md` | untested |

**What Claude does differently:** Claude ticks only on evidence, writes a call down before building on it, and leaves the plan and records so that nobody has to ask how things stand.

Every row reads "untested" until whoever holds the tests fills in that column, since the one who wrote the text has not seen them.
