# Start an evaluator

The session that proved the work starts the `evaluator`, a new one each round, and waits for its report.
**Give it only what a stranger opening the product would have**, never the builder's account, since one told what to expect tends to find it:

- **what the surface is and where it is used**, in a line from the plan's Goal or the user's request, with the screen list or interface from the plan's Interface;
- **how to reach it**: the launch command and its port, the file, or the command to run;
- **the data it shows**, for a page made on its own, whose figures no other agent checks;
- **where the screenshots go**: `evaluation/round-<n>/` in the project, ignored by git.

**Fix the failures and have a new one look again, three rounds at most, two with no plan**, since a failure that has outlived that many fixes needs the user's choice more than another look.

- **Report each round**: the criteria passed and failed, what you changed and, where there is a plan, the round's cost from its own `costs.csv` row.
- **What still fails after the last** goes under the plan's Questions, or in the reply, with the evaluator's evidence and proposed change; the milestone is ticked unless the failure breaks a requirement.
- **A fix that would loosen another rule** is reported, not made.
