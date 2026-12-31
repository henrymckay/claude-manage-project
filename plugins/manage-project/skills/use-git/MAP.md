# Map of `use-git`

Keeps a history somebody can read and undo, by the owner's conventions.
**It loads** before the first git command that writes, in any repository.
**Beside it:** the words of a commit or pull request are `write-markdown`'s; clearing branches at the end is `review-project`'s.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "commit this" |  | untested |
| Use git (opening) | Follow the project's own way first, with four rules that always hold |  | untested |
| Branches | Work on a branch and merge by pull request unless the plan says otherwise | removing one that is done with: `review-project`, Clear up | untested |
| Commit | Set the identity, stage by path, use a Conventional Commits header and no footer, and know the setting that takes the reminder away | secrets in a commit: `secure-project`, Keep secrets out | untested |
| Push | Push each finished step of Claude's own branch without asking | rewriting what was pushed: `secure-project`, Hold these in every session | untested |
| Release | Tag a milestone with a version that the project's own file agrees with |  | untested |

**What Claude does differently:** Claude commits by path under the right identity, writes one header form, adds no footer and never rewrites shared history unasked.

Every row reads "untested" until whoever holds the tests fills in that column, since the one who wrote the text has not seen them.
