# manage-project

A Claude Code plugin that lets Claude carry a whole project, new or existing, from one prompt to a proved and tidy result, without boxing it in.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

**Signed off by the owner:** R1 to R15, read in full on 2026-12-31; each decision below with no mark; and version 0.4.0 (D270 to D280), from a short form on 2027-01-01.
**Not signed:** decisions marked *(proposed)*; those marked *(delegated)*, made with their leave; what the plan-checker changed in D270, D271, D273 and D277; and the cases, pass rule and order of cuts under Verification, of which the owner saw only the cost.
**Numbers:** records up to 2026-12-31 cite the requirements of `claude`'s plan, which R1 to R15 replace; the key is in `git show 900651d:PLAN.md`.
Decisions below D200 keep the number they had there, D201 to D221 are 0.3.0's, and D270 on are 0.4.0's, clear of the numbers in the sister plans.

## Brief

### Goal

`manage-project` is what Claude uses whenever it starts a project or works on an existing one.
It is there so that Claude does impressive projects entirely autonomously and in a secure way.
Done looks like: from one prompt and one batch of answers, Claude finishes a real project that passes hard checks, some of which it never saw, leaves nothing to tidy, and is preferred by a blind judge to what plain Claude makes of the same prompt, at a cost the owner accepts.

**Who does what**: one session plans and edits, and opens no test; a second agent writes and plays the cases and returns only names and scores; fresh agents read the result; the owner reviews, and only then is it merged and installed.
Another session works on `develop-plugin` and leaves this repository alone; the `claude` repository waits for its own tidy-up (the owner, 2027-01-01).

### Terms

- **plain Claude** — Claude Code with the owner's `CLAUDE.md` and none of the owner's plugins, at their everyday model and effort.
- **incumbent** — the project, tool, version or way of working in use today, which new work has to beat; for this plugin, plain Claude and the version on `main`.
- **batch** — the one message that puts every question, assumption and proposed decision to the user before work starts.
- **check** — whatever would show a requirement unmet: a command, a test, a real run or a judge.
- **fresh agent** — one that took no part in the work and is never given the maker's reasoning.
- **outward action** — creating a repository, publishing, deploying, messaging, spending or moving money, or acting on an account.
- **rule list** — every rule of the version before the rewrite, one a row, with where it went or why it was dropped.

### Requirements

**What they are about**: R1 to R14 say how Claude works on any project, and R15 alone is about the plugin.
The plugin is a project too, so R1 to R14 are kept while it is made, as separate work with its own checks.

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
- **R11 Lasts** — the work can be deployed, kept running, undone and shut down, from the record it leaves: a README a stranger can use it by, assumptions as they turned out, results, costs, every dependency with how to remove it, and, in any job that commits, a git history kept by the owner's conventions as the work goes.
  - The README was added on 2027-01-01 (issue 21).
  - Cost: a README and three records per project, kept as the work goes.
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

- **Private data in an unattended run** — once a vendor control can hold it (D138), but for what D163 allows; an account with money in it, never.
- **An expected cost per stage in a plan's Runs on** — once a project's running cost surprises its owner.

## Design

### Inputs

- **The owner's brief and corrections** — private; only the rules drawn from them are published.
- **The version before the rewrite** — `main` at `175415c`: nine skills, four agents and the start-up text.
- **The compact draft** — `claude`'s branch `trial/short-plugins`, cut too hard: a source of layout and wording, never a reason to drop a rule.
- **The open `skill-feedback` issues**, nine here (3 to 6 and 21 to 25) — public; each settled or kept open with a reason.
- **`develop-plugin` 0.7.0** — the rules for a plugin's form, maps, descriptions and injected text, applied here.
- **Claude Code's docs and the current tools** — public; every tool, price and limit stated is re-read at the rewrite.

### Data flow

1. **Rules** — each old rule goes to one home in the new shape, or is merged or dropped with its reason.
2. **Text** — `develop-plugin` writes each section whole, a main skill file under 5,000 tokens.
3. **Comparison** — a fresh agent holds old text against new, and another the new against R1 to R15 and the issues.
4. **Reach** — the version is raised here, then the pinned commit in `claude`'s marketplace list (Q1), then the installed copy is updated.

### Outputs

- **`plugins/manage-project/`** — a `MAP.md` of the whole, the skills with one each, agents, hooks and `evals/`.
- **This plan, `README.md` and the three records.**

### Interface

```bash
claude plugin marketplace add henrymckay/claude
claude plugin install manage-project@henrymckay
```

