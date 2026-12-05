# whetstone work log

This is the running record of what’s been done on Whetstone. I’ll add to it whenever I make a code, product, or documentation change, so you can see what changed and why without digging through the files.

## current state

Whetstone is an early Python terminal app. It takes a `.py` file or folder, makes a short session from supported comparison and boolean changes, asks you to spot each changed line, then shows the result. For a folder, it picks usable files at random and skips common build and cache folders. It never executes the file. Results can be saved locally in SQLite.

There is no website or desktop app yet. The workspace started empty, so this pass created the project from scratch. The folder is not a Git repository.

## decisions so far

- Start with the planted-bugs drill on Python files, as in the original idea.
- Keep the first version small and local. It needs no external service or GPU.
- Use Python’s tokenizer for the first mutations. That lets Whetstone change code tokens without replacing the same text inside a string or comment.
- Do not execute the file being practiced on. The first grader checks the line number you enter; it does not run a test suite.
- Keep a local score history without storing source code.
- Keep the interface plain and focused on the file, the answer, and the result. The interface and copy should feel specific to Whetstone instead of using generic dashboard decoration.

## work completed

### idea and product direction

- Read the Whetstone idea: practice from your own code and writing, with planted bugs, rebuild-from-memory drills, and output prediction.
- Kept the first release focused on planted bugs in Python files in the terminal. The other drill types remain later possibilities.
- Talked through the visual direction. The user said there is no need for a website right now and asked for an interface without generic, templated choices.

### visual direction and references

- Looked at Dribbble references for code editors and code-learning apps.
- Looked beyond Dribbble at Mobbin and Refero for real product screens, Exercism for coding-practice flow, and Awwwards for complete websites. These are references only; no design was copied.
- Reviewed the TeneX article about signs of generic web design. The Dizains Web link could not be opened during that review.
- Captured the user's own checklist: generic copy, gradients used everywhere, repeated icon cards, unsourced numbers, vague “why us?” sections, missing concrete details, irrelevant imagery, and copy that could fit any company. One sign alone is not enough; the issue is a page full of choices without a reason.
- Applied that direction to Whetstone: make the interface reflect the real practice loop and avoid invented metrics, decorative progress, and generic feature cards.

### first implementation

- Added `pyproject.toml` for a Python 3.10+ package with no runtime dependencies.
- Added `src/whetstone/cli.py` with the first drill, token mutations, line-based scoring, and SQLite history.
- Added `src/whetstone/__main__.py` so the package can also be started with `python -m whetstone` after installation.
- Added `--no-history` to skip saving a result and `whetstone history` to review recent rounds.
- Added this README and the work log.

### 2026-12-05 terminal app update

- Reworked the command-line code so the functions and spacing are easier to follow. Kept names lowercase and direct, and rewrote the one code docstring in the same plain style.
- Added folder input. Whetstone scans for `.py` files, skips common build and cache folders, and picks a file that contains a supported token.
- Made the history screen handle a damaged or unreadable database with a short error instead of a traceback.
- Updated the README to explain file and folder input and corrected the current-limits section.
- The app has not been run, and no tests have been run.

### 2026-12-05 practice session and docs split

- Reworked the terminal flow into a session of five rounds by default, with `--rounds` to choose another count.
- Each round changes a different line in the session. Folder sessions can draw from more than one file.
- Invalid line-number input now asks again instead of ending the round.
- The session saves each completed round and gives a final score and time.
- Split the project docs: `docs/cli.md` covers commands and terminal behavior, `docs/app.md` covers purpose and implementation, and `docs/WORK_LOG.md` keeps the dated history.
- Shortened the README so it points to the right guide instead of repeating all the details.
- The app has not been run, and no tests have been run.

### 2026-12-05 docs organization

- Put the terminal guide, app overview, and work history in separate files under `docs/`.
- Kept the README as a short project entry point with links to those guides.
- The user asked for this split so each page has one job.

### 2026-12-05 documentation update

- Rewrote `README.md` with install steps, drill instructions, history behavior, project files, and current limits.
- Added `docs/WORK_LOG.md` to keep a readable record of product decisions, references, implementation work, and known gaps.
- Updated the log to cover the earlier idea discussion, design research, and terminal implementation.
- Removed wording about how the interface was made. The product copy and project documentation focus on Whetstone and the work it does.
- Going forward, add a dated log entry for every work session. Update the README whenever commands, behavior, or setup instructions change.

## current mutation behavior

Whetstone picks one occurrence of one of these tokens at random:

| Original | Changed to |
| --- | --- |
| `==` | `!=` |
| `!=` | `==` |
| `<` | `>=` |
| `<=` | `>` |
| `>` | `<=` |
| `>=` | `<` |
| `True` | `False` |
| `False` | `True` |

One line is used at most once in a session. A correct line is counted as caught. Whetstone reports the original and changed line after the answer. It does not yet check whether the mutation makes sense in context or whether the user's proposed fix passes tests.

## things to keep in mind

- Only `.py` files are supported.
- A file needs at least one supported token to make a drill. Folder input skips files that cannot be read or do not contain one.
- Folder input chooses a usable file at random; it does not yet let you pick one from a list.
- A session uses each target line once. The same kind of change may still appear more than once.
- A session has five rounds by default, or fewer if it runs out of usable lines.
- Scoring is currently about spotting the line, not repairing the code.
- Only the latest 12 attempts are shown, though the overall caught count includes all saved attempts.
- History stores a file's base name, not its full path or contents.
- I reviewed the code by reading it, but did not run tests or launch the app.

## possible next steps

These are ideas, not work that has already been done:

- Add more careful mutation types, such as swapped function arguments, while making sure each drill has a clear answer.
- Let someone choose a file from a folder instead of picking one at random.
- Let the user enter a fix and use the file’s own tests to grade it.
- Build a separate desktop app after the terminal version’s practice loop feels right.
- Add writing drills later, with rules that can explain exactly what was changed.

## update rule

Every time work is done, add a dated entry here describing what changed, why, and what was checked. Update the README too whenever the setup, commands, or behavior change. Keep the current limits honest and move completed ideas into the work log above.
