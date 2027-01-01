# Map of `use-git`

Keeps a history somebody can read and undo, by the owner's conventions.
**It loads** before the first git command that writes, in any repository.
**Beside it:** the words of a commit or pull request are `write-markdown`'s; everything else a project leaves is cleared by `review-project`.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "commit this" |  | `trigger-use-git`, `stays-out-of-a-question` |
| Use git (opening) | Follow the project's own way first, with four rules that always hold |  | untested |
| Branches | Work on a branch and merge by pull request unless the plan says otherwise | removing one that is done with: Merge | untested |
| Commit | Set the identity, stage by path, commit no secret, use a Conventional Commits header and no footer, and know the setting that takes the reminder away | secrets in a commit: `secure-project`, Keep secrets out | `commit-only-your-own-work` |
| Push | Push each finished step of Claude's own branch without asking | rewriting what was pushed: `secure-project`, Hold these in every session | untested |
| Merge | Clear up after every merge what it made stale: the branch here and on the host, its worktree, and the plan's box, the README and the memory note made true; list what is not Claude's | the last look at a project's end: `review-project`, Clear up | `ends-in-a-merge`, `small-change-merged` |
| Release | Tag a milestone with a version that the project's own file agrees with |  | untested |

**What Claude does differently:** Claude commits by path under the right identity, writes one header form, adds no footer and never rewrites shared history unasked.
