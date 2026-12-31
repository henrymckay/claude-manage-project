---
name: plan-project
description: >-
  Planning work too big for a few lines: what exists learned first, the fewest requirements in the user's words, the simplest design, hard checks, one batch of questions, one PLAN.md. Load it before the first file of a project that will be deployed, scheduled, hold a credential, serve others or outgrow one page or tool, before a claim, dispute, application or event, and before changing a PLAN.md beyond a tick — even for "build me an app" or "help me dispute this". Not for one user's page.
---

# Plan the project

Turns a sizeable request into the few things that are wanted, the simplest design that gives them, the checks that prove them and one `PLAN.md`, with one batch of questions.
The plan goes on to `build-project`, the finished work to `review-project`, and whatever is live to `maintain-project`.
A call left open is settled in the skill whose work meets it, and a document's wording is `write-markdown`'s.

## Size it

**Size every job before any work on it**, new project or old, code or not, by searching for what else relies on it, never by the prompt's word that it is small.
The start-up list holds the whole method of a small and a middle job: one that proves to be either goes back there and reads no further.

- **Small**, in code: one place, nothing new that a person or program reads, undone by one edit.
  In other work: a page or less that commits the user to nothing hard to take back.
- **Middle** may read or keep private data, as long as it stays on its one user's machine and nobody else relies on it.
- **Sizeable** is anything more: data or a new or breaking interface that others rely on, a deploy, a schedule, a credential, or a new project too big for a few lines.
  Its `PLAN.md` comes before its first line of code.
- **Sizeable and not code** (a claim, an application, an event, a letter that matters, a comparison to act on): read `references/light-path.md` before the first step.
- **A script run once and kept nowhere** is not a project.

In an existing project a small or middle job needs only that search, the project's own checks run first and its style kept; for a sizeable one read `references/take-over.md` first.
**A job that proves bigger midway stops, says so and is handled at its real size.**

## Learn the subject

Frame the project wider than the brief, which names only what the user thought of today: the design has to fit its field and outlast the next request.

- **Learn it as its practitioners know it**: their names for things, the usual shapes and units of its data, and the method an expert would use.
  Search the web and read the current docs of the libraries and of comparable tools, not memory alone.
- **Record each source beside the assumption or decision it informed**, or whoever takes over must search again to check it.
  **A claim you could not check is an assumption marked unverified**, never the source of a decision: one wrong guess makes every figure on it wrong.
- **Where the plan rests on a rule you cannot check** (a country's law, a tax or medical rule, a trade's unwritten practice), say so in the plan and in the reply, and find the source its experts trust (the regulator, the standard, the vendor).
- **Take the plan's Terms from the field**, over the user's passing word where they differ, and record that as an assumption.
- **Place the project**: who reads its results, which projects feed it or read from it, and what it may grow into, since these shape its names and seams.
- **Open the real input**, asking at the start for any credential it needs, and record a sample as the first test fixture.
- **Where no skill here covers the field**, a language or a framework, read `references/find-a-plugin.md`.

## Settle what is wanted

Open the problem up, then bring it down to the few separate things the work must achieve: finding them is your job, not the user's.

1. **Gather every statement of intent** the user made, and add what the goal needs that nobody said, marked as an assumption so that the Brief stays theirs.
2. **Find the want behind each, and join those that share one.**
   Two overlap where neither can be met or broken alone, so that whatever proves one proves the other.
3. **Keep the fewest that stand apart and together leave nothing out**, each one want, numbered, in the user's words where those carry it, a detail under the one it refines.
   A requirement says what, and a vague word in it (fast, secure, robust) gets a measure or a question; a how the user insisted on stays a requirement, and one they only floated becomes a decision.
4. **Check the set both ways, clause by clause, against the user's own words and never a summary of them**, which once lost a clause from 13 of 19 signed requirements: every statement has landed in one requirement, and every requirement comes from a statement or a marked assumption.
   Say in the batch what was merged, moved or left out, so that the user can put it back.

Wrong: "fast", "shouldn't lag on my phone", "loads quickly" and "use Redis?" as four requirements.
Right: "every screen answers within a second, on a phone too", proved by one timed check, with Redis weighed under Decisions.

**Hold each requirement as stated unless you can propose something better, never something worse**: an alternative that gives up any part of it (a nightly copy for a live read, a local store for the one they named) is worse, however much simpler, even where a house pick favours it.
One that conflicts with a house pick is raised with the user, never settled inside a proposed decision, and the better alternative waits for them.

**List what nobody asked for, and never build it unasked**: a new capability, or a better shape for something the user fixed, goes under Ideas with its case, during the build too.
The exception is a request for delight or discovery ("something I'd enjoy"): explore first, and build a surprise or two.

## Find the simplest design

**Say the core in one sentence before anything else**; the plan's Goal carries it.

- **Elegant is the simplest design that does the whole job**: for each layer, type and option the Design says what that was asked for would be lost without it, and one with no answer goes.
- **Impressive is what the user opens first being as good as the best of its kind**: the Interface names that best for each surface, from the strongest tools found, and the milestones reach it unless the user lowers the bar.

**Before settling how to do something, look for an answer already given, in this order, and cite the one that settled it**, never taste:

1. a signed decision in this plan;
2. what the platform, language or tool in use does out of the box;
3. how comparable tools and projects solve it;
4. a skill's house pick and its reason, which is a dated precedent too: something better that has since arrived overrides it;
5. a signed decision in a neighbouring project's `PLAN.md`;
6. the principles, last because they settle least for certain.

