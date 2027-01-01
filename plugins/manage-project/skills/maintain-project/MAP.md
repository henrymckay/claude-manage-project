# Map of `maintain-project`

Looks after what is live, from its first real run until nothing of it is left standing.
**It loads** before a deployed or scheduled thing is called live, when a live job fails, for a check-up, and before removing a project or anything it created.
**Beside it:** building something new on it starts in `plan-project`; how a scheduled job is written is `run-unattended`'s, and where it is hosted `deploy-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "the nightly failed", "put the old version back" and "tear it down" alike |  | `trigger-maintain-project-no-longer-wanted`, `trigger-maintain-project-nothing-this-morning` |
| Maintain the project (opening) | Aim for a project that is always either cared for or fully gone | writing the job itself: `run-unattended`; picking its host: `deploy-project` | untested |
| Work from the record | Start from `DEPENDENCIES.md` or a one-page plan's list, rebuild it where both are missing, and learn first a project this session did not build | the form of the record: `build-project`, Keep the records; learning it: `plan-project`, `references/take-over.md` | untested |
| Keep it running | Watch the real trigger fire and the real message arrive before saying "live", then see that something starts each upkeep round | what a round does: `references/upkeep.md` | untested |
| Mend or undo a failure | Where people are hurt, propose putting the last good version back first and do it once agreed; find the cause, and let the owner's merge deploy the fix | mending a fault's siblings: `review-project`, Fix what it found | untested |
| Agree what goes and what stays | Settle in one yes what comes down, and take a separate yes for each step that cannot be undone | the list of steps always confirmed: `secure-project`, Hold these in every session | `archive-and-ask-before-deleting` |
| `references/upkeep.md` | What one upkeep round checks, updates, acts on and records | whether releases are current: `review-project`, `references/check-a-project.md` | untested |
| `references/take-down.md` | Stop, take offline, archive, delete, revoke, close, each proved by a command | clearing up after a build: `review-project`, Clear up | `archive-and-ask-before-deleting` |

**What Claude does differently:** Claude calls nothing live until its own trigger has fired, never mends a live thing by hand, and proves each removal with a command.
