# Clear up after a project

Where this touches a file that ships, run that file's checks again.

- **Work from a note**: keep throwaway files in the session's own temporary folder, and note anything made outside it as it is made (a branch, a worktree, a process, a test table, an installed tool, a memory note).
- **Delete only what that note, a commit or a process's own start shows Claude made for this project**; list the rest, each with the command that would remove it.
  With nobody present only list whatever is in doubt.
- **Take out dead work**: code, options, files and packages the finished version no longer uses, and tries that were given up.
- **Delete Claude's own branches and worktrees once the host shows them merged**, the local branch first, with git's safe delete, then the host's copy; list an unmerged one, and in a cloud session, which cannot delete the host's copy, that too.
- **Stop each process Claude started by its own ID**, never by name.
- **Go through the memory notes kept for this project**: correct what is now wrong, join repeats, delete what the plan or a record now holds, and leave every other project's alone.
- **Never clear away** the plan, the records, the evidence a report points to, a fixture, stored data, or a stash or uncommitted change Claude did not make.

Then look (a clean `git status`, the branch list, the process list), and say in one line what was removed and what is left.
