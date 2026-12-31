# Judge a page in use

For the session that starts an `evaluator`, and for the evaluator itself.

## Start one

The session that proved the work starts it, a new one each round, and waits for its report.
**Give it only what a stranger opening the product would have**, never the builder's account, since one told what to expect tends to find it:

- **what the surface is and where it is used**, in a line from the plan's Goal or the user's request, with the screen list or interface from the plan's Interface;
- **how to reach it**: the launch command and its port, the file, or the command to run;
- **where the screenshots go**: `evaluation/round-<n>/` in the project, ignored by git;
- **the full path** of `${CLAUDE_PLUGIN_ROOT}/skills/review-project/scripts/shoot.py`.

**Fix the failures and have a new one look again, three rounds at most, two with no plan.**

- **Report each round**: the criteria passed and failed, what you changed and, where there is a plan, the round's cost from its own `costs.csv` row.
- **What still fails after the last** goes under the plan's Questions, or in the reply, with the evaluator's evidence and proposed change; the milestone is ticked unless the failure breaks a requirement.
- **A fix that would loosen another rule** is reported, not made.

## Take the screenshots

```bash
uv run --script <path>/shoot.py <url> <out>
```

On any Python from 3.12 it takes every screen at desktop and phone width, in light and dark, and prints any page error and any sideways scroll.
It moves between screens by the page's `data-view` controls and waits for its `data-ready` signal.

- **A page with no `data-ready`**, such as a single file opened by hand: set `READY=html` and pass its `file://` address, or the script waits 30 seconds for the signal and fails.
- **Light and dark** come from the browser's `color_scheme`, which a page follows by default, so the script never clicks the page's toggle.
- **Sideways scroll** is measured (`scrollWidth` against the window), since a full-page screenshot hides a page wider than the phone.
- **Playwright's headless shell goes in the project**, in a git-ignored folder, so that nothing lands in the user's caches or updates itself later; set the same variable when the script runs:

```bash
PLAYWRIGHT_BROWSERS_PATH=.browsers uv run --with playwright python -m playwright install --only-shell chromium
```

- **Where Playwright has no browser for the system**, such as macOS before 14, set `CHROME` to the installed Chrome's binary (`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` on a Mac): it runs headless with a throwaway profile and updates nothing.
- **Never install a browser at user or system scope**, nor through a package manager that updates it in place.

## Measure a page

- **Speed**: time a control with `performance.now()` from the click until `data-ready` returns to `1`, five times on the real data, and report the median; on a busy machine run a miss again before failing it.
- **Focus**: press Tab through the first screen and screenshot each stop, which shows a focus ring or its absence.
- **Contrast**: the design system's own colours pass by construction, so check only one the build added, against the surface it sits on.
- **Empty, stale and failed states**: force each where you can, by pointing the app at an empty or missing file in a scratch copy of the store, or by passing the staleness threshold with a stubbed clock.

## Judge another surface

- **A command-line tool**, from a scratch folder against a small real store: `--help` at the root and for each command, the everyday invocation in each output form, on a terminal and piped, two wrong ones (a bad option, a missing input), and the exit code of each.
- **An API**: its docs page, screenshotted, and a request to each route with good and bad parameters and a range past its page limit.
- **A README**: from a fresh clone in a scratch folder, its quick start run as written.
- **A message**: the preview of each kind, run against a fixed case, never a real send, which is an outward action.

The evidence for a command or an API is the transcript of that session, saved beside the screenshots.