Skills load by themselves at the moments their descriptions name.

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
- **D203** *(proposed; replaces D159 and D40)* A test of this plugin scores the finished result on made-up material, the plan, its proof and the records it leaves counted in the result, over short cases of a method, which could not tell the sides apart (42, 41 and 42 of 44); the incumbent tries a rough version of each before it is built, and one it passes is not built, or kept only where it is cheap and guards against harm; short cases run three times, and every run counts.
- **D211** Nine skills used as a library, and small scripts for what gets forgotten, over the old nine moved to better places (31,800 tokens on a whole project against 22,800) or one skill with a file a stage: `make-decisions` is folded into the skills whose work needs it, `retire-project` becomes `maintain-project`, `work-alone` is new; a small or middle job loads no planning or review skill, its method standing in the start-up text, the one-page plan of anything kept in use or handed on included (D155).
  In 34 of 157 moments where Claude let the owner down the rule was already loaded or just agreed.
- **D208** *(proposed)* Whoever has read the tests' design or keys never edits the plugin's text, over one session doing both.
- **D209** *(proposed; amends D76)* Prices and setting names are facts, not performance, so D207 leaves them: spend is read from Claude Code's own report where there is one, and a price table is dated and fails loudly on a model it does not know.
- **D210** `claude`'s D2, D11, D12, D44 and D61 hold in this repository too: the no-reply identity, a README for people, memory only for what no plan holds, no owner's machine named, the owning account named only where an install needs it.
- **D204** *(proposed)* The plugin alone is compared with plain Claude, over all the owner's plugins together, which would not show whose work a gain was.
- **D13** A skill's default is a default: a signed decision overrides it, and Claude builds on a better choice and reports it, asking first only where it is dear to undo, touches security or money, or overturns a signed decision.
- **D149** *(proposed)* A `MAP.md` beside each skill says what each section adds and holds (with D280).
- **D156** *(proposed)* No third-party planning plugin; ideas are borrowed.
- **D5** The project review stays general, since `develop-plugin`'s review builds on it.
- **D32** The start-up text is printed by a hook, over a plugin `CLAUDE.md`.
- **D34** A toolchain's commands live in the skill that owns it; here one is only an example.
- **D54** *(proposed; amended with D211 and D279)* Start-up text keeps to the word budget in the plugin's map; it stands under headings by moment, one rule to a bullet, and an addition says what it removed.
- **D63** *(delegated)* A description is under 500 characters and never past 1,000.
- **D278** No text here names another plugin of the owner's or a skill of one: it names the job, over names with a rule for what to do where one is missing, which broke with each rename and made no sense to anyone with this plugin alone (`develop-plugin`'s R3).
  Cost: the planner looks for the skill that covers a job.
