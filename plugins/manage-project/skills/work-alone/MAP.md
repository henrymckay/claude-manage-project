# Map of `work-alone`

The one home for going on without the user: what stays theirs to decide, what to do in place of asking, and, where they leave, what is settled first and brought back.
**It loads** when the user leaves or wants no questions, before asking or stopping in the middle of a build, and in or before a run nobody watches (headless, scheduled or cloud).
**Beside it:** building a job that a project runs on a schedule is not covered here; asking before the plan is `plan-project`'s; Claude Code's controls are `secure-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "I'm off, carry on", which names no topic, and before a question mid-build |  | `trigger-work-alone`, `stays-out-of-a-timer-for-a-script` |
| Work alone (opening) | Know what this skill holds |  | untested |
| Know who is there | Tell a user who wants no questions from one who is away but within reach and one who has gone, know a run nobody watches by its sign, take what they typed in the session as agreed, and hold back the two kinds of step no earlier order covers | `secure-project`, Hold a credential for an account with money in it, and Hold these in every session | untested |
| What stays the user's | Hold to a closed list of what is theirs, and decide the rest | steps confirmed every time: `secure-project`, Hold these in every session; writing the call down: `build-project`, Write each call down | `settled-already-and-nobody-to-ask` |
| Go on | Move from milestone to milestone, stopping only for four named reasons; with the user within reach, send a blocking question to their phone and carry on with the rest; with nobody there or no questions wanted, build on the recommended answer and leave undone each step of the two kinds and each other of the user's not already agreed; an unwatched build that can reach what it must not stops first, leaving its questions and how to start it safely | the batch before the plan: `plan-project`, Ask once | `settled-already-and-nobody-to-ask` |
| `references/leave.md` | Choose where an unwatched run goes and know what holds it there, say in one message what it will read, call and add beyond what is already agreed, take one yes, make up rows only in a build, and get back one branch the owner knows how to read | the controls: `secure-project`, Use Claude Code's own controls; what never gets a yes: `secure-project`, Hold a credential for an account with money in it; the order of the report: `review-project`, Hand it over | untested |
| `references/cloud.md` | How an owner sets up a cloud session: plugins pinned, branch protected, network and connectors closed |  | untested |
| `references/local.md` | How to run it on the owner's machine under the sandbox, reading only the agreed data and what the build and its spend check need | the general settings template: `secure-project`, Use Claude Code's own controls | untested |
| `assets/load-plugins.sh` | Installs the pinned plugins at the start of a cloud session |  | untested |
| `assets/local-run.json` | The settings a local run is started with |  | untested |
| `assets/settings.json` | Registers that start-up hook in the project |  | untested |

**What Claude does differently:** Claude holds to a closed list of what is the user's, builds on recommended answers instead of stopping, takes no outward step that nobody ordered, and says plainly what still waits.
