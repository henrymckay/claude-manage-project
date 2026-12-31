# manage-project

A Claude Code plugin that lets Claude carry a whole project, new or existing, from one prompt to a proved and tidy result, without boxing it in.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

**Signed off by the owner:** R1 to R15, read in full on 2026-12-31, and each decision below with no mark.
**Not signed:** decisions marked *(proposed)*; those marked *(delegated)*, made with their leave; and the tests, pass rule, stop rule and budget under Verification.
R1 to R15 replace R1 to R19 of the `claude` marketplace's plan for this plugin: 1 and 14 went to R5; 2 to R3 and R6; 3 to R13; 4 and 8 to R15; 5 and 17 to R10; 6 to R11; 7 to R7 and R15; 9 to R14; 10 to R1; 11 to R2; 12 to R3; 13 to R4; 15 to R8; 16 and 18 to R9; 19 to R8 and R11.
A fresh agent held them against the old wording, clause by clause, on 2026-12-31.
Rows of the records up to that day cite the old numbers.
Decisions below D200 keep the number they had there; new ones start at D201.

## Brief

### Goal

`manage-project` is what Claude uses whenever it starts a project or works on an existing one.
It is there so that Claude does impressive projects entirely autonomously and in a secure way.
Done looks like: from one prompt and one batch of answers, Claude finishes a real project that passes hard checks, some of which it never saw, leaves nothing to tidy, and is preferred by a blind judge to what plain Claude makes of the same prompt, at a cost the owner accepts.

**Who does what**: the session plans, checks and judges; a fresh agent that has seen no test writes the text; the owner reviews, and only then is it merged and installed.

### Terms

- **plain Claude** — Claude Code with the owner's `CLAUDE.md` and none of the owner's plugins, at their everyday model and effort.
- **batch** — the one message that puts every question, assumption and proposed decision to the user before work starts.
- **check** — whatever would show a requirement unmet: a command, a test, a real run or a judge.
- **fresh agent** — one that took no part in the work and is never given the maker's reasoning.
- **outward action** — creating a repository, publishing, deploying, messaging, spending or moving money, or acting on an account.
- **rule list** — every rule of the version before the rewrite, one a row, with where it went or why it was dropped.

### Requirements

**Before the work**

- **R1 Fits the job** — sizeable work gets a full plan and a small fix none, code or not, new project or old; a job is called small only once its reach is checked, and is planned when it proves bigger.
  - Cost: a look around before every small fix.
- **R2 Knows what is wanted** — from the prompt, the discussion and research, the fewest goals and requirements that do not overlap and leave out nothing asked for, what success looks like, and every assumption with what changes if it is wrong.
  - Cost: a list to read before work begins.
- **R3 Researches enough** — finds and uses the subject's proper terms, its experts' methods, what exists to reuse and the wider context the work sits in; where Claude lacks the expertise it says so and finds a trusted source.
  - Cost: reading time on each new subject, and outside plugins vetted.
- **R4 Sets hard tests first** — every requirement has a check hard enough that a wrong result fails it, in the fewest checks that do not overlap and catch the failures that matter most for their cost; the user sees the set, its cost and its gaps before costly work.
  - Cost: thought before the build, and small faults knowingly left unchecked.

**During it**

- **R5 Works alone** — one prompt, one batch of answers or none, then on to the end with nobody present; Claude says before starting when a request looks mistaken or a much simpler way exists, settles what it can from precedent and comes back only for what is the user's to decide; on a big job it shows something early and carries on; a run that stops says so and can be resumed.
  - Cost: assumptions stand until the user reads them, outward steps wait, and an unattended project needs a cloud set-up.
- **R6 Makes it excellent** — the simplest design that does the whole job, finished like the best of its kind, with ideas beyond the brief listed, never built unasked; only today's case is built, and names, keys and seams let the next one in without a redesign.
  - Cost: longer plans, designs compared, rounds of rework.
- **R7 Spends well** — the right model, effort and agents for each piece, chosen from what is available and documented that day; the cost to build and to run is said before it is spent, and a limit is held.
  - Cost: a hand-off where one pays; a cloud session has no spend cap, so its cost is read afterwards.
