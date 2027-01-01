# Map of manage-project

What Claude uses whenever it starts a project or works on one, from a loose request to a proved and tidy end.
Its skills are parted by the moment each has to load: planning, building, finishing, looking after, and five moments that come at any stage.
A small or middle job needs no skill, since the start-up text holds its whole method.

Cases in `evals/` that try the injected text, which no skill's map names: Before starting, `stays-out-of-an-okay`; Size the job, `shape-the-table-for-the-next-case` and `another-branch-of-the-shop`; after a compaction, `labels-for-the-plant-sale` and `two-hundred-programmes`, the second with `scripts/said.py`; Before handing over, `settled-already-and-nobody-to-ask`.
Every skill's loading at once is tried by `evals/together.py`.

| Part | What it gets Claude to do | Loads or fires | Not here, but in | Words, at most |
|---|---|---|---|---|
| `skills/plan-project` | Turns a sizeable request into the few things wanted, the simplest design and one `PLAN.md` | Before the first file of sizeable work, or a change to its plan | Its own map | — |
| `skills/build-project` | Takes a plan through its milestones, each proved before its tick | Before a planned project's first line of code, and on carrying on | Its own map | — |
| `skills/review-project` | Finishes a project by proof, one fresh read and a clear-up, or reviews one | Before the merge, install, release or report that ends one, and for any review | Its own map | — |
| `skills/maintain-project` | Looks after what is live until it is taken down | Before something is called live or removed, and when it fails | Its own map | — |
| `skills/choose-model` | Decides who does a piece of work, on which model and effort, and holds a cost limit | Before work goes to another agent, an estimate or a limit | Its own map | — |
| `skills/secure-project` | Keeps data, credentials and money safe | Before the first step toward an account, a secret, private data leaving or others' text | Its own map | — |
| `skills/use-git` | Keeps a history somebody can read and undo | Before the first `git` command that writes, a merge included | Its own map | — |
| `skills/work-alone` | Goes on without the user, and keeps what is theirs to decide for them | When they leave, before asking or stopping mid-build, and for unwatched runs | Its own map | — |
| `skills/write-markdown` | Writes a document for the person or the model that will read it | Before a document people read, `CLAUDE.md` or a prompt | Its own map | — |
| `agents/plan-checker.md` | Challenges a plan against the user's own words, and changes nothing | Before a sizeable plan is shown or built on | When it is due: `plan-project`, Have it challenged | — |
| `agents/builder.md` | Builds one milestone and returns it unticked | Where `choose-model` says a hand-over pays | How a milestone is built: `build-project` | — |
| `agents/evaluator.md` | Uses a finished screen as its user would, and scores it | Before a screen is called done | How it takes and judges a screen: `review-project`'s `references/evaluate.md` | — |
| `agents/reviewer.md` | Reads other finished work cold for faults | Before it is relied on, sent or called done | A whole project's list: `review-project`'s `references/check-a-project.md` | — |
| `hooks/context.md` | Takes skills as an addition to its own judgement, and holds what every job needs before a skill could load | At each start, after a compaction, and in each subagent but `Explore`, `Plan` and a fork | — | 690 |
| `hooks/context.md`, Using any skill | Loads each skill at its moment, and knows what may override one | The same | What a compaction gives back: `hooks/after-compact.md` | 180 |
| `hooks/context.md`, Before starting | Starts only what was asked, and looks first at what already does it | The same | How a sizeable job does both: `plan-project` | 50 |
| `hooks/context.md`, Size the job | Holds the whole method of a small and a middle job, and knows a sizeable one | The same | A borderline case: `plan-project`, Size it | 230 |
| `hooks/context.md`, Before handing over | Checks the work, writes its choices down, gets one reader and puts the user's decisions first | The same | A whole project's end: `review-project` | 135 |
| `hooks/context.md`, Always | Leaves to the user what is theirs, and keeps private data on the machine | The same | The closed list: `work-alone`, What stays the user's | 60 |
| `hooks/hooks.json`, `SessionStart`, `hooks/session-start.sh` | Gets `hooks/context.md` to the session | At each start and after a compaction | — | 690 |
| `hooks/after-compact.md` | Puts the aim before the next step, holds the summary against the plan, and has the next skill looked for | After a compaction | The user's own words: `scripts/said.py` | 140 |
| `hooks/where-it-stands.sh` | Shows where the plan the session works from stands, and names its other plans | At each start and after a compaction | Which plan that is: `hooks/find-plan.sh` | 190 with `hooks/after-compact.md`, its quotes apart |
| `hooks/find-plan.sh`, `hooks/changed_plans.py` | Finds the plan of the session's folder where the session changed it, else the one it last changed, by a tool or the shell, else the folder's; the folder's goes first too where the last one changed went with its worktree; and says what ties each to the session | Run by the hooks that speak of a plan | — | — |
| `hooks/hooks.json`, `SubagentStart`, `hooks/asked-for.sh` | Gets `hooks/context.md` to a subagent, and tells a checking agent where the user's own words are | When a subagent starts | What those words are printed by: `scripts/said.py` | 690, and 70 for a checking agent |
| `hooks/hooks.json`, `PreCompact`, `hooks/compact.md` | Has the summary keep the aim, the limits, what is unrecorded and what is in flight | Before a compaction | — | 100 |
| `hooks/hooks.json`, `Stop`, `hooks/unreviewed.sh` | Says that a finished project shows no review | When Claude stops after the last tick, once a session | — | 90 |
| `scripts/said.py` | Prints what the user typed in a session, word for word | Run by a checking agent, or after a compaction | — | — |
| `hooks/test_hooks.py`, `scripts/test_said.py` | Pin what the hooks and that script must never get wrong | Run by the repository's check, and before a merge | — | — |