**Compare two or three options for each structural choice, and record the losers under Decisions**, or a weaker route goes unseen.
Read `references/settle-a-choice.md` where none of the six fits, a fact, a re-run or a failure needs handling, or a design must leave room for its next case.

- **Building our own needs a named reason that 2 and 3 cannot meet**, written in the decision: home-made launch and guard scripts stood through three reviews before the vendor's own controls replaced them.
- **Earn it before building it**, from the inputs' size and frequency: a dependency, layer, service or paid tier waits for the case that needs it, and the cheaper option holds until a measured case earns the dearer.
- **Shape for the general case and build the specific one**, since a design that writes one currency, user, period, source or language into its names and keys is redone whole when the first one changes.
- **Build only the case asked for**: structure before a requirement needs it, a second implementation, a lookup of rates nobody supplies, a setting, a screen control or a test for a value no input carries waits in Not yet.

## Choose the checks

Before the build, pick the cheapest set of checks that catches the failures that matter most.
Take them from the requirements, never from what is easy to score: one rebuild spent about $248 on tests that passed while what the work was for had no test at all.

1. **List how each requirement would most likely fail**, those of the thing being changed as well as of the project around it, and which failure would hurt most.
2. **Give every requirement a check that would catch its failure**, and each check the requirements it covers, as many as it can: a requirement with no check and a check with no requirement are both findings.
3. **Take the cheapest kind that would show it**: a command and its expected output before a test (one `write-tests` would accept), a test before a real run, a real run before a judge.
   Run the cheap ones first, stop once the answer is clear, and spend a dear one only on what they passed.
4. **Show each check failing before its pass counts**, on a version broken the way the failure would break it, most cheaply by running it before the work exists: one that passes both ways proves nothing.

Where speed or memory matters, the budget is a requirement with a timed check; where it plainly does not, a decision says so.
Then hold the draft against itself: a milestone and a Verification line cite every requirement, and every decision agrees with the Outputs, Interface and Runs on it touches.
**Before a run that costs real money, the user sees the checks, each shown to fail on bad work.**

## Have it challenged

**A fresh agent challenges a sizeable plan before it is shown or built on**, since a planner rereading its own draft keeps its frame.
Say what that will cost, then start `plan-checker` on the draft, on the model and effort of a judgement that is dear to undo (`choose-model`, Pick the model and effort).

- **Answer every finding in the plan**, by a change or by the reason it stands, marked proposed with nobody present; one only the user can settle joins the batch.
- **One round is enough**, unless an answer replaces the frame or a structural choice; an unapproved plan with no Challenge line is challenged whole, whoever drafted it, and any other only in what a later change touches.
- **Where a full challenge would cost more than the mistake it could catch**, cut it to the decision the checker finds weakest, never one you name, and say so on the Challenge line.
- **Skip it only for an edit that leaves every requirement, decision and milestone as it was.**

## Ask once

**Doubts come first.**
Where the request looks mistaken or a much simpler way would do, say in a few lines, before starting, what looks wrong and why, or the simpler way and what it gives up, with a recommendation; then do what the user chooses.
Before building around a costly requirement whose purpose is unclear, ask what it is for and name its cost, since they may drop it.

**Then one batch, with a whole draft in hand**, which shows which gaps change the design and lets the user react rather than invent; only where one answer would change most of the plan does the batch go before the part that hangs on it.
Ask for what only they know and the result turns on, each question with a recommended answer.
Read `references/ask-once.md` before sending it, for what it gives and how the answers go in.

**Plan mode is where the batch is signed**: start in it unless nobody is present, show the finished plan there, and on approval write `PLAN.md` and commit it.
Where nothing needs the user, show the plan, write and commit it, and carry on, its decisions listed as unsigned.

## Write the plan

**One `PLAN.md` at the root of the repository holds a sizeable project's plan.**
Read this skill whole before the first question or line of it, and `references/skeleton.md` before any section, since the start-up script reads its headings.

- **Plan in the session**, on the model and effort `choose-model` gives a plan.
- **A prompt that calls the project small or urgent shortens the plan**, never the care it gets.
- **The plan is ticked off and is never a log of what was done**, nor a copy of what the record files hold: what was run, what it cost, what the build creates on each host, and every credential, tool and connector.
- **A Who does what line stands under the Goal** wherever more than one session, person or agent has a part; the start-up script prints it.
- **Load `build-project` before the first line of code**: sessions that went from planning straight to code ran no review.

## Keep it current

**Write each limit, correction and change of mind into the plan, or the notes the work came from, when the user says it and in their words**, which are its sign-off: the next session never reads this chat, and they should say each thing once.
A limit becomes a requirement, a correction goes on the line it corrects, and a change of mind takes the place of what it overturns, whose line keeps its ID and "superseded by D12" and nothing else.

**Change a requirement or a signed decision only with the user's sign-off.**
Work that would overturn one, add a requirement or build from Not yet says so in the plan-mode plan they approve or, with nobody there, as a question.

- **Reread the Brief and Open** at the start of each session and after a compaction.
- **Record the build's assumptions, its own calls as proposed decisions, and its ideas.**
- **Commit `PLAN.md` with the change that made it true.**

Read `references/keep-current.md` before adding a requirement, cutting the plan back, which it needs past about 5,000 words, or rewriting it whole.
