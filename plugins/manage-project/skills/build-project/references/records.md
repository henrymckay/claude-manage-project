# The form of the records

`SKILL.md`, Keep the records, says what each file is for and when it is written; `costs.csv` has its form in `choose-model`'s `references/costs.md`.

## `DEPENDENCIES.md`

A link to the plan, then a section each for these, an entry a thing.
Write how a thing is removed when it is created, since that is when the command is known.
The plan's Runs on says what the design chose and this file what exists: where they disagree one is wrong, and the review checks one against the other.

- **Accounts and services**, the code host's own included, since the project dies with it — provider and service; the tier relied on and the limit that matters; the artefact that uses it; when it was opened; everything created there (repository, database, bucket, topic, schedule, token); its running cost at the usage read against that limit, and the date read; its spending cap, or none; the command or console step that removes it.
  Read the running cost from the provider's own usage or billing page once the artefact has run for a day, never from the plan, and again at every review, so that a service nearing the edge of its tier shows before it bills or stops.
  It stands here and never in `costs.csv`, since it is a bill per service, not per stage.
- **Credentials** — name; the scope it grants and on which account; the store it is kept in; what reads it; when it was created; its rotate-by date; where it is revoked.
- **Tools** — version; what needs it (the build, the run or a hook); the command that installed it.
- **Connectors, plugins and skills**, language servers included — marketplace, version or commit, and source repository; the hooks and servers it runs; what relied on it and for what; that the user installed it, at which scope and when, or that it was proposed and not installed.
  Every one the work relied on is listed, with the version `claude plugin list` shows, since a session on another machine has only this file to say what the build had loaded; a house plugin takes one line, with its own version or commit.
- **Packages** — not listed: the lock file lists them.

**A step the owner takes by hand** (a token, a secret, an install, an account or repository setting) is an entry too, with who took it and how it is undone, since a step nobody recorded outlives the project.

## `verification.csv`

- **Columns**: `command`, `commit` (the short hash it ran on), `date`, `line` (the Verification line's ID, `Acceptance` or `coverage`), `printed` (below), `result` (`pass`, `fail` or `not run`) and `stage` (the milestone, `review` or `acceptance`).
- **`printed`** holds the counts, on one line; for a figure worked out by a rule, the outside source and its value beside the project's, the value from memory and where to confirm it, or `not independently checked`.
- **Never edit a row**: a line's last row is what the project now shows, and the earlier ones say when that changed.
- **The start-up script looks for `review` in it** before it calls a finished project unreviewed.

## A project older than its records

One of the user's own gets them at its first review, and the report says so.

- **`DEPENDENCIES.md`** is rebuilt from the workflows, the host's secret listings, the plan's Runs on and each provider's console; its opening line says that it was, by which review and when.
- **`verification.csv`** starts at the review and the acceptance run, never back-filled from milestone notes, whose checks no longer exist to run again; the plan's notes stay as the earlier evidence.
- **`costs.csv`** starts with its header and the review's own row; the report names the stages whose transcripts are gone or were never totalled, rather than a row of guesses.
