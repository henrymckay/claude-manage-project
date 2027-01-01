# Check a project's safety

Read alone; only the class table is in `SKILL.md`, Decide where each class may go.

- **At a milestone that changes a lock file, and in every review**: audit the locked dependencies for known vulnerabilities.
- **At the end of every build or review that touches a credential, an outside call, a served surface or a class boundary**, and on a milestone's branch where `build-project` says so: run a security review; a milestone's security fixes get a new reader.
- **In every review**:
  - scan the whole history for secrets, which the commit hook cannot do for what came before it;
  - every input and output has a class, and every destination is allowed for it;
  - every credential is read-only or covered by a decision;
  - every input that may carry instructions is marked untrusted, and every outside plugin was vetted;
  - the plan has a Threat model line where the project holds a credential or data that is not public;
  - no run nobody watches is given what `work-alone`'s `references/leave.md` withholds.

**A finding is a defect** when it breaks the class table or a decision, and a question for the user when it needs a class or a decision the plan lacks.

## Run the checks

- **Dependencies, in Python**: export the lock file outside the project, and audit that.

```bash
uv export --format requirements-txt --no-emit-project --output-file "$TMPDIR/requirements.txt"
uvx pip-audit --requirement "$TMPDIR/requirements.txt" --disable-pip
```

- **Dependencies, in a front end**: `npm audit` on its `package-lock.json`.
- **Secrets in the history**: `gitleaks git`.
- **The security review**: the `claude-security` plugin where it is installed, since independent agents try to disprove each finding and it falls back to the local `main` where there is no remote.
  Its scan waits for a person to confirm its time and cost, so a run nobody watches takes the built-in `/security-review`, as does a machine without the plugin.
- **Where the built-in one cannot run**, since it needs an `origin` remote to compare with, read the surface by hand: each input that reaches a path, a query or a shell, the bind address, the `Host` and `Origin` checks, every write and every outside call.
  Say in the report that it could not run.
