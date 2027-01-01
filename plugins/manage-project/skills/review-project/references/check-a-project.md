# Check a whole project

For the one `reviewer` given a whole project.
Leave bugs and the security review to the session, any screen to its `evaluator`.

## Set the standard

**Judge against the plan and the project's conventions, never taste.**

- **From the plan**: its requirements, its decisions and its Not yet.
  Without one, take the goal from the README and the conversation, skip the checks against the plan, and say so.
- **Invoke each skill the code falls under, and read the project's own `CLAUDE.md`, before judging.**
- **In an existing project the standard is its own conventions**, and the skills only where it follows them, has none or is being rewritten.
  A convention of its own that causes a fault is a finding; a house rule it never adopted is not.
- **A rule broken under a `PLAN.md` decision that names the skill is no defect.**

**Give each finding** an ID, its evidence (a file and line, or a command and its output) and the requirement, rule or source it breaks, quoted.

- **One that cites none is a preference**: label it so, or drop it.
- **A challenge is neither defect nor preference**: a skill's default or a recorded decision that evidence shows fits this project badly (a measurement, current docs, a comparable tool, its standing since it was picked).
  Report it with that evidence and a proposed change.

## Check the work against the plan

- **Every requirement is built**, and cited by a check in Verification; one nothing cites is unbuilt until shown otherwise.
- **Every decision is honoured**, and nothing in Not yet has been built.
- **Every ticked milestone is true**: run its check, and name one that fails, to be unticked.
- **No structure is built ahead of its requirement**, but for a name, key or parameter a decision records as held open.
- **Open holds nothing stale**: no assumption the code has settled, no question already answered.

## Run it

- **Every command or endpoint, against real input**: read the counts, not the exit code.
- **Each performance requirement**: time and memory, on input of the size the plan gives.
  With no such budget, time the real surface and flag only what is slow at its real input size, profiling before naming a cause.

## Check the tests and tools

- **The whole suite passes**: run all of it once, with coverage and with deprecations as errors (for `pytest`, `-W error::DeprecationWarning` beside the coverage options), and read every failure and warning.
- **Branch coverage holds at both levels**, from that run: every core branch, and a floor for the whole that only rises.
  See that the report shows the package's import lines as run before trusting its number, and read which branches are uncovered: a high percentage over tests that assert nothing is a finding.
- **Each fixture can show the failure its test looks for**, and each library default the project overrides is pinned by a test of its effect.
- **It uses the latest stable version of its language**, in what it requires and in the syntax that allows.
- **Its dependencies are at their current releases**: `uv tree --outdated --depth 1` under `uv`, `npm outdated` in each TypeScript package; read the changelog before recommending a major upgrade.
- **Nothing its makers have retired is in use**, which that run shows for its libraries.
  A tool, or a pre-commit revision, that only differs from an installed skill's pick is a finding where that skill is the project's standard.

## Check what is written down

- **There is a README, and it matches the code and the plan**, or, for a tool only its one user runs with nothing to set up, its use stands at the top of its plan: run its commands as written, and check each claim about an outside tool against that tool's current docs.
  A section on something a decision removes, proposed or signed, is a finding even while the thing still exists.
- **The project's `CLAUDE.md` is current**: no stale path or command, no default Claude follows anyway, nothing a skill contradicts.
- **Judge both whole by `write-markdown`**, for length and order too.
- **`DEPENDENCIES.md` is true**: it lists every secret the code, its workflows and its settings read, every host, every tool the README's setup installs, and every connector, plugin, skill and language server relied on, and nothing that has gone.
  Each plugin is at the version `claude plugin list` now shows, and was vetted.
- **Each account's running cost and usage**, read again from the provider and never from the plan, is inside the tier the plan relied on; a service near or past its limit is a finding.
- **The last row of `verification.csv` for each check agrees with this review's own run**, which the session appends with the stage `review`, with any change to `DEPENDENCIES.md`.