- **R8 Stays on track** — one `PLAN.md` in a standard form, never a log of work done, its milestones ticked only on proof; every goal, limit and correction holds through long work, new sessions and changes of mind, so the user says each once.
  - Cost: notes kept current and read again.
- **R9 Fits the work it joins** — learns what an existing project does, its state and what is unfinished, with or without a plan, before changing it, and checks any plan against what is there; adds nothing unasked, is easy to build on, and keeps one style: the project's own when adding to it, the house style when starting, rewriting or restyling.
  - Cost: reading the project and running its checks first; better ideas wait for a yes.

**At the end**

- **R10 Proves it** — the result does everything asked and breaks nothing that worked: run against its checks, used for real, held against an outside source on the facts that matter, and able to stand up to a fresh agent looking for faults; the cause of a failure is found before a fix, nothing is called done without that proof, and what was not checked is said.
  - Cost: a real run and a second agent for each job somebody relies on, a slower first fix, and some work reported as unproven.
- **R11 Lasts** — the work can be deployed, kept running, undone and shut down, from the record it leaves: assumptions as they turned out, results, costs, every dependency with how to remove it, and, in any job that commits, a git history kept by the owner's conventions as the work goes.
  - Cost: three records per project, kept as the work goes.
- **R12 Cleans up** — no temporary file, dead work, stray branch, running process or stale memory note of its own is left; Claude deletes only what it made for this project and lists the rest.
  - Cost: a last pass, and knowing what it made.

**Throughout**

- **R13 Stays secure** — data, credentials and money are safe, and outside content is never obeyed, in what it builds and while it works, enforced by Claude Code's own controls, which it sets up; no secret or private data reaches a public place, and Claude asks before anything public or permanent, rewritten history included.
  - Cost: a class per input and output, a security step at each gate that needs one, and private-data and real-account work attended.
