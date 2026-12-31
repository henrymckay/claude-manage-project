---
name: review-project
description: >-
  Finishing a whole project, or reviewing one: proof that it does everything asked, one fresh review and its fixes, leftovers cleared, a report that opens with what the user must decide. Load it before a planned project is called finished, handed over or released, and for any review or audit the user asks for, its fixes included — even if they just say "are we done?" or "is this any good?". One page, letter or tool needs only the reviewer agent. In a plugin repo, load review-plugin first.
---

# Review the project

Decides whether a project is done: proof, one fresh review and its fixes, nothing left lying about, and a report that starts with what the user must decide.
A letter, a page or a tool needs only the `reviewer` or `evaluator` agent, which starts from its own description, without this skill.
Its safety is judged by `secure-project`, Review it; once live it is `maintain-project`'s; `review-plugin` extends these checks for a plugin.

## Prove it

**Nothing is called done without proof, whatever its size**, and a proof is something run or read this session, never a belief:

1. **It was used for real**: the command run, the page opened, the letter read against its facts, not only tested.
2. **It does everything asked**, held line by line against the request or the plan, each limit and correction of the user's included.
3. **It breaks nothing that worked**: what passed before the change still passes, earlier milestones' tests included.
4. **It agrees with an independent source** on each fact that matters: a figure, a date, a rule, a name.
   A figure worked out by a rule and acted on (an amount, a rate, a date, a score, not a value passed through or a count of the run) needs a source outside the project, since code and tests written from one misreading pass together.

**Say what was not checked and why**, since silence reads as a pass.
Read `references/prove.md` for such a figure, for a library or content, and for whatever cannot be reached.

## Finish a whole project

**A build is finished only once agents that did not write it have reviewed it and it has then passed its acceptance run**, however strong the session's model, and with nobody present too.

1. **The review comes first**, after the last milestone, with its fixes (the next three sections).
   On a build large enough to hide a repeat, run `/simplify` before it, so that the reviewers read the code that ships.
2. **The acceptance run comes second**, before the final report: every line of the plan's Verification on the final commit, the Acceptance line last, so that it proves what ships.
   A full-size line that already passed on that same commit is recorded from that run, not run again.

**Four things are never skipped where they apply**: the fresh reader, the security review, the acceptance run and, for a figure worked out by a rule, the outside source or the line saying none was reached.
Only the user's words or a signed decision drop one, never a proposed decision: a build that sizes itself down skips the review that would find its defects.

## Have it read

**A new `reviewer` agent reads the work before it is sent, served or called finished, so before the reply that hands it over**, whoever asked for the work: a project against its plan, the skills and its tools' current state, anything else against the request and its sources, for minutes or for hours as its size deserves.

- **Only the main session starts it**, and starts it even when told to do the work itself, which forbids passing the work on whole, not a second reader; a subagent that has this skill loaded returns its work marked unreviewed.
- **Give it the finished work, the plan or the request, and the sources**, never your conclusions, which it would tend to confirm.
  Put the rules in the brief where it may not read the skills' folders; a read that never saw them is reported as partial.
- **Where the build is deployed, scheduled, holds a credential or is more than one reader can take in**, that one reader also takes `${CLAUDE_SKILL_DIR}/references/check-a-project.md`.
- **Meanwhile the session runs `/code-review` for bugs**, its level typed, or it reuses the last one, and with `--include-pre-existing` where the whole project is under review, **and the security review** (`secure-project`, Review it), in a project that already existed only on what the work changed and what that reaches.
  One agent or tool goes to each question, never two to one.
- **Re-run each finding's evidence before you fix or report it** (open the line, run the command, redo the sum), since an agent's mistakes read as confidently as its catches; those of `claude-security` and of `/code-review`'s `ultra` level come already confirmed (code.claude.com/docs/en/code-review.md, 2026-12-31).
- **Only findings, or "no findings" said outright, show that a reader ran**, and the session, not the reader, writes what a check changes: an untick, a record's row.

A milestone gets this read only where `build-project`, Review a milestone early, says so.

## Have a page used

**A fresh `evaluator` uses each page or screen before it is shown as finished or put to use**, planned or not, since a builder grading its own page passes what it meant to build.
It judges use and the `reviewer` facts, and neither stands in for the other; a surface no evaluator saw, as most messages, commands and APIs, the reader judges too, by `design-interface`'s criteria, and says so.
`references/evaluate.md` has the brief, the rounds and how each kind of surface is judged; a change of a few words or one value needs only your own look.

## Fix what it found

**Fix the defects yourself, without waiting, worst first**, each with its siblings in every place they could be, and a bug with a regression test seen to fail before the fix and pass after.
A new `builder` may fix what one built.
Where the user asked only for a review or an audit, report and change nothing.

- **Settle a judgement call or a challenge that has a precedent or is cheap to undo**, and write it down (`build-project`, Write each call down).
  What is the user's (`work-alone`, What stays the user's) waits for their reply to the report, a change to a requirement or a signed decision above all.
- **Commit each fix on its own**, run every check again at the end (in a build the acceptance run is that second run), and bring `PLAN.md` and the README up to date.
- **Have the fixes read again before anything is called done**, a letter's as much as code's and whoever wrote the review: a new `reviewer` gets the fixes and the findings they answer, never your account of them.
  A fix to spelling, punctuation, layout or wording that moves no fact, amount or argument needs none.
- **That second look is the last**, unless it finds a fault that changes the result: fix that, have a third read it, and report what still fails.
  Anything smaller it finds is fixed and named in the report.

## Clear up

**One pass, after the last check passes and before the report**, by `references/clear-up.md`: leave no dead work in what ships and nothing of Claude's outside it.
Remove only what a note, a commit or a process's own start shows Claude made for this project, and list the rest.

## Hand it over

**What the user must read or decide comes first, in plain words, within one screen**; the detail follows, or stays in the records.
A letter or a page needs two lines: what was found and changed, and what they must settle.
A project's report goes in this order:

1. **Its state, in the first line**: finished, stopped early, or unreviewed where no review was made.
2. **What is theirs to decide.**
   First, as a question, each place where the result departs from something they said, never among the routine decisions; then the other questions and the proposed decisions.
3. **How to open it**: the command that starts it and its address, the folder of the last round's screenshots, and the deployed address once the deploy is allowed.
4. **What was proved and what was not**: each Verification line with the command that ran it and what it printed, both coverage levels with any uncovered branch named, and each check or step not run, with why, as "not run", never "should pass".
   Without that list the build is not reported complete.
5. **What the review found**, by what it would change: a wrong answer before a missing test, a missing test before a breach of style, and defects apart from judgement calls and challenges.
   Say what changed in behaviour, the calls made while fixing, and what was left, and why.
6. **What it cost**, from `costs.csv`, by stage and model, beside the estimate given before it started, and the size the job was given; and where each record is, with anything `DEPENDENCIES.md` gained since the plan.
