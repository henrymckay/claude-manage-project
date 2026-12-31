# Run the safety checks

- **Dependencies, in Python**: export the lock file to a temporary folder, so that nothing is left in the project, and audit that.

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
