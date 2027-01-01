# Map of `review-project`

Decides whether a project is done: proof, one fresh review and its fixes, nothing left lying about, and a report that starts with what the user must decide.
**It loads** before the merge, install, release or report that ends a planned project, and for any review or audit the user asks for.
**Beside it:** a page, a letter or a tool needs one agent, `evaluator` for a screen and `reviewer` for the rest, which starts without this skill; finding a cause is the start-up text's; a live job's failure, upkeep and removal are `maintain-project`'s; a plugin's own review comes first, where an installed skill covers it.

| Section | What it gets Claude to do | Not here, but in | Tests | Words, at most |
|---|---|---|---|---|
| Description | Loads before the merge or the reply that ends a project |  | `trigger-review-project`, `stays-out-of-a-page-for-one`, `stays-out-of-an-ordinary-merge` | — |
| Review the project (opening) | Aim for proof, one fresh read and a report, give way to a method plugin the user or the project names, and learn first a project this session did not build | learning it: `plan-project`, `references/take-over.md` | untested | 90 |
| Prove it | Give the proofs, each run or read this session, the next few uses of a thing used again among them, and say what was not checked | choosing checks beforehand: `plan-project`, Choose the checks; the safety proof: `secure-project`, `references/review.md` | `figure-checked-against-something-else` | 260 |
| Finish a whole project | Take the finish as the plan's last milestone: review, clear up, run every line of Verification on the final commit, merge or release and clear up after it, then report; only the user or a signed decision drops a review or that run; a later change is proved on what it touches, and read only where it adds a surface, a rule for figures or an audience | a project already live: `maintain-project`, Keep it running; what goes after a merge: `use-git`, Merge | `ends-in-a-merge` | 350 |
| Have it read | Give the work to one fresh reader, once, never with the maker's reasoning: `evaluator` for a page, else `reviewer`; add the other, `/simplify`, `/code-review` and the long list only where a missed fault costs more, and ask for more effort for a sizeable job's reader | how to ask: `choose-model`, `references/set-a-model.md` | `have-someone-else-judge-the-page`, `kiln-ready-for-monday`, `review-before-calling-it-done` | 460 |
| Fix what it found | Mend each fault and its siblings everywhere, prove each fix, then have one new reader, once, read together all that changed a result or what the thing does, or touch money or safety | which findings are the user's: `work-alone`, What stays the user's | `look-again-after-fixing-a-review` | 280 |
| Clear up | Before the acceptance run, leave nothing of Claude's behind but what ships, and list what it is not sure of | what a retired project leaves: `maintain-project`, `references/take-down.md`; deleting what is not Claude's: `secure-project`, Hold these in every session | untested | 60 |
| Hand it over | Report in one order: state, what is the user's to decide and any wish not met, how to open it, proof, cost | how a document reads: `write-markdown` | untested | 290 |
| `references/prove.md` | What the proof is for each kind of thing shipped, for a worked-out figure, and for what cannot be reached | the record row: `build-project`, Keep the records | untested | — |
| `references/start-an-evaluator.md` | What an evaluator is given, and what happens to what it found |  | `have-someone-else-judge-the-page` | — |
| `references/evaluate.md` | How the evaluator screenshots, uses, measures and judges a page, a command, an API, a README or a message | the criteria: `agents/evaluator.md` | untested | — |
| `references/clear-up.md` | What goes, what stays and what is only listed |  | untested | — |
| `references/late-records.md` | How a project older than the three record files gets them, at its first review | the form of an entry: `build-project`, `references/records.md` | untested | — |
| `references/check-a-project.md` | The list for a whole project, read by the `reviewer` | safety: `secure-project`, `references/review.md` | untested | — |
| `scripts/shoot.py` | Takes the screenshots at each width and theme |  | untested | — |

**What Claude does differently:** Claude shows proof it ran this session, cannot waive the review by a decision of its own, looks for a fault's siblings, and clears up after itself.
