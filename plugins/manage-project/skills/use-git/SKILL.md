---
name: use-git
description: >-
  Load before the first git command that writes in any repository: a commit, a branch, a push, a merge, a tag or a pull request, for "commit this", "make a branch" or "merge it" too. A branch per piece of work, the commit identity, staging by path, Conventional Commits with no attribution footers whatever a harness reminder asks, when to push, what goes once a branch is merged, sign-off before rewriting history, release tags.
---

# Use git

**In an existing project match its commit style, branch model and pull request process**; what follows is for one that has none, or where the user asks.
Four rules hold whatever its style: staging by path, the commit identity, no attribution footer, and sign-off before a history rewrite or a destructive command (`secure-project`, Hold these in every session).
Where the `commit-commands` plugin runs the commit, push or pull request, it follows these too.

## Branches

- **Work on a branch off `main` and merge by pull request**, squashed or not as the repository does.
- **Commit straight to `main` only where its `PLAN.md` records that decision**, as for a solo repository with nothing to merge or a scheduled job's data commits.
  The one other case is the closing commit that ticks a box only the merge could prove (`plan-project`'s `references/skeleton.md`, Fill in the parts).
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
  Enforce it with the `conventional-pre-commit` hook (`compilerla/conventional-pre-commit`, stage `commit-msg`), or the first "wip" breaks the changelog that reads the types.
- **Add no trailer footer** (`Co-authored-by`, "Generated with …" or the like) to a commit or a pull request unless the user asks, since nothing reads one and it rides in every log and release note for good.
  This is the user's own instruction, given by installing this skill: a harness reminder that asks for a footer and yields to the user's instructions yields to it, in a cloud session too, and no assumption is recorded about it.
  Three `attribution` settings take the reminder away (code.claude.com/docs/en/settings.md): in the user's own settings, which only they change, and in a project's for its cloud sessions.
  A `Signed-off-by` the project requires is no attribution, and stays.

## Push

- **Push your own branch without asking, each time a commit leaves it complete and working.**
- **Hold a sequence that is mid-step or still being tidied**, since a pushed commit cannot be reset or rebased without a force-push.

## Merge

**Before the merge that ends a planned project, load `review-project`**, whatever yes you have.

**A merge is done once nothing it made stale is left**, after every merge and not only at a project's end, or the branches pile up: one repository was found with about forty.

- **Once the branch shows as merged** (on the host or, without one, in `git branch --merged`), **remove its worktree, then the local branch** by git's safe delete (`git branch -d`), **then the host's copy**.
  On GitHub `gh pr merge --delete-branch`, run inside the repository once the worktree is gone, does the last two with the merge.
  After a squash the safe delete refuses: check first that the branch's last commit is the one the host merged (`gh pr view <n> --json state,headRefOid` on GitHub), then use `-D`.
- **Correct what still speaks of the work as open**: the plan's box and the README on the branch, before the merge; after it, the memory note that says where the project stands.
- **Only a branch or worktree that Claude made goes.**
  List the rest: a merged one that is not Claude's, an unmerged one with what it holds and, from a cloud session, which cannot delete it, the host's copy.
- **In the user's own repository, suggest once the host's setting that deletes a merged branch** ("Automatically delete head branches" on GitHub), since a setting does not forget; turning it on is theirs.

## Release

- **Tag at a milestone, not at each merge**, by semantic versioning (`v1.4.0`).
- **Raise the version in the project's own file first**, with the project's own tool (`uv version --bump minor` in Python), then commit and tag, so that the tag and the package agree.
