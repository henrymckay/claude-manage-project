# Estimate, hold to a limit, record

Read alone; it needs nothing else of `choose-model`.
`<skill>` is this skill's folder, the one above this file's, and any Python from 3.12 runs the script where `uv` is absent.

## Estimate before spending

- **Give an estimate before sizeable work starts**, code or not, with the plan's batch or in the first reply: each stage's cost, and what would double it.
- **Base it on this project's `costs.csv`, or a like project's**, else on what will be read and written at today's prices.
- **Give it in the terms the user pays in**: on a subscription the share of the plan's allowance (`/usage`), with list-price dollars only as a proxy; on the API, dollars.
- **Check a price against the pricing page before quoting it** (platform.claude.com/docs/en/about-claude/pricing), since a release moves it.
- **A small job gives its cost** only where the user asked for it or set a limit.

## Hold to a limit

**A limit the user sets is fixed**: stop at a clean commit before passing it.
Never raise it, split the work to get under it or leave a check out to fit; those are the user's choices.
On stopping, report what is done, what is left and what the rest would cost.

Check spend as each stage closes, and before any step that could pass the limit:

```bash
uv run --script <skill>/scripts/costs.py --limit <dollars>
```

- **It prints which transcript it read and the spend so far**, and exits 0 within the limit and 1 once it is reached.
  Exit 3 means it found nothing to read, or a model it has no price for: the spend is unknown, which is no pass.
  It uses list prices whichever cloud served the model, and does not count the tenth more that another cloud's regional endpoint charges (the pricing page, 2026-12-31).
- **It reads one session**: for a job that spans several, take off the limit what `costs.csv` already holds.
- **A cloud session has no spend cap** (none in its docs, 2026-12-31), so there this check is the only brake.
- **A headless run takes `--max-budget-usd` as its backstop**, which spend can pass, so leave headroom.

**With no limit set, the estimate is what you report against**: say so as soon as spend passes it, and why.
With nobody present, stop at a clean commit at twice the estimate, and give such a run its `--max-budget-usd` too.

## Record what each stage cost

`/usage`, which the user runs, gives the session's cost and its share of the allowance; Anthropic's `session-report` plugin, where installed, the tokens, cache use and dearest prompts.
**The script is for what neither gives: the rows of `costs.csv`, one per stage and model, added as each stage closes**, so that the next estimate rests on evidence: the plan, each milestone, each judge and review, and last the main session.
Never total it by hand, which counts a response once for each block it holds.

```bash
uv run --script <skill>/scripts/costs.py --agent <id> --stage M2 --no-header >> costs.csv
```

- **`<id>` comes from the Agent tool's result**; `--agent session` totals the main session's own messages, which is also a small job's one-line figure; no `--agent` gives every stage at once; without `--no-header` it prints a new ledger's header.
- **An agent the main session started has a row of its own**, a judge included; one a subagent started counts in that subagent's, and a restarted one wherever its file lies.
  A build done in the session has one `session` row for all its milestones, since the script cannot split it.
- **The columns**, alphabetical as `store-data` keeps a stored table: `agents`, `cache_read`, `cache_write`, `dollars` (list price), `effort`, `input`, `model`, `output`, `session`, `stage`, `started`, `wall_minutes`.
  A ledger with rows no transcript backs, such as an eval's own total, adds `source` after `session`, saying where each figure came from; fill it into the script's rows by hand.
- **The transcript shows what served a stage**, not what a session was told.
  A row that ran at more than one effort shows each with its count: report it, and find the skill load that moved it.
- **Where a total looks wrong, check the fields the script reads**, since the transcript's form changes between releases, and set it beside `/usage`.
