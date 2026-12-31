# Map of `work-alone`

The one home for going on without the user: what stays theirs to decide, what to do in place of asking, and, where they leave, what is settled first and brought back.
**It loads** once a plan's questions are answered and the build begins, before a question in the middle of a build, when the user leaves or wants no questions, and before a headless, scheduled or cloud run.
**Beside it:** jobs a project runs on a schedule are `run-unattended`'s; asking before the plan is `plan-project`'s; Claude Code's controls are `secure-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "I'm off, carry on", which names no topic, and before a question mid-build |  | untested |
| Work alone (opening) | Know which safeguards are enforced, which are only text and which are the owner's step | the controls themselves: `secure-project`, Use Claude Code's own controls | untested |
| What stays the user's | Hold to a closed list of what is theirs, and decide the rest | steps confirmed every time: `secure-project`, Hold these in every session; writing the call down: `build-project`, Write each call down | untested |
| Go on | Move from milestone to milestone, stopping only for four named reasons; with nobody there, build on the recommended answer and leave every outward step undone | the batch before the plan: `plan-project`, Ask once | untested |
| `references/leave.md` | Say in one message what an unwatched run will read, call and add, take one yes, check what is in reach, and hand back one branch, called unreviewed until it is | what never gets a yes: `secure-project`, Hold a credential for an account with money in it; the order of the report: `review-project`, Hand it over | untested |
| `references/cloud.md` | How an owner sets up a cloud session: plugins pinned, branch protected, network and connectors closed |  | untested |
| `references/local.md` | How to run it on the owner's machine under the sandbox, on agreed data only | the general settings template: `secure-project`, Use Claude Code's own controls | untested |
| `assets/load-plugins.sh` | Installs the pinned plugins at the start of a cloud session |  | untested |
| `assets/local-run.json` | The settings a local run is started with |  | untested |
| `assets/settings.json` | Registers that start-up hook in the project |  | untested |

**What Claude does differently:** Claude holds to a closed list of what is the user's, builds on recommended answers instead of stopping, takes no outward step with nobody there, and says plainly what still waits.

Every row reads "untested" until whoever holds the tests fills in that column, since the one who wrote the text has not seen them.