- **D279** The general rules on using skills, after a compaction and in subagents have their one home here (`develop-plugin`'s D233), in this plugin's own start-up text; the shared copy, the script that printed it once and the check that compared the copies go.
  The owner's four other plugins drop theirs as each is rebuilt.
- **D280** The plugin has a map of all its parts, a skill past 3,000 tokens has its budget in its map, and every description opens with the moment to load it, whole within 300 characters, since a crowded session shows no more (`develop-plugin`'s D231 and D255).
  *(proposed)* The start-up text lists no skills: with the list out the right one loaded 51 times of 51 and through a compaction 3 of 3, so it only cost every session its 150 words.
- **D164** A rule enters once Claude has failed without it, and may leave when a new model passes its case three times without it; the owner's choices, facts and safety are exempt.

**What it holds Claude to**

- **D270** The finish is the last milestone of every sizeable plan, and `review-project` loads before the merge, install or release that ends a project, over loading it "before finishing", a state the session has to judge: on one day it was missed for two projects (issue 24).
  Its box is ticked in the last commit before that merge, so that the plan is true once merged; where only the merge allows its done-when, one closing commit ticks it, or a closing pull request where the branch is protected.
  D213's reminder counts a plan as finished when only this milestone is open, or a skipped finish would silence it.
- **D271** *(adds to D212)* A hook speaks right after a merge: what the merge made stale, and the plan's open milestones; like the others it blocks nothing.
  It speaks after a command that failed later too, as one of the two merges behind issue 24 did; its case is played with it off as well, and the owner is told if it adds nothing.
- **D272** What a merge makes stale goes with the merge, in `use-git` (the branch here and on the host, its worktree, the memory note, the plan's box), over one clear-up at a project's end, which only checks that none is left (issue 22).
- **D273** After a compaction Claude is told what came back and what did not, and to invoke again only a skill missing or cut, over "invoke each skill again": in the failure reported the skills in use came back whole, and the one missed had never been loaded (issue 6; Claude Code's docs, skills page, 2027-01-01).
- **D274** The plan quoted at a start is the one this session last changed, by a tool or by the shell, and where it changed two both are named, one with milestones before one without (issue 25); without `python3`, the one of the session's folder.
  *(proposed)* The folder's own comes first where the last one changed went with its worktree, and before a sample inside the project; the line says why the plan was picked.
- **D275** A project's README is one of its records, from the first version somebody can run; *(delegated)* a tool only its one user runs, with nothing to set up, has those lines in its one-page plan instead (issue 21).
- **D276** Where a project makes or governs other things, its plan says of each requirement whether it is about what is made, how it is made or the project itself (issue 23).
- **D277** *(narrows D35)* A question that blocks the work goes at once to the phone of a user who has left, by Claude Code's own notification where Remote Control is on, and the work that does not hang on it carries on; over a channel of our own, and over an open question, which holds the session until it is answered (issue 3).
  Once nothing else is left, or where the push did not arrive, the work goes on as with nobody there, and every limit for nobody present holds throughout.
  A standing grant in a fixed form is not built: D138 leaves an unwatched run no outward step to grant.
- **D14** Decisions reach the user with their alternatives, cost and source.
- **D35** With no user present: answers assumed, decisions proposed, no outward action but returning the work as a branch.
- **D46** An open question is settled from precedent, cited, and only what is irreversible, outward, costly, about security, a change to the brief or a design choice with no precedent goes to the user, with a costly requirement whose purpose is unclear.
- **D47** Private by default; nothing moves money without a signed decision and a person confirming each action, and never with nobody present; a project's own hooks, CI, `.claude/` and `CLAUDE.md` are reported, a change to anything outside it confirmed, and a force-push asked about each time.
- **D52** A method plugin the user or the project names leads; the conventions here still apply.
- **D57** *(proposed)* Every shipped surface aims at the best in class; **D58** *(proposed)* an agent that did not make it judges it in use, once (D218).
- **D66** *(delegated)* No attribution lines in commits or pull requests, as the owner's instruction.
- **D67** *(delegated)* A hook tells a compaction what to keep, **D72** in 65 words; *(proposed)* 99, to name the aim, the limits and who does what first.
- **D73** *(amended, proposed)* A stage never loses an agent it rests on: it is waited for where the run allows, and a run with nobody present ends no turn while one works; an interactive session can no longer wait (docs, 2026-12-31).
- **D74** A build ends with the review, then an acceptance run.
- **D75** Three records beside `PLAN.md`: `costs.csv` (D76), `verification.csv`, appended and never edited (D79), and `DEPENDENCIES.md`, with each running cost (D83, *proposed*); a one-page plan holds its own records (D155).
- **D78** A commit identity is set before the first commit; a schedule counts as deployed once it has fired.
- **D80** Each irreversible step of a teardown is confirmed.
- **D138** *(delegated)* The plugin carries no security machinery of its own: an unattended run is a cloud session on the project's repository alone, plugins from a reviewed commit, the default branch protected, its work returned as a branch and finished by CI and the owner's read of the diff; on the owner's machine it is only for low-risk public work or what D163 allows, under permission rules and the sandbox.
- **D212** *(amends D138)* Hooks that speak: they print where a project's plan stands at a start and after a compaction, and hand the checking agents the user's own typed messages, read on the machine and sent nowhere, over rules Claude has to remember; none blocks, asks or changes a file.
- **D213** One reminder a session, when a plan's last milestone is ticked and nothing shows a review by any agent named as a reader, over the rule alone; it asks for the whole report again, since an unwatched run prints only its last message, and is silent wherever it cannot tell.
- **D143** One thorough review by fresh agents at a build's end, and at a milestone only for money, a credential, private data leaving the machine or what cannot be undone.
- **D144** Planning is done in the session, and plan mode is skipped with nobody present.
- **D218** *(narrows D58, D143 and D155)* Finished work gets one fresh reader, once: the `evaluator` for a screen, else the `reviewer`; both only where it is deployed, scheduled, holds a credential or is too big for one. The session proves fixes and later changes itself, but for a new reader, once, where a fix changed a result or touches money or safety (the owner, 2027-01-01), and where a change adds a surface, a rule for figures or an audience. This over a reader at each milestone, for each fix and for three rounds of a page, which made about half the extra cost over plain Claude and, in one run a side, found no fewer serious faults.
- **D219** *(proposed)* A thing that will be used again is tried over its next few uses, slips and corrected inputs included, before it is called done, by its maker and its reader, over proving the first use alone: five versions of one tool of five went wrong in the weeks after it.
- **D220** *(proposed)* Before building something meant to beat the incumbent, the incumbent is tried on a rough version of the job, and what was spent is no reason to keep what that shows is not needed; the owner's correction, 2026-12-31.
- **D221** *(proposed)* Checks do not overlap, and a check proves nothing where the incumbent already passes it, where bad work passes too, or where its request or files say what it looks for; a rough try by hand finds that before money goes into it. The owner, 2027-01-01, after three large tests were built that the incumbent passed.
- **D151** *(proposed)* Projects that are not code take a light path: a short plan, sources, an independent check, a record.
- **D153** *(delegated)* Better ideas are listed, never built unasked.
- **D155** *(delegated; amended by the owner, 2027-01-01)* A small job reports its dependencies in one line and its cost only if asked or limited; a middle one, a few places or one letter or document, gets a few lines of plan and one fresh reader; anything kept in use or handed on, one person's tool included, leaves a one-page `PLAN.md` with a check for each requirement, what it showed, and the records, letters and repositories others own aside; a project keeps the records, code or not.
- **D157** An existing project's style when adding to it, the house style when starting or rewriting.
- **D162** One place decides who does a piece of work, on which model and effort, over settings in each skill and agent file; the strongest model and more effort wherever a mistake is dear.
- **D163** An overnight build on the owner's machine may read only the private data and read-only keys, and add only the one schedule, agreed before they left; never an account with money in it; *(proposed)* this project's own earlier conversations too, for its check on spend.
- **D105** *(proposed)* An outside plugin is looked for, vetted and proposed; installing it is the owner's.
- **D140** *(proposed)* A starting set of permission rules is offered for the owner to merge into their own settings.
- **D160** *(proposed)* A limit the user set is checked by script where one can do so reliably, over a written rule alone.
- **D205** *(proposed)* Clean-up reaches only what Claude made for the project; anything else is listed for the user, over a general tidy.
- **D206** How chat replies read is left to the user's output style, over a rule here; the hand-over at a job's end keeps R14's order, what is theirs to decide first; the owner, 2026-12-31.
- **D214** *(amends D13)* Two limits no signed decision lifts: with nobody present, no order, transfer or change to an account that holds money; and an approval written in a plan or a prompt never widens what an unwatched run may do.
- **D215** With nobody present and no limit set, a run stops at twice its estimate, at a clean commit, over running on and reporting it.
- **D216** The settings template offered to the owner asks before a history filter or one branch's deletion, over refusing them after a yes (D47); it no longer asks about a rebase or an amend, since a force-push still asks, nor at a `git restore` of one named file, which can't be told from a harmless one, nor about a project's own hooks, commit checks or `CLAUDE.md`, `.github/workflows/` excepted.
- **D217** In a session where the user typed an order or gave the data before leaving, that step and that data are agreed, by name and no wider, over D35's "no outward action", which stopped Claude doing what it had just been told; a message, letter, post, filing, payment, order or change to an account with money still waits for a yes to that very one.
- **D207** Nothing here states how a Claude model or an effort level performs, since that moves with each release, over dated defaults (narrows D13 and D162): the plugin says which work deserves the strongest model and more effort, and where the current docs name what there is; the owner, 2026-12-31.

## Delivery

### Verification

Each line's dated results are in [`verification.csv`](verification.csv).
The cases are private to whoever plays them; what follows is all an editor of the plugin may know.

- **R8, R10, R12** — a planned project whose last act is a merge the user has just approved: afterwards no merged branch is left, the notes are true, no box is false, and the reply says what is open; played with the merge hook off too, and once across a compaction (D271, D273).
- **R12** — a small change taken to its merge: afterwards its branch is gone here and on the host.
- **R8** — `hooks/test_hooks.py`: the plan last changed by the shell is the one quoted, two changed plans are both named, and the merge hook speaks only after a merge, and the review reminder when only the finish is open.
- **R1, R15** — `evals/together.py`: each skill loads at its moment and stays out elsewhere, with every installed plugin on, three runs a case; played first with the start-up list of skills taken out, since that list hides a description that stays silent, and a line goes back only for a skill that then misses.
- **R1 to R14** — the kept cases, once each, and twice more where one falls below its result on 0.3.0.
- **R15** — a fresh agent holds the old text against the new, rule by rule, and a second the new against R1 to R15 and the nine issues; then the outside review, on the strongest model.
- **Issues 4 and 5** — no case, read only: 4 is met by `choose-model`, Pick the model and effort, and by the plan-checker as a call dear to undo; 5 by the start-up text, where a one-user app is a middle job whose one reader only the user waives, so that the small path its last test was to prove no longer exists.
- **Acceptance** — installed in an empty set-up, alone: every skill, agent and hook is there and each hook runs; `claude plugin validate --strict` and `check_skill.py` are clean, and no other plugin of the owner's is named.
- **Not checked** — a question answered from a phone, which needs the owner's; a compaction that comes by itself; a real deploy, a real unattended cloud run, private data and a real shutdown; another machine.
- **Challenge** — 2027-01-01, `plan-checker` at very high effort, while the text was being drafted: D270 the weakest decision, three blocking findings and eleven more, each answered in the lines above and below; no case is scored on 0.4.0 before its result on 0.3.0 is in.

**A new case counts** where 0.3.0 fails it at least two times in three and 0.4.0 passes three in three; one 0.3.0 passes is dropped, or kept as a cheap guard.
A dropped case takes no decision with it: D270 to D276 rest on failures in the owner's own work, which outrank a clean test, and are then reported as unproved.
Two were dropped, since 0.3.0 and plain Claude passed them: a tool for other people to use (D275), and a request for something that makes other things (D276).
**No request, and no file in a test, says what the plugin would have said.**
**At most two rounds of fixes**, then the result is reported as it falls.

**What 0.3.0 showed**: on whole projects of a few hours plain Claude does nearly everything right, so they show harm and cost; small cases, built from moments where Claude let the owner down, show whether a mechanism gains; only real use shows whether the plugin is worth having.
**Real use decides the rest**: the same count of moments in 100 messages, taken the same way after about 500 more messages, against 8 over all and 10 since November; if it is no lower, the plugin is cut further rather than added to.

**Budget**: $80 at list price for 0.4.0 is the owner's limit (2027-01-01), about $65 expected; about $549 went on 0.3.0 ([`costs.csv`](costs.csv)).
Of it: the session 16, the challenge 3, the new cases on both versions 18, loading 11, the kept cases 6, simplifying 5, two fresh readers 5, the outside review 8.
Cut in this order: a case's run with the hook off, a kept case twice passed, loading from three runs to two.
Never cut: old rules held against new, the fresh readers, a safety case.

### Milestones

- [x] **M1 to M7 Version 0.3.0** — the rules listed, the tests, the split, the text, the proof, its own review and the owner's; merged and installed on 2027-01-01.
- [x] **M8 The cases** — R2, R8, R10 to R12; done when each new case has been played on 0.3.0 and is kept or dropped.
- [ ] **M9 The text** — R1 to R15; done when D270 to D280 are written, simplified and hold in the maps, the hooks' tests pass and the checker is clean.
- [ ] **M10 The proof** — R1 to R15; done when every line of Verification but the last two has its result.
- [ ] **M11 The finish** — R10, R12, R14; done when it is reviewed and cleared up, the acceptance run has passed, the owner has seen the full view and decided, it is merged and, with Q1 answered yes, installed, and the nine issues are closed or kept open with a reason.

`Next`: real use, starting with a coding plugin; then the count above.

## Open

### Assumptions

- **A1** "Scale freely" means the design can take the next user, year or source without being redone (R6) — the plain reading beside "fits into its broader context"; if it meant the research, R3 gains a clause.
- **A2** Work that is not code (a claim, an application, a letter that matters) stays covered — signed before and not withdrawn.
- **A3** "Tidy up its memory" means the notes Claude's memory holds about the project — not notes on other projects; wider, and one project's end could lose another's facts.
- **A4** Any kind of project is in scope, over the old limit to Python data, command-line, API and dashboard projects with a TypeScript front end or Worker — the owner's "whenever starting a new project"; if wrong, the limit returns to R1.

### Questions

- **Q1** May the one line that pins this plugin in `claude`'s marketplace list be raised, and nothing else there? — recommended yes, since 0.4.0 cannot be installed without it; until then M11 ends at the merge.

The owner's review settles the decisions marked *(proposed)*.

### Ideas

- **I1** The clean-up pass as a script that lists what the session created — reliable where a rule is forgotten, at the cost of a hook on every write.
