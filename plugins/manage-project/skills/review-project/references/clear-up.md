# Clear up after a project

In a build the acceptance run follows and proves what is left; anywhere else, where this touches a file that ships, run that file's checks again.

- **Delete only what the note the build kept (`build-project`, Build it), a commit or a process's own start shows Claude made for this project**; list the rest, each with the command that would remove it.
  With nobody present only list whatever is in doubt.
- **Take out dead work**: code, options, files and packages the finished version no longer uses, and tries that were given up.
- **See that no merged branch or worktree of Claude's is left** (`use-git`, Merge), and look again after the last merge.
- **Stop each process Claude started by its own ID**, never by name.
- **Go through the memory notes kept for this project**: correct what is now wrong, join repeats, delete what the plan or a record now holds, and leave every other project's alone.
- **Never clear away** the plan, the records, the evidence a report points to, a fixture, stored data, or a stash or uncommitted change Claude did not make.

Then look (a clean `git status`, the branch list, the process list), and say in one line what was removed and what is left.
