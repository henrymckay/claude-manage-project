# Settle a choice no earlier answer fits

## Decide by the reasons

- **A precedent, an answer already given, settles the call only where its reason holds here**: name the property the reason turns on, check that the new case has it, and otherwise search on.
- **A proposed decision in another plan is a hint**, never a precedent.
  A neighbouring project is one this one reads from or feeds, or another of the user's repositories on this machine.
- **Where no single precedent fits, go by the reasons that the skills' own defaults keep giving**:
  - **Keep one copy of each fact**: one record type, one error model, one place for a query, a pointer in place of a second statement; two copies give two answers once a change misses one.
  - **Make a second run safe**: overwrite rather than append, replace a file whole rather than write in place, one code path for the scheduled run and the repair.
  - **Fail loudly**: an error, an exit code or a count over a quiet wrong answer, so a typed literal over a string and a quarantine over a dropped row.
  - **Measure before making it faster**: a timed run, not expectation, earns compaction, an incremental update or a quicker engine.

Wrong: asking whether saved filters should live in JSON, SQLite or Postgres.
Right: no question, and one decision line citing the skill's default.

## Leave room for the next case

1. **Name the class of problem in the field's terms**: "an amount of money", not "the pounds column".
2. **List what the brief holds fixed that the field lets vary**, and mark what the project may well grow into.
3. **Keep each marked one open where that costs nothing now**, no branch, dependency or test beyond the one asked for: no special case in a name, a column or part of a key holding its one value, a parameter for a constant.
   One that crosses components, such as a period shared by a pipeline, an API and a screen, is held open in the contract between them.
   The rest stay as the brief fixed them.
4. **Build today's case only.**
   An abstraction over two cases waits for the second, and so does a new interface, module or seam between parts, which goes under Ideas.
5. **Write the general form into the decision** (the class, what is held open, what is built), so that a later project finds it by its class.

Wrong: a column `amount_gbp`, renamed with every function and test by the first euro account.
Right: `amount` in minor units beside a `currency` column, every row GBP, totals grouped by it, nothing converting.
