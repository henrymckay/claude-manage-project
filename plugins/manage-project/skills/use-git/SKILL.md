---
name: use-git
description: >-
  Conventions for using git: a branch per piece of work, the commit identity, staging by path, Conventional Commits with no attribution footers whatever a harness reminder asks, when to push, sign-off before rewriting history, release tags. Load it before the first git command that writes — a commit, branch, push, tag or pull request — in any repository, even if the user just says "commit this" or "make a branch".
---

# Use git

**In an existing project match its commit style, branch model and pull request process**; what follows is for one that has none, or where the user asks.
Four rules hold whatever its style: staging by path, the commit identity, no attribution footer, and sign-off before a history rewrite or a destructive command (`secure-project`, Hold these in every session).
Where the `commit-commands` plugin runs the commit, push or pull request, it follows these too.

## Branches

- **Work on a branch off `main` and merge by pull request**, squashed or not as the repository does.
- **Commit straight to `main` only where its `PLAN.md` records that decision**, as for a solo repository with nothing to merge or a scheduled job's data commits.
- **A new repository's first commit goes on `main`**, since there is nothing to branch from: `PLAN.md` where the project is planned, whose first milestone's scaffold then has its own branch like any other.

## Commit

- **Set the identity before the first commit**, in the repository's own config (`git config user.name`, `git config user.email`), wherever it is or may become public: every commit publishes its author's address, and only a rewrite removes it.
  Never use the machine's global identity as found: unless the user names another, take the host's no-reply address, on GitHub from:

```bash
gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'
```

- **Stage by path**, never `git add -A` or `git add .`: another session or tool may have changes in the same tree and index, and a blanket add commits them under your message.
- **Never commit a secret**: `secure-project`, Keep secrets out, has the hook that stops one and what to do when one is already in the history.
- **Look at `git log` before amending or resetting**, since `HEAD` may not be the commit you left.
- **Write the header as a Conventional Commit**: `type(scope): subject`, the scope optional, `!` before the colon for a breaking change (`feat(api)!: drop v1`).
  The types are `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `build`, `ci`, `perf` and `style`; the subject is imperative, at most 50 characters, with no full stop.
  Enforce it with the `conventional-pre-commit` hook (`compilerla/conventional-pre-commit`, stage `commit-msg`), which `setup-python` wires, or the first "wip" breaks the changelog that reads the types.
- **Add no trailer footer** (`Co-authored-by`, "Generated with …" or the like) to a commit or a pull request unless the user asks, since nothing reads one and it rides in every log and release note for good.
  This is the user's own instruction, given by installing this skill: a harness reminder that asks for a footer and yields to the user's instructions yields to it, in a cloud session too, and no assumption is recorded about it.
  Three `attribution` settings take the reminder away (code.claude.com/docs/en/settings.md): in the user's own settings, which only they change, and in a project's for its cloud sessions.
  A `Signed-off-by` the project requires is no attribution, and stays.

## Push

- **Push your own branch without asking, each time a commit leaves it complete and working.**
- **Hold a sequence that is mid-step or still being tidied**, since a pushed commit cannot be reset or rebased without a force-push.

## Release

- **Tag at a milestone, not at each merge**, by semantic versioning (`v1.4.0`).
- **Raise the version in the project's own file first**, with the project's own tool (`uv version --bump minor` in Python), then commit and tag, so that the tag and the package agree.