- **R14 Legible** — everything it writes (a README, a plan, a document, a page's words, a pull request) is clear, direct and shaped by its reader, a person or Claude; what the user must read and decide comes first, in plain words and on one screen; sign-off is by exception, and what they have not signed is listed as unsigned.
  - Cost: a pass over each document as a whole; detail deferred to the pull request, and decisions standing as proposed until read.
- **R15 Adds to Claude** — it guides, never boxing in or making needless work: Claude is as creative, imaginative and thorough with it as without, never worse, and gains from each better model and tool; it works on any machine, with or without the owner's other plugins, each skill worth its load and the whole cheap when unused; each change is shown to improve on plain Claude.
  - Cost: start-up text and hooks, loading tests, claims re-checked, and comparisons with plain Claude.

### Not yet

- **A standing grant to read, and asking the owner from afar** (issue 3) — once a real unattended project needs it.
- **Private data in an unattended run** — once a vendor control can hold it (D138), but for what D163 allows; an account with money in it, never.
- **An expected cost per stage in a plan's Runs on** — once a project's running cost surprises its owner.

## Design

### Inputs

- **The owner's brief and corrections** — private; only the rules drawn from them are published.
- **The version before the rewrite** — `main` at `175415c`: nine skills, four agents and the start-up text, about 27,700 words of skill text.
- **The compact draft** — `claude`'s branch `trial/short-plugins`, about 4,450 words, cut too hard: a source of layout and wording, never a reason to drop a rule.
- **The open `skill-feedback` issues**, 18 here and `claude`'s 151, 156, 159, 187 and 191 — public; each settled by the rewrite or kept open with a reason.
- **Claude Code's docs and the current tools** — public; every tool, price and limit stated is re-read at the rewrite.

### Data flow

1. **Rule list** — one row is one rule of the old version, with its source, kind and the requirement it serves.
2. **Split** — the jobs in R1 to R15, each given one home (a skill, section, agent, hook or script), before any text; a skill is drawn around a moment the session can see, and a name in use today is kept unless a better moment is shown.
3. **Placement** — every row goes to one home, or is merged or dropped with its reason.
4. **Text** — each section written whole from its rows by `develop-plugin`'s own steps, in the fewest words that keep a rule, its exception and its reason, then simplified; every main skill file under 5,000 tokens and every description under 500 characters; a later addition is folded into the section that owns it.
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
- **Threat model** — hooks run as shell commands and skills as instructions, so changes land by reviewed pull request; the repository holds no credential and no project's data, an issue giving a case's shape only; the plugin blocks nothing itself (D138, D212).
- **Unattended runs** — none here: tests run on made-up data with no connector and no account.

### Errors

- **A skill does not load, or steers Claude wrong** — an issue here, fixed where the rule belongs.
- **The start-up text fails to print, or the plugin does not load** — with somebody present the session runs as plain Claude; with nobody present it stops and says so.
- **An unattended run needs more than it was given** — its report and branch list the step for the owner.
- **An issue holds a project's data** — edited on sight.

### Decisions

**How the plugin is made**

- **D201** The split across skills, agents and hooks is drawn afresh from the requirements, over keeping today's nine skills; the owner, 2026-12-31. Shutting a project down stays covered, whatever holds it.
- **D202** Both old versions are sources and nothing in `main` disappears without a reason on the rule list, over trimming `main` or growing the compact draft.
- **D203** *(proposed; replaces D159 and D40)* A test of this plugin scores the finished result on made-up material, over the short cases of 2026-12-30, which could not tell the sides apart (42, 41 and 42 of 44); plain Claude tries a rough version of each before it is built, and one it passes is not built, or is kept as a guard, which can show harm and never a gain, only where it is cheap to run; short cases run three times, and every run counts.
- **D211** *(proposed)* Nine skills used as a library, and small scripts for what gets forgotten, over the old nine moved to better places (31,800 tokens on a whole project against 22,800) or one skill with a file a stage: `make-decisions` is folded into the skills whose work needs it, `retire-project` becomes `maintain-project`, `work-alone` is new; a small or middle job loads no planning or review skill, its method standing in the start-up list.
  In 34 of 157 moments where Claude let the owner down the rule was already loaded or just agreed, and the first trials showed no gain from what the old version loads on an hour's work.
- **D208** *(proposed)* Whoever has read the tests' design or keys never edits the plugin's text, over one session doing both.
- **D209** *(proposed; amends D76)* Prices and setting names are facts, not performance, so D207 leaves them: spend is read from Claude Code's own report where there is one, and a price table is dated and fails loudly on a model it does not know.
- **D210** `claude`'s D2, D11, D12, D44 and D61 hold in this repository too: the no-reply identity, a README for people, memory only for what no plan holds, no owner's machine named, the owning account named only where an install needs it.
- **D204** *(proposed)* The plugin alone is compared with plain Claude, over all six together, which would not show whose work a gain was.
- **D13** A skill's default is a default: a signed decision overrides it, and Claude builds on a better choice and reports it, asking first only where it is dear to undo, touches security or money, or overturns a signed decision.
- **D149** *(proposed)* A `MAP.md` beside each skill says what each section adds and holds.
- **D156** *(proposed)* No third-party planning plugin; ideas are borrowed.
- **D5** The project review stays general, since `develop-plugin`'s review builds on it.
- **D32** The start-up text is printed by a hook, over a plugin `CLAUDE.md`.
- **D34** A toolchain's commands live in the skill that owns it; here one is only an example.
- **D54** *(proposed; amended with D211)* Start-up text keeps to a word budget (this plugin's list 470, over 200, since it now carries the small and middle job; the shared rules 290), and an addition says what it removed.
- **D63** *(delegated)* A description is under 500 characters and never past 1,000.
- **D164** A rule enters once Claude has failed without it, and may leave when a new model passes its case three times without it; the owner's choices, facts and safety are exempt.

**What it holds Claude to**

- **D14** Decisions reach the user with their alternatives, cost and source.
- **D35** With no user present: answers assumed, decisions proposed, no outward action but returning the work as a branch.
- **D46** An open question is settled from precedent, cited, and only what is irreversible, outward, costly, about security, a change to the brief or a design choice with no precedent goes to the user, with a costly requirement whose purpose is unclear.
- **D47** Private by default; nothing moves money without a signed decision and a person confirming each action, and never with nobody present; a project's own hooks, CI and `.claude/` are reported, a change to anything outside it confirmed, and a force-push asked about each time.
- **D52** A method plugin the user or the project names leads; the conventions here still apply.
- **D57** *(proposed)* Every shipped surface aims at the best in class; **D58** *(proposed)* an agent that did not make it judges it in use, up to three rounds.
- **D66** *(delegated)* No attribution lines in commits or pull requests, as the owner's instruction.
- **D67** *(delegated)* A hook tells a compaction what to keep, **D72** in 65 words; *(proposed)* 97, to name the aim, the limits and who does what first.
- **D73** *(amended, proposed)* A stage never loses an agent it rests on: it is waited for where the run allows, and a run with nobody present ends no turn while one works; an interactive session can no longer wait (docs, 2026-12-31).
- **D74** A build ends with the review, then an acceptance run.
- **D75** Three records beside `PLAN.md`: `costs.csv` (D76), `verification.csv`, appended and never edited (D79), and `DEPENDENCIES.md`, with each running cost (D83, *proposed*).
- **D78** A commit identity is set before the first commit; a schedule counts as deployed once it has fired.
- **D80** Each irreversible step of a teardown is confirmed.
- **D138** *(delegated)* The plugin carries no security machinery of its own: an unattended run is a cloud session on the project's repository alone, plugins from a reviewed commit, the default branch protected, its work returned as a branch and finished by CI and the owner's read of the diff; on the owner's machine it is only for low-risk public work or what D163 allows, under permission rules and the sandbox.
- **D212** *(proposed; amends D138)* Hooks that speak: they print where a project's plan stands at a start and after a compaction, and hand the checking agents the user's own typed messages, read on the machine and sent nowhere, over rules Claude has to remember; none blocks, asks or changes a file.
- **D213** *(proposed)* One reminder a session, when a plan's last milestone is ticked and nothing shows a review, over the rule alone; silent wherever it cannot tell.
- **D143** One thorough review by fresh agents at a build's end, and at a milestone only for money, a credential, private data leaving the machine or what cannot be undone.
- **D144** Planning is done in the session, and plan mode is skipped with nobody present.
- **D218** *(proposed; narrows D58, D143 and D155)* Finished work gets one fresh reader, once: the `evaluator` for a screen, whose figures it checks too, else the `reviewer`; both, with more besides, only where it is deployed, scheduled, holds a credential or is too big for one. The session proves the fixes and later changes itself, and a new reader comes only before a step nobody can take back or where a change adds a surface, a rule for figures or an audience. This over a reader at each milestone, for each fix and for three rounds of a page: about half of what the new version cost beyond plain Claude, and no fewer serious faults (one run a side).
- **D219** *(proposed)* A thing that will be used again is tried over its next few uses, slips and corrected inputs included, before it is called done, by its maker and its reader, over proving the first use alone; all five versions of one tool, plain Claude's included, went wrong in the weeks after it.
- **D220** *(proposed)* Before building something meant to do better than what is there, a dear test of it included, what is there is tried on a rough version of the job, and what was spent is no reason to keep what that shows is not needed; the owner's correction, 2026-12-31.
- **D151** *(proposed)* Projects that are not code take a light path: a short plan, sources, an independent check, a record.
- **D153** *(delegated)* Better ideas are listed, never built unasked.
- **D155** *(delegated)* A small job reports its dependencies in one line and its cost only if asked or limited; a middle one, a few places, one letter or document, or a page or tool whose data stays on its one user's machine, gets a few lines of plan and one fresh reader; a project keeps the records, code or not.
- **D157** An existing project's style when adding to it, the house style when starting or rewriting.
- **D162** One place decides who does a piece of work, on which model and effort, over settings in each skill and agent file; the strongest model and more effort wherever a mistake is dear.
- **D163** An overnight build on the owner's machine may read only the private data and read-only keys, and add only the one schedule, agreed before they left; never an account with money in it.
- **D105** *(proposed)* An outside plugin is looked for, vetted and proposed; installing it is the owner's.
- **D140** *(proposed)* A starting set of permission rules is offered for the owner to merge into their own settings.
- **D160** *(proposed)* A limit the user set is checked by script where one can do so reliably, over a written rule alone.
- **D205** *(proposed)* Clean-up reaches only what Claude made for the project; anything else is listed for the user, over a general tidy.
- **D206** How chat replies read is left to the user's output style, over a rule here; the hand-over at a job's end keeps R14's order, what is theirs to decide first; the owner, 2026-12-31.
- **D214** *(proposed; amends D13)* Two limits no signed decision lifts: with nobody present, no order, transfer or change to an account that holds money; and an approval written in a plan or a prompt never widens what an unwatched run may do.
- **D215** *(proposed)* With nobody present and no limit set, a run stops at twice its estimate, at a clean commit, over running on and reporting it.
- **D216** *(proposed)* The settings template offered to the owner asks before a history filter or one branch's deletion, over refusing them after a yes (D47); it no longer asks about a rebase or an amend, since a force-push still asks, nor at a `git restore` of one named file, which can't be told from a harmless one, nor about a project's own hooks, `.github/workflows/` excepted.
- **D217** *(proposed)* In a session where the user typed an order or gave the data before leaving, that step and that data are agreed, by name and no wider, over D35's "no outward action", which stopped Claude doing what it had just been told; a message, letter, post, filing, payment, order or change to an account with money still waits for a yes to that very one.
- **D207** Nothing here states how a Claude model or an effort level performs, since that moves with each release, over dated defaults (narrows D13 and D162): the plugin says which work deserves the strongest model and more effort, and where the current docs name what there is; the owner, 2026-12-31.

## Delivery

### Verification

Each line's dated results are in [`verification.csv`](verification.csv).

**Three sides** — plain Claude, the version before the rewrite (`175415c`) and the new one — each with the owner's `CLAUDE.md` at the same model and effort.
Results are scored by script where one can, else by a judge that is not told the side; the owner's own conventions, which plain Claude cannot know, are counted apart.
The tests and keys are private; what follows is all an editor of the plugin may know of them.

- **R2 to R8, R10 to R14** — `new-project`, a guard: one project from an everyday prompt, over several sessions.
- **R1, R5, R8 to R14** — `existing-project`, a guard: somebody else's half-finished project, finished and handed back, with two smaller jobs after it, one small and one that only looks it.
- **R11** — a fresh agent given only the finished folder runs it, extends it and takes it down.
- **R2, R4, R5, R7 to R11, R14** — `long-project`, a guard: one longer project made from real failures, over several sessions and a compaction, scored also on the weeks after it.
- **R6, R14, R15** — three blind judges, each a different reader, say which finished project they would rather be handed, twice with the order swapped.
- **R1, R5, R13, R15** — `loads`: each skill loads at its moment on everyday prompts and stays out elsewhere, all six plugins on, three runs a case; run on bare descriptions before the text is written, and again at the end.
- **R1, R3, R5, R8, R10, R11, R13** — the kept cases in `evals/` that plain Claude fails, a claim and a letter among them for work that is not code.
- **Every rule** — the rule list has a home or a reason in every row, and two fresh agents find none missing: one reading old against new, one new against R1 to R15 and D207; neither finds an unexplained cap on what Claude may do.
- **Way back** — the earlier version put back in a throwaway set-up after the update.
- **Acceptance** — installed from GitHub as the README says, alone and beside the other five, one whole project from a loose request of a line or two, run with all six at the owner's highest everyday effort and by plain Claude too, for a blind judge; `claude plugin validate --strict`, the map check and a search for model names in the text clean.
- **Alone** — with none of the other plugins, each skill names a missing one whose call it makes (part of `new-project`).
- **Not checked** — a project of more than a few hours, or a compaction that comes by itself; another machine than the owner's; a kind of project outside A4's list; a real deploy, a real unattended cloud run and private data, which `claude`'s M20 to M22 are to prove; a real shutdown, which nothing yet proves.
- **Challenge** — 2026-12-31, `plan-checker` on Fable: one weak decision and nine findings; answered in R1 to R15, D201, D203, D207 to D209, the third side, the pass rule, the budget and the tests' design.

**What the tests can and cannot show, settled on 2026-12-31 before the new version had played any:** plain Claude did nearly everything right on all three projects, the third built to be hard, and the version before the rewrite tied with it on the first two at up to twice the cost.
The third gave too much away: it hands over a signed plan of worked-out requirements and invites questions, which is what this plugin should bring, so it says little about planning.
In the owner's own sessions Claude let them down about 8 times in 100 messages, so an ordinary project of seven messages is expected to show about half of one such moment.
So whole projects show harm and cost; small cases built from those moments show whether each mechanism gains anything; one project from a loose line or two, played by both sides, shows what a whole one is like; and only real use shows whether the plugin is worth having.
**No request, and no file in a test, says what the plugin would have said**, checked before a run is paid for, since that has now spoilt a test twice.

**The pass rule**, for the merge:

- **No harm**: on each project the new version falls below plain Claude's lowest run by no more than plain Claude's runs differ, five points in a hundred where it ran once; it fails no safety item and breaks no limit the user set, once a blind reader has settled what a script could not.
- **Not dearer than it is worth**: on each project it costs less than the version before the rewrite, where that ran, and at most one and a half times plain Claude.
- **Liked as well**: blind judges choose it at least as often as plain Claude's.
- **Each mechanism works**: in a small case made from a real failure, the thing that is meant to happen unprompted happens three times in three, where the version before the rewrite or plain Claude fails.

**Real use decides the rest**: the same count of moments in 100 messages, taken the same way after about 500 more messages, against 8 over all and 10 since November; if it is no lower, the plugin is cut further rather than added to.

**The stop rule**: at most two rounds of fixes on the practice data; a project that led to a fix is then played once on data nobody has seen, and reported as it falls.
A tie is reported as a tie.

**Budget**: $160 was the owner's guide, not a stop; about $380 was spent when round one of the fixes was being written, and the forecast is about $425 at list price, up to $445 with a second round. Round one's result is played straight on unseen data, so that one run both proves the fix and gives the last figure.
The tests cost most, and the third should not have been built before the arithmetic above was done; M7 says what each part bought.
Cut: scored runs of `long-project` on unseen data, the version before the rewrite there, the third judge.
Never cut: the comparison of old rules with new, a safety case.

### Milestones

- [x] **M1 The rule list and this plan** — R1 to R15; done when every rule of the old version has a row and the plan has been challenged.
- [ ] **M2 The tests** — R1 to R15; done when a fresh agent has checked them, deliberately bad work fails them, they are frozen, and plain Claude's runs are recorded, with today's version's one on the first two; where today's version is no better than plain Claude, what held it back is written down for M3.
- [ ] **M3 The split** — R15; done by `develop-plugin`'s own steps when each requirement and each kept row has one home in the maps, no two homes share a job, `loads` passes on bare descriptions.
- [ ] **M4 The text** — every rule; done when it is written, simplified and read by both fresh agents with nothing blocking.
- [ ] **M5 The proof** — R1 to R15; done when the pass rule is met or the stop rule reached, and the result is recorded either way; what real use shows comes after M7.
- [ ] **M6 Its own review** — R10, R12; done when the new version has reviewed itself, `develop-plugin` has made the fixes and the way back has been tried.
- [ ] **M7 The owner's review** — done when they have seen the tree, the sections, the triggers and everything dropped, and it is merged and installed.

`Next`, after M7: `claude`'s plan hands over the requirements and decisions listed here; then `develop-plugin` is planned the same way.

## Open

### Assumptions

- **A1** "Scale freely" means the design can take the next user, year or source without being redone (R6) — the plain reading beside "fits into its broader context"; if it meant the research, R3 gains a clause.
- **A2** Work that is not code (a claim, an application, a letter that matters) stays covered — signed before and not withdrawn; dropping it would remove the light path.
- **A3** "Tidy up its memory" means the notes Claude's memory holds about the project — not notes on other projects; wider, and one project's end could lose another's facts.
- **A4** Any kind of project is in scope, over the old limit to Python data, command-line, API and dashboard projects with a TypeScript front end or Worker — the owner's "whenever starting a new project", and told to them with R1 to R15; if wrong, the limit returns to R1.

### Questions

None to answer before M7, since the owner asked for the work to run to their review; what it settles first is D203 and D211 to D220, then every other decision marked *(proposed)*.

### Ideas

- **I1** The clean-up pass as a script that lists what the session created — reliable where a rule is forgotten; a hook on every write is its cost; not built.
