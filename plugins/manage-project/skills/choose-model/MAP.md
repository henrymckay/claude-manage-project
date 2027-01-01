# Map of `choose-model`

Decides who does each piece of work, on which model and effort, and what it may cost.
**It loads** before work goes to any agent but this plugin's own three readers, before a project's estimate, and when the user names a limit.
**Beside it:** `reviewer`, `evaluator` and `plan-checker` start from their own descriptions; every other skill names only which piece of work it is.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads before work is given away and when money is named |  | `trigger-choose-model`, `stays-out-of-another-kind-of-model` |
| Choose the model (opening) | Treat every named model and tool as today's default, use the better one that has arrived, and hold two limits on money | an estimate, a limit or a ledger row: `references/costs.md` | untested |
| Do the work in the session | Hand work over only for one of five reasons |  | untested |
| Pick the model and effort | Give a judgement more than ordinary work gets, in relative words, work to what a project pins, and read today's names from the docs | how to set them, and when the strongest model is earned: `references/set-a-model.md` | untested |
| Hand work over | Brief a capable stranger without your theory, wait for the result, and check it before building on it | which kind of agent, and a milestone's builder: `references/pick-an-agent.md` | untested |
| Spend tokens well within a stage | Keep the conversation small and its output capped, since all of it is sent again each time |  | untested |
| Leave to the user | Suggest the settings only the user can change, and never assume they did |  | untested |
| `references/costs.md` | Estimate before spending, stop at a clean commit before a limit, and add one row a stage; read alone | the other two records: `build-project`, Keep the records | untested |
| `references/pick-an-agent.md` | The lightest kind of agent for a job, how a headless run keeps one alive, and how a milestone goes to a `builder` and is ticked only by the session that handed it over |  | untested |
| `references/set-a-model.md` | When a call earns the strongest model there is, and the traps in setting an agent's model and effort; read alone for a plan's challenge |  | untested |
| `scripts/costs.py` | Totals a session by stage and model, prices it from one dated table and checks a limit |  | `scripts/test_costs.py` |
| `scripts/test_costs.py` | Pins what the script must never get wrong |  | untested |

**What Claude does differently:** Claude keeps the work in one session unless a hand-over clearly pays, gives judgements the strongest help on offer that day, and stops before a limit instead of after it.
