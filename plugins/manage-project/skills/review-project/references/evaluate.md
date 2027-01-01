# Judge a surface in use

For whichever agent judges the surface.
Where it saves to a file or a store, use a copy, so that nothing you type or run reaches the user's data.

## Take the screenshots

```bash
CHROME="<chrome>" uv run --script <path>/shoot.py <url> <out>
```

`<path>` is the `scripts` folder beside this file's own.
On any Python from 3.12 the script takes every screen at desktop and phone width, in light and dark, and prints any page error and any sideways scroll.
It moves between screens by the page's `data-view` controls and waits for its `data-ready` signal.

- **A page with no `data-ready`**, such as a single file opened by hand: set `READY=html` and pass its `file://` address, or the script waits 30 seconds for the signal and fails.
- **Light and dark** come from the browser's `color_scheme`, which a page follows by default, so the script never clicks the page's toggle.
- **Sideways scroll** is measured (`scrollWidth` against the window), since a full-page screenshot hides a page wider than the phone.
- **Use the Chrome already on the machine**: `<chrome>` is its binary (`/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` on a Mac).
  It runs headless with a throwaway profile and updates nothing.
- **Only where there is none, put Playwright's headless shell in the project**, in a git-ignored folder, so that nothing lands in the user's caches or updates itself later; when the script runs, leave `CHROME` unset and set the variable below:

```bash
PLAYWRIGHT_BROWSERS_PATH=.browsers uv run --with playwright python -m playwright install --only-shell chromium
```

- **Never install a browser at user or system scope**, nor through a package manager that updates it in place.

## Use the page

**Where it has anything to type or click, do what its reader would, by a Playwright script of your own**, since `shoot.py` only opens each screen: type an entry, click, press Enter, correct it, reload, and read what the page then says.

- **Start Chrome by its path, as `shoot.py` does**, and run the script from a scratch folder with `uv run --with playwright python <script>`.
- **Open only the page you were given, or your own copy of it**, never an address it links to or names.

## Measure a page

- **Speed**: time a control with `performance.now()` from the click until `data-ready` returns to `1`, five times on the real data, and report the median; on a busy machine run a miss again before failing it.
- **Focus**: press Tab through the first screen and screenshot each stop, which shows a focus ring or its absence.
- **Contrast**: check each text colour against the surface it sits on, or only those the build added where its design system's own were already checked.
- **Empty, stale and failed states**: force each where you can, by pointing the app at an empty or missing file in a scratch copy of the store, or by passing the staleness threshold with a stubbed clock.

## Judge another surface

- **A command-line tool**, from a scratch folder against a small real store: `--help` at the root and for each command, the everyday invocation in each output form, on a terminal and piped, two wrong ones (a bad option, a missing input), and the exit code of each.
- **An API**: its docs page, screenshotted, and a request to each route with good and bad parameters and a range past its page limit.
- **A README**: from a fresh clone in a scratch folder, its quick start run as written.
- **A message**: the preview of each kind, run against a fixed case, never a real send, which is an outward action.

The evidence for a command or an API is the transcript of that session, saved beside the screenshots.
