---
name: maintain-project
description: >-
  Looking after a project once it is made: taking it down with nothing left running, billing or able to sign in, its first real run watched, a failure traced and mended or put back, updates and check-ups. Load it before shutting down, retiring or deleting a project or anything it created, before a deployed or scheduled thing is called live, when a live job fails, and for a check-up — even if the user just says "shut it down" or "it failed again".
---

# Maintain the project

Looks after what is live, from its first real run until it is off every account it touched, with nothing worth keeping lost and nothing left that still runs, bills or can sign in.
Follow the project's own upkeep and teardown notes where it has them; the rules in bold hold either way.

## Work from the record

**Work from the record, `DEPENDENCIES.md` or the list in a one-page `PLAN.md`, never from memory**, for an upkeep round and a mend as much as for a teardown.
Without either, build the list first from the repository, its workflows, each host's own listing, the keychain and the scheduler, and show it before removing anything.

**Learn first a project this session did not build** (`plan-project`'s `references/take-over.md`), for a check-up, a mend or a teardown.
Only putting the last good version back, where people are being hurt, comes before it.

## Keep it running

- **Nothing is called live until its own trigger has fired by itself and its message has reached a person**: a run by hand proves neither.
- **Then hold an upkeep round as often as its plan says**, monthly where that says nothing, and whenever a run fails (`references/upkeep.md`); a security advisory is updated for at once.
- **Something has to start each round**, or a credential expires unseen: where the plan names no scheduled task, calendar entry or reminder, propose one, with its line in the record.

## Mend or undo a failure

- **Where people are being hurt by it, propose first to put the last good version back**, by the host's own way back, taken from its docs, and, since it is a deploy, do it on the owner's yes, unless already agreed (`work-alone`, Know who is there); with nobody there to agree, prepare it and open the report with it.
  Then look for the cause.
- **Read the failure from the job's own output**, which the owner or a session they start does.
- **Change nothing else by hand on the host**: propose the fix as a pull request with the failing case as a test, and the owner's merge deploys it.
- **Try a restore into a scratch copy**, never over the live data.

## Agree what goes and what stays

- **The plan's Teardown line says what is kept**; where it does not, ask, recommending the plan, the records and every store's data.
- **One yes covers the steps that can be undone, together**: a schedule disabled, a service paused, a page taken down that a redeploy restores.
- **Each step that cannot be undone needs its own yes when it is reached**, naming the thing and what it holds: deleting a store, a bucket, a repository or an account, or revoking a credential.
- **An account the owner uses for anything else** is never closed.
- **With nobody present, remove only what is already agreed (`work-alone`, Know who is there) and one step undoes**: the rest goes in the report as a list.

Read `references/take-down.md` before the first step.
