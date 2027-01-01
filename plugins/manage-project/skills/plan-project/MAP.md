# Map of `plan-project`

Turns a sizeable request into the few things that are wanted, the simplest design that gives them, the checks that prove them and one `PLAN.md`, with one batch of questions.
**It loads** before the first file of a project that will be deployed, scheduled or served, hold a credential or outgrow one page or tool; before a claim, a dispute, an application, an event or a letter hard to take back; and before any change to such a plan beyond ticks, noted choices and a middle job's lines.
**Beside it:** a small or middle job needs only the start-up list, which has the one-page `PLAN.md` of whatever is kept in use or passed on; building is `build-project`'s, going on once the answers are in is `work-alone`'s, and proving the result `review-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads before the first file of sizeable work, and stays out of a page or tool for one person |  | `trigger-plan-project`, `stays-out-of-a-page-for-one` |
| Plan the project (opening) | Know what this skill makes, and give way to a method plugin the user or the project names | building it: `build-project` | untested |
| Size it | Settle a borderline job by a search, go back to the start-up list where it proves small or middle, learn a project this session did not build, and start a sizeable job in plan mode | the one-page plan: `hooks/context.md` | untested |
| Learn the subject | Find the field's own terms, methods, sources, real input and wider setting, and say where Claude cannot check a rule | an outside skill or plugin: `references/find-a-plugin.md`; an existing project: `references/take-over.md` | untested |
| Settle what is wanted | Bring everything the user said down to the fewest wants that stand apart, and check it clause by clause against their own words | the form of a requirement: `references/skeleton.md` | untested |
| Find the simplest design | Try what exists before building something better, and keep only parts that something asked for would miss | where no earlier answer fits, and how general to build: `references/settle-a-choice.md` | untested |
| Choose the checks | Pick, before the build, the cheapest set that catches the failures that matter most, each shown to fail on bad work | running them: `review-project`, Prove it | untested |
| Have it challenged | Start `plan-checker` on a sizeable draft, scaled to what a wrong plan would cost, and answer each finding; what it asks is in its own file | when work that is not code earns it: `references/light-path.md` | `a-plan-that-does-not-suit-her` |
| Ask once | Say doubts first, then put everything in one batch, each question with a recommended answer | what is the user's to decide: `work-alone`, What stays the user's | untested |
| Write the plan | Put it in one `PLAN.md` whose headings the start-up script can read, hold the draft against itself, and hand it to the build | the headings: `references/skeleton.md`; the estimate: `choose-model`, `references/costs.md` | untested |
| Keep it current | Put every limit, correction and change of mind in the plan as it is said, and keep the plan short and true | a call made in the middle of a build: `build-project`, Write each call down | `keep-decision-numbers-when-replanning` |
| `references/ask-once.md` | What the one batch gives, the one offer of the safety settings included, and how the answers go into the plan | the estimate's form: `choose-model`, `references/costs.md`; the settings: `secure-project`, Use Claude Code's own controls | untested |
| `references/keep-current.md` | Add a requirement, cut a plan back or rewrite it whole, losing no ID or decision |  | `keep-decision-numbers-when-replanning` |
| `references/skeleton.md` | What goes under each heading of a sizeable project's `PLAN.md`, and which skill settles it; a heading changed there changes `hooks/where-it-stands.sh` and `hooks/unreviewed.sh` too | the three record files: `build-project`, Keep the records; the class of data that is not public: `secure-project`, Classify the data | `plan-says-the-way-back` |
| `references/take-over.md` | Whichever skill the work came in by, learn a project this session did not build, run its checks and see what was already broken before changing anything, recover a plan where it has none, and keep its style | the review of its state: `review-project`; its live side: `maintain-project` | untested |
| `references/settle-a-choice.md` | Decide by the reasons earlier picks share (one copy of each fact, a safe second run, a loud failure), and keep names, keys and seams open for the next case while building only today's |  | untested |
| `references/light-path.md` | The short plan, estimate, sources and checks for work that is not code, and each fact, amount or commitment Claude chose named in the reply | a fresh read before it is sent: `review-project`, Have it read | `check-a-claim-before-it-is-sent`, `mums-flood-claim` |
| `references/find-a-plugin.md` | Look for an outside skill where the project's field has none here, and propose it | whether it is safe: `secure-project`, Vet a plugin | untested |

**What Claude does differently:** Claude says the core in one sentence and looks for what already does it, holds the list of wants against the user's own words, asks once with a draft in hand, and has checks that can fail before it writes any code.
