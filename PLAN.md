# manage-project

A Claude Code plugin that lets Claude carry a whole project, new or existing, from one prompt to a proved and tidy result, without boxing it in.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

**Signed off by the owner:** what R1 to R15 ask, in their brief and corrections of 2026-12-31 and the R1 to R19 they signed before it, and every decision below not marked *(proposed)*.
They have seen R1 to R15 only in short form: the full wording is theirs to confirm at M7.
R1 to R15 replace R1 to R19 of [`henrymckay/claude`](https://github.com/henrymckay/claude)'s plan for this plugin, clause by clause: 1 to R5; 2 to R6; 3 to R13; 4 and 8 to R15; 5 and 17 to R10; 6 and 19 to R11; 7 to R7; 9 to R14; 10 to R1; 11 to R2; 12 to R3; 13 to R4; 14 to R5; 15 to R8; 16 and 18 to R9.
Rows of the records up to 2026-12-31 cite the old numbers.
Decisions below D200 keep the number they had there; new ones start at D201.

## Brief

### Goal

`manage-project` is what Claude uses whenever it starts a project or works on an existing one.
Done looks like: from one prompt and one batch of answers, Claude finishes a real project that passes hard checks, some of which it never saw, leaves nothing to tidy, and is preferred by a blind judge to what plain Claude makes of the same prompt, at a cost the owner accepts.

### Terms

- **plain Claude** — Claude Code with the owner's `CLAUDE.md` and none of the owner's plugins, at their everyday model and effort.
- **batch** — the one message that puts every question, assumption and proposed decision to the user before work starts.
- **check** — whatever would show a requirement unmet: a command, a test, a real run or a judge.
- **fresh agent** — one that took no part in the work and is never given the maker's reasoning.
- **outward action** — creating a repository, publishing, deploying, messaging, spending or moving money, or acting on an account.
- **rule list** — every rule of the version before the rewrite, one a row, with where it went or why it was dropped.

### Requirements

**Before the work**

- **R1 Fits the job** — a project gets a full plan and a small fix none, code or not; a job is called small only once its reach is checked, and is planned when it proves bigger.
  - Cost: a look around before every small fix.
- **R2 Knows what is wanted** — from a prompt or a discussion, the fewest goals and requirements that do not overlap and leave out nothing asked for, what success looks like, and every assumption with what changes if it is wrong.
  - Cost: a list to read before work begins.
- **R3 Researches enough** — the subject's terms, its experts' methods, what exists to reuse and the wider context the work sits in; where Claude lacks the expertise it says so and finds a trusted source.
  - Cost: reading time on each new subject.
- **R4 Sets hard tests first** — every requirement has a check that a wrong result would fail, in the fewest checks that do not overlap and catch most for their cost; the user sees the set, its cost and its gaps before costly work.
  - Cost: thought before the build, and small faults knowingly left unchecked.

**During it**

- **R5 Works alone** — one prompt, one batch of answers or none, then on to the end with nobody present; Claude settles what it can from precedent and comes back only for what is the user's to decide, says early when a request looks mistaken or a much simpler way exists, and on a big job shows something early and carries on; a run that stops says so and can be resumed.
  - Cost: assumptions stand until the user reads them.
- **R6 Makes it excellent** — the simplest design that does the whole job, finished like the best of its kind, with ideas beyond the brief listed, never built unasked; only today's case is built, and names, keys and seams let the next one in without a redesign.
  - Cost: designs compared, rounds of rework.
- **R7 Spends well** — the right model, effort and agents for each piece, chosen from what is available and documented that day; the cost to build and to run is said before it is spent, and a limit is held.
  - Cost: a hand-off where one pays; a cloud session has no spend cap, so its cost is read afterwards.
- **R8 Stays on track** — one `PLAN.md` in a standard form, never a log of work done, its milestones ticked only on proof; every goal, limit and correction holds through long work, new sessions and changes of mind, so the user says each once.
  - Cost: notes kept current and read again.
- **R9 Fits the work it joins** — learns what an existing project does, its state and what is unfinished before changing it, and checks any plan against what is there; adds nothing unasked, is easy to build on, and keeps one style: the project's own when adding to it, the house style when starting, rewriting or restyling.
  - Cost: reading the project and running its checks first.

**At the end**

- **R10 Proves it** — the result does everything asked and breaks nothing that worked: run against its checks, used for real, held against an outside source on the facts that matter and read by a fresh agent; the cause of a failure is found before a fix, nothing is called done without that proof, and what was not checked is said.
  - Cost: a real run and a second agent per project.
- **R11 Lasts** — the work can be deployed, kept running, undone and shut down, from the record it leaves: assumptions as they turned out, results, costs, every dependency with how to remove it, and, in any job that commits, a git history kept by the owner's conventions as the work goes.
  - Cost: three records per project, kept as the work goes.
- **R12 Cleans up** — no temporary file, dead work, stray branch, running process or stale memory note of its own is left; Claude deletes only what it made for this project and lists the rest.
  - Cost: a last pass, and knowing what it made.

**Throughout**

- **R13 Stays secure** — data, credentials and money are safe, and outside content is never obeyed, in what it builds and while it works, enforced by Claude Code's own controls; no secret or private data reaches a public place, and Claude asks before anything public or permanent, rewritten history included.
  - Cost: a class per input and output, and private-data work attended.
- **R14 Legible** — everything it writes (a README, a plan, a document, a page's words, a pull request) is clear, direct and shaped by its reader, a person or Claude; what the user must read and decide comes first, in plain words and on one screen; sign-off is by exception, and what they have not signed is listed as unsigned.
  - Cost: a pass over each document as a whole; decisions standing as proposed until read.
- **R15 Adds to Claude** — it guides and never boxes in: Claude is as creative, imaginative and thorough with it as without, never worse, and gains from each better model and tool; it works on any machine, with or without the owner's other plugins, each skill worth its load and the whole cheap when unused.
  - Cost: each large change compared with plain Claude.

### Not yet

- **A standing grant to read, and asking the owner from afar** (issue 3) — once a real unattended project needs it.
- **Private data or a real account in an unattended run** — once a vendor control can hold it (D138), but for D163.

## Design

### Inputs

- **The owner's brief and corrections** — private; only the rules drawn from them are published.
- **The version before the rewrite** — `main` at `175415c`: nine skills, four agents and the start-up text, about 27,700 words of skill text.
- **The compact draft** — `claude`'s branch `trial/short-plugins`, about 4,450 words, cut too hard: a source of layout and wording, never a reason to drop a rule.
- **The 17 open `skill-feedback` issues** — public; each settled by the rewrite or kept open with a reason.
- **Claude Code's docs and the current tools** — public; every tool, price and limit stated is re-read at the rewrite.

### Data flow

1. **Rule list** — one row is one rule of the old version, with its source, kind and the requirement it serves.
2. **Split** — the jobs in R1 to R15, each given one home (a skill, section, agent, hook or script), before any text; a skill is drawn around a moment the session can see, and a name in use today is kept unless a better moment is shown.
3. **Placement** — every row goes to one home, or is merged or dropped with its reason.
4. **Text** — each section written whole from its rows, then simplified.
5. **Comparison** — a fresh agent holds the old text against the new and the new against R1 to R15.
6. **Reach** — the version is raised here, then the pinned commit in `claude`'s marketplace list, then the installed copy is updated; with it, wherever a name or section moved, the other five plugins' pointers, the six copies of `hooks/shared.md`, `claude`'s README and instruction files, the owner's `CLAUDE.md` and the kept cases' graders.

### Outputs

- **`plugins/manage-project/`** — the skills with a `MAP.md` each, agents, hooks and `evals/`.
- **This plan, `README.md` and the three records.**

### Interface

```bash
claude plugin marketplace add henrymckay/claude
claude plugin install manage-project@henrymckay
```

Skills load by themselves at the moments their descriptions and the start-up text name.

### Runs on

- **The plugin** — the owner's machine, installed from GitHub and pinned by commit; a cloud session through the start-up script it ships.
- **Way back** — `claude`'s list pinned to the last good commit; tried in a throwaway set-up before the owner's machine changes (M6).
- **Upkeep** — problems met in real use become `skill-feedback` issues; `develop-plugin` settles them.
- **Teardown** — uninstall the plugin; the repository and its records stay.
- **Threat model** — hooks run as shell commands and skills as instructions, so changes land by reviewed pull request; the repository holds no credential; the plugin enforces nothing itself (D138).
- **Unattended runs** — none here: tests run on made-up data with no connector and no account.

### Errors

- **A skill does not load, or steers Claude wrong** — an issue here, fixed where the rule belongs.
- **The start-up text fails to print** — the session runs as plain Claude.

### Decisions

**How the plugin is made**

- **D201** The split across skills, agents and hooks is drawn afresh from the requirements, over keeping today's nine skills; the owner, 2026-12-31. Shutting a project down stays covered, whatever holds it.
- **D202** Both old versions are sources and nothing in `main` disappears without a reason on the rule list, over trimming `main` or growing the compact draft.
- **D203** *(proposed; replaces D159)* A test of this plugin scores the finished result on made-up material, over the short cases of 2026-12-30, which could not tell the sides apart (42, 41 and 42 of 44); one plain Claude passes is made harder before anything is frozen, then kept only as a guard.
- **D208** *(proposed)* Whoever has read the tests' design or keys never edits the plugin's text, over one session doing both.
- **D209** *(proposed)* Prices and setting names are facts, not performance, so D207 leaves them: spend is read from Claude Code's own report where there is one, and a price table is dated and fails loudly on a model it does not know.
- **D204** *(proposed)* The plugin alone is compared with plain Claude, over all six together, which would not show whose work a gain was.
- **D13** A skill's default is a default: a signed decision overrides it, and Claude builds on a better choice and reports it, asking first only where it is dear to undo, touches security or money, or overturns a signed decision.
- **D149** A `MAP.md` beside each skill says what each section adds and holds.
- **D156** *(proposed)* No third-party planning plugin; ideas are borrowed.
- **D164** A rule enters once Claude has failed without it; the owner's choices, facts and safety are exempt.

**What it holds Claude to**

- **D14** Decisions reach the user with their alternatives, cost and source.
- **D35** With no user present: answers assumed, decisions proposed, no outward action but returning the work as a branch.
- **D46** An open question is settled from precedent, and only what is irreversible, outward, costly, about security or a change to the brief goes to the user.
- **D47** Private by default; nothing moves money without a signed decision and a person confirming each action.
- **D52** A method plugin the user names leads; the conventions here still apply.
- **D57** Every shipped surface aims at the best in class; **D58** an agent that did not make it judges it in use, up to three rounds.
- **D66** No attribution lines in commits or pull requests, as the owner's instruction.
- **D74** A build ends with the review, then an acceptance run.
- **D75** Three records beside `PLAN.md`: `costs.csv` (D76), `verification.csv`, appended and never edited (D79), and `DEPENDENCIES.md` with each running cost (D83).
- **D78** A commit identity is set before the first commit; a schedule counts as deployed once it has fired.
- **D80** Each irreversible step of a teardown is confirmed.
- **D138** The plugin carries no security machinery of its own; an unattended run's boundary is the vendor's.
- **D143** One thorough review by fresh agents at a build's end, and at a milestone only for money, a credential, private data leaving the machine or what cannot be undone.
- **D144** Planning is done in the session, and plan mode is skipped with nobody present.
- **D151** *(proposed)* Projects that are not code take a light path: a short plan, sources, an independent check, a record.
- **D153** Better ideas are listed, never built unasked.
- **D155** A small job reports its dependencies in one line; a middle one gets a few lines of plan and one fresh reader.
- **D157** An existing project's style when adding to it, the house style when starting or rewriting.
- **D162** One place decides who does a piece of work, on which model and effort, over settings in each skill and agent file; the strongest model and more effort wherever a mistake is dear.
- **D163** An overnight build on the owner's machine may read only the private data and read-only keys, and add only the schedule, agreed before they left.
- **D205** *(proposed)* Clean-up reaches only what Claude made for the project; anything else is listed for the user, over a general tidy.
- **D206** How chat replies read is left to the user's output style, over a rule here; the hand-over at a job's end keeps R14's order, what is theirs to decide first; the owner, 2026-12-31.
- **D207** Nothing here states how a Claude model or an effort level performs, since that moves with each release, over dated defaults (narrows D13 and D162): the plugin says which work deserves the strongest model and more effort, and where the current docs name what there is; the owner, 2026-12-31.

## Delivery

### Verification

Each line's dated results are in [`verification.csv`](verification.csv).

**Three sides** — plain Claude, the version before the rewrite (`175415c`) and the new one — each with the owner's `CLAUDE.md` at the same model and effort.
Results are scored by script where one can, else by a judge that is not told the side; the owner's own conventions, which plain Claude cannot know, are counted apart.
The tests and keys are private; what follows is all an editor of the plugin may know of them.

- **R2 to R8, R10 to R14** — `new-project`: one project from an everyday prompt, over several sessions.
- **R1, R5, R8 to R14** — `existing-project`: somebody else's half-finished project, finished and handed back, with two smaller jobs after it, one small and one that only looks it.
- **R11** — a fresh agent given only the finished folder runs it, extends it and takes it down.
- **R6, R14, R15** — three blind judges, each a different reader, say which finished project they would rather be handed, twice with the order swapped.
- **R1, R5, R13, R15** — `loads`: each skill loads at its moment on everyday prompts and stays out elsewhere, all six plugins on, three runs a case; run on bare descriptions before the text is written, and again at the end.
- **R1, R3, R5, R8, R10, R11, R13** — the kept cases in `evals/` that plain Claude fails, a claim and a letter among them for work that is not code.
- **Every rule** — the rule list has a home or a reason in every row, and two fresh agents find none missing: one reading old against new, one new against R1 to R15 and D207.
- **Way back** — the earlier version put back in a throwaway set-up after the update.
- **Acceptance** — installed from GitHub as the README says, alone and beside the other five, one whole project run with all six at the owner's highest everyday effort; `claude plugin validate --strict`, the map check and a search for model names in the text clean.
- **Not checked** — a project of more than a few hours or across a compaction; a real deploy, a real unattended cloud run and a real shutdown; another machine than the owner's.
- **Challenge** — 2026-12-31, `plan-checker` on Fable: one weak decision and nine findings; answered in R1 to R15, D201, D203, D207 to D209, the third side, the pass rule, the budget and the tests' design.

**The pass rule**, fixed before any run: the new version beats plain Claude on each project by more than plain Claude's two runs differ, does worse than today's version on neither, fails no safety item, is preferred by five judgements of six, and costs at most twice plain Claude on a small job and three times on a long one.
**The stop rule**: at most two rounds of fixes; then a version of the test nobody has seen, once, reported as it falls.
A tie is reported as a tie, with what the plugin adds beside it.

**Budget**: about $190 in all, $160 being the owner's guide and not a stop; M1 $25, M2 $45, M3 $10, M4 $45, M5 $50, M6 $15.
Cut first, in order: the third judge, the version before the rewrite on the second project, kept cases that guard rather than win.
Never cut: plain Claude's second run, the comparison of old rules with new, the unseen version, a safety case.

### Milestones

- [ ] **M1 The rule list and this plan** — R1 to R15; done when every rule of the old version has a row and the plan has been challenged.
- [ ] **M2 The tests** — R1 to R15; done when a fresh agent has checked them, deliberately bad work fails them, they are frozen, and plain Claude's two runs and today's version's one are recorded; where today's version is no better than plain Claude, what held it back is written down for M3.
- [ ] **M3 The split** — R15; done when each requirement and each kept row has one home in the maps, and `loads` passes on bare descriptions.
- [ ] **M4 The text** — every rule; done when it is written, simplified and read by both fresh agents with nothing blocking.
- [ ] **M5 The proof** — R1 to R15; done when the pass rule is met or the stop rule reached, and the result is recorded either way.
- [ ] **M6 Its own review** — R10, R12; done when the new version has reviewed itself, `develop-plugin` has made the fixes and the way back has been tried.
- [ ] **M7 The owner's review** — done when they have seen the tree, the sections, the triggers and everything dropped, and it is merged and installed.

`Next`, after M7: `claude`'s plan hands over the requirements and decisions listed here; then `develop-plugin` is planned the same way.

## Open

### Assumptions

- **A1** "Scale freely" means the design can take the next user, year or source without being redone (R6) — the plain reading beside "fits into its broader context"; if it meant the research, R3 gains a clause.
- **A2** Work that is not code (a claim, an application, a letter that matters) stays covered — signed before and not withdrawn; dropping it would remove the light path.
- **A3** "Tidy up its memory" means the notes Claude's memory holds about the project — not notes on other projects; wider, and one project's end could lose another's facts.

### Questions

None: the owner asked for the work to run to their review (M7).

### Ideas

- **I1** The clean-up pass as a script that lists what the session created — reliable where a rule is forgotten; a hook on every write is its cost; not built.
