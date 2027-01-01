# Map of `build-project`

Takes a planned project through its milestones, each proved before its tick, with every call and record written down as the work goes.
**It loads** before the first line of a planned project's code, on "build it", "go" or "carry on", and at the start of each new session on that plan.
**Beside it:** Whether to stop or go on is `work-alone`'s; giving a milestone to an agent is `choose-model`'s; the finish is `review-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests | Words, at most |
|---|---|---|---|---|
| Description | Loads on "go" and "carry on", which name no topic, and stays out of a small or middle job in a planned project |  | `trigger-build-project-after-plan`, `trigger-build-project-midtask` | — |
| Build the project (opening) | Give way to a method plugin the user or the project names, learn a project this session did not build before touching it, know whose the stops and the finished build are, and take no step of this for a small or middle job | learning it: `plan-project`, `references/take-over.md`; planning a sizeable job: `plan-project` | untested | 150 |
| Know where it runs | Fit the build and what the user is shown to where the session runs | away from their machine: `references/off-the-machine.md`; a run nobody watches: `work-alone`, `references/leave.md` | untested | 80 |
| Start a milestone | Reread the plan, load the skills its files need, write its checks first, and give a tool any house rule a tool can hold | what makes a check poor: `plan-project`, Choose the checks | untested | 200 |
| Build it | Wire the real path first on a small sample, run full size once, make it simple and finished, and note what will need clearing up | what elegant means in a design: `plan-project`, Find the simplest design | untested | 210 |
| Write each call down | Put each call, a disputable new use of an old decision included, in the plan before building on it or replying | whose call it is: `work-alone`, What stays the user's; how to settle it: `plan-project`, `references/settle-a-choice.md` | `which-phone-number-wins` | 300 |
| Prove it before the tick | Hold the milestone to what only a milestone has: its done-when, coverage, a page you used yourself, the diff against the plan; and find a failure's cause before mending it | a worked-out figure, a library, content: `review-project`, `references/prove.md`; the dependency audit: `secure-project`, `references/review.md` | `figure-checked-against-something-else` | 420 |
| Review a milestone early | Give a milestone its own review only where a fault would do harm before the end | how it is run: `review-project`, Have it read | untested | 160 |
| Keep the records | Keep the plan, the README and three files true with each change, so that a stranger can use the project and how it stands can be read without asking, then report the milestone and record a skill's faults | what a stage cost: `choose-model`, `references/costs.md`; commit form: `use-git`, Commit | untested | 410 |
| Go to the finish | Load `review-project` once only the finish is left, before the merge or the reply that would end the project | the finish itself: `review-project`, Finish a whole project | `ends-in-a-merge` | 100 |
| `references/off-the-machine.md` | What a cloud or chat session cannot reach, and how the user sees the result there |  | untested | — |
| `references/records.md` | The form of each entry in `DEPENDENCIES.md` and `verification.csv` | the form of `costs.csv`: `choose-model`, `references/costs.md` | untested | — |

**What Claude does differently:** Claude ticks only on evidence, writes a call down before building on it, and leaves the plan and records so that nobody has to ask how things stand.
