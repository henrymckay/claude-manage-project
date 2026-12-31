# Set up a cloud session nobody watches

The owner's set-up, done once before the first such run; `leave.md` says what the run is given and what it brings back.
How a session starts, what machine it gets and what that can reach move with each release: read code.claude.com/docs/en/claude-code-on-the-web.md and cloud-environments.md first.
By default nothing of the owner's machine is in reach; a computer connected to the session is.
It counts against the subscription's usage limits and has no spend cap of its own, so check spend during the run (`choose-model`'s `references/costs.md`).
Scheduled tasks are a research preview, and their runs start in auto mode, which "does not guarantee safety" (code.claude.com/docs/en/routines.md).

## Load the plugins from a reviewed commit

For an attended session, adding the plugins to the claude.ai account is simpler, and they load by themselves.
A run nobody watches gets them from a pinned commit, by a start-up hook, since a cloud session installs none that a repository's `enabledPlugins` names.

1. **Copy `assets/load-plugins.sh` into the project's `.claude/hooks/` and merge `assets/settings.json` into its `.claude/settings.json`**, on the default branch, and fill in the placeholders.
   The template's `enabledPlugins` load nothing alone: the install writes the same lines back, so with them the file stays unchanged.
2. **Pin the marketplace by the full SHA of a commit you have reviewed, and by nothing else**, so that a moved tag or branch cannot change what runs.
   The commit stays on a branch or tag of its repository, or the add fails and nothing loads.
   A plugin listed from a repository of its own needs a full SHA in that list too, or the hook refuses it.
3. **Move the pin only after reading the diff between the two commits**, since the plugins' hooks run as commands in every session.

On a failed step the hook puts back what it changed and prints a line telling the session to stop.
Some failures print nothing: a session given two repositories, or a thread in a claude.ai project, runs no hook from the repository at all, and a plugin that installs may still not load in that session; hence the prompt's opening line in `leave.md`.

## Protect the default branch

- **Use the form that binds the session**: a ruleset with an empty bypass list, or a classic rule with "Do not allow bypassing the above settings".
  GitHub applies a rule to the access the owner connected, and a classic rule exempts administrators by default.
- **It needs a public repository, or a paid GitHub plan for a private one.**
- **It stops a direct push, not a pull request the session opens and merges itself**: only auto mode's default block on merging an unapproved one stands against that.
  The session's git proxy refuses tags and branch deletions, but limits no branch a push updates (cloud-environments.md, GitHub proxy).
- **Before the first run, have one push to the default branch from a cloud session refused**, and record it in `DEPENDENCIES.md`.

## Close the network and the secrets

- **Keep the network at Limited**, its default, and add a host the data needs to the environment's list rather than open it to Full.
  Limited is no exit control: its default list includes cloud storage and `gist.github.com`, so a private repository's code can leave by it, unless "Allow package managers" is cleared, which leaves only the hosts you list, plus GitHub through its proxy.
- **Give a key the run needs as a network secret** of the environment, which the proxy attaches to requests for the listed hosts without the session seeing it; never as an environment variable, which anyone using the environment can read.
- **Keep secrets from the branch's CI**: GitHub withholds them only from a workflow triggered from a fork, so one the session edits runs on its own branch with the repository's secrets.
  Put a deploy's in a GitHub environment whose deployment branches allow the default branch alone; on GitHub Free those exist for public repositories only (docs.github.com, Deployments and environments, 2026-12-31).
- **Put the CI workflow on the default branch before the first run**, so that CI runs what the owner wrote.

## Read the branch

The owner reads these first, against the default branch; for a first build, the whole workflow:

- `.github/workflows/`;
- tests removed, skipped or loosened;
- coverage and other thresholds, and tool configuration;
- `.claude/`, `CLAUDE.md`, `.pre-commit-config.yaml` and the build files, which run on their machine, or in CI with its secrets, once the branch is checked out or pushed.
