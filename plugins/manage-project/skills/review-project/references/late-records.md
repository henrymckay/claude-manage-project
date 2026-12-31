# Give an older project its records

A project of the user's own that was built before `DEPENDENCIES.md`, `verification.csv` and `costs.csv` gets them at its first review, and the report says so.
What goes in each is in `build-project`'s `references/records.md`.

- **`DEPENDENCIES.md`** is rebuilt from the workflows, the host's secret listings, the plan's Runs on and each provider's console; its opening line says that it was, by which review and when.
- **`verification.csv`** starts at the review and the acceptance run, never back-filled from milestone notes, whose checks no longer exist to run again; the plan's notes stay as the earlier evidence.
- **`costs.csv`** starts with its header and the review's own row; the report names the stages whose transcripts are gone or were never totalled, rather than a row of guesses.
