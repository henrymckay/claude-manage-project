# Hold an upkeep round

A whole review of the project is `review-project`'s.

- **Check that what is live is what was merged**: the deployed version against the default branch, the last scheduled run and its result, and the way back the plan tried.
- **Update dependencies in one pull request a round**, with the suite and a real run passing.
- **Act on each date in the record before it comes**, not at the failure it causes: tell the owner of a credential nearing its rotate-by date, or an account nearing its tier's limit, with the step to take, since rotating a credential at its issuer is theirs.
- **Add what each check printed to `verification.csv`**, with the stage `review`, and any change to `DEPENDENCIES.md`, or both to the one-page plan that holds the project's records.
- **Where nobody uses the project any more**, propose taking it down.
