# Map of `review-project`

Decides whether a project is done: proof, one fresh review and its fixes, nothing left lying about, and a report that starts with what the user must decide.
**It loads** before a planned project is called finished, handed over or released, and for any review or audit the user asks for.
**Beside it:** a page, a letter or a tool needs one agent, `evaluator` for a screen and `reviewer` for the rest, which starts without this skill; finding a cause is the start-up list's; a live job's failure, upkeep and removal are `maintain-project`'s; a plugin's review is `review-plugin`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads before the reply that says "done" |  | untested |
| Review the project (opening) | Aim for proof, one fresh review and nothing left lying about |  | untested |
| Prove it | Give the proofs, each run or read this session, and say what was not checked | choosing checks beforehand: `plan-project`, Choose the checks; the safety proof: `secure-project`, `references/review.md` | untested |
| Finish a whole project | Review, clear up, run every line of the plan's Verification on the final commit, then report; only the user or a signed decision drops a review or that run | a project already live: `maintain-project`, Keep it running | untested |
| Have it read | Give the work to one fresh reader, never with the maker's reasoning, add `/simplify`, `/code-review` and the long list only where a missed fault would cost more, and treat silence as no review | model and effort: `choose-model`, Pick the model and effort | untested |
| Have a page used | Have a page used on screen by an `evaluator` before anyone relies on it, once unless it changes; alone for a single page, beside the `reviewer` in a whole project | what a good page looks like: `design-interface`; the brief and the rounds: `references/start-an-evaluator.md` | untested |
| Fix what it found | Mend each fault and its siblings everywhere, and have the fixes read again, but one that moves no fact, amount or argument | which findings are the user's: `work-alone`, What stays the user's | untested |
| Clear up | Before the acceptance run, leave nothing of Claude's behind but what ships, and list what it is not sure of | what a retired project leaves: `maintain-project`, `references/take-down.md`; deleting what is not Claude's: `secure-project`, Hold these in every session | untested |
| Hand it over | Report in one order: state, what is the user's to decide and any wish not met, how to open it, proof, cost | how a document reads: `write-markdown` | untested |
| `references/prove.md` | What the proof is for each kind of thing shipped, for a worked-out figure, and for what cannot be reached | the record row: `build-project`, Keep the records | untested |
| `references/start-an-evaluator.md` | What an evaluator is given, for how many rounds, and what happens to what still fails |  | untested |
| `references/evaluate.md` | How the evaluator screenshots, measures and judges a page, a command, an API, a README or a message | the criteria: `design-interface` | untested |
| `references/clear-up.md` | What goes, what stays and what is only listed |  | untested |
| `references/late-records.md` | How a project older than the three record files gets them, at its first review | the form of an entry: `build-project`, `references/records.md` | untested |
| `references/check-a-project.md` | The list for a whole project, read by the `reviewer` | safety: `secure-project`, `references/review.md` | untested |
| `scripts/shoot.py` | Takes the screenshots at each width and theme |  | untested |

**What Claude does differently:** Claude shows proof it ran this session, cannot waive the review by a decision of its own, looks for a fault's siblings, and clears up after itself.
