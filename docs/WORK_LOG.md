# whetstone work log

I use this page to keep track of what I’ve decided, what I’ve built, and what I still need to do. I update it whenever I work on Whetstone, so I can see where the project stands without digging through the code.

## where I am now

I released Whetstone Alpha-0.2 on December 6, 2026. It’s an early Python terminal app. You can point it at a `.py` file or folder, choose a file to practice, and get up to five rounds of planted changes. Whetstone asks you to spot each changed line and enter a fix. It can check that fix against the original or run a test command against a temporary copy. Local history tracks catches and misses by change type.

Whetstone is still an early app. The main features I planned for Alpha-0.2 are in place: file selection, context-limited changes, fix entry, optional test grading, and progress by change type. I’ve run the terminal app, but I haven’t run automated tests or made a separate app or website.

## the idea

I want to use my own code and writing to make practice drills with answers Whetstone already knows. My first ideas are:

- plant small mistakes for me to find
- hide a function or paragraph and ask me to rebuild it from memory
- ask me to predict a script’s output before I run it

I’m starting with planted changes in Python files in the terminal. My original concept note also points to the older practice of “bebugging” and the CodeOwnership pilot as related work.

## product and design decisions

- I’m keeping the first version local and small. It needs no external service or GPU.
- Whetstone doesn’t run or change my original file.
- The original score was based on whether I named the changed line. I can now enter a fix and optionally use my test suite to grade it.
- I want the screen to focus on the file, the drill, my answer, and the result.
- I don’t want generic copy, repeated decoration, unsourced numbers, or visuals with no connection to Whetstone. One common design choice on its own is fine; a page full of choices without a reason feels interchangeable.
- I don’t need a website right now.

## references I looked at

- I looked at Dribbble code editor and code learning screens.
- I looked at Mobbin and Refero for real product screens and interaction patterns.
- I looked at Exercism for coding practice flow.
- I looked at Awwwards for complete website examples.

I’m using these for reference, not copying their designs. I keep the checklist and visual direction in [the app guide](app.md).

## what I’ve built

### first terminal version

- I set up a Python 3.10+ package with no runtime dependencies.
- I added `whetstone path/to/file.py` and `python -m whetstone` as ways to start it.
- I added single-token changes for `==`, `!=`, `<`, `<=`, `>`, `>=`, `True`, and `False`.
- I used Python’s tokenizer so matching text in strings and comments stays untouched.
- I added line-number scoring and a local SQLite history.
- I added `--no-history` and `whetstone history`.

### terminal improvements

- I reformatted the CLI code and kept its names and docstring direct.
- I added folder input. Whetstone skips common build and cache folders, then lets me choose a usable Python file.
- I set each round to change one target line, with five rounds by default. I can use `--rounds` to choose another count.
- I made invalid line-number input ask again. Whetstone saves each finished round, then shows me a session score and time.
- I made the history screen show a short error if it can’t read the database.

### practice drill improvements

- I added a file picker for folders with more than one usable Python file.
- I used Python’s AST to limit planted changes to single comparisons and boolean values inside conditions.
- I added a fix step after each round. Without a test command, Whetstone checks the corrected line against the original.
- I added `--test-command` to run my project tests against a temporary copy with my correction applied.
- I added equality, ordering, and boolean change types to saved history, with caught and missed totals for each type.
- I kept the original project files out of the test run and added a 60-second test-command timeout.

### install scripts

- I added `scripts/install.sh`, `scripts/uninstall.sh`, and `scripts/update.sh`.
- I added `bin/whetstone`, a small launcher that runs the code from this project directly.
- I set the install script to put a link in `~/.local/bin` (or `$XDG_BIN_HOME`) and check for Python 3.10 or newer.
- My code edits take effect the next time I launch the command. The update script refreshes the command link; it doesn’t download code.
- I added [install.md](install.md) and updated the README, CLI guide, and app guide to explain setup, updates, and removal.
- I haven’t run the install script here because it writes the command link outside the project folder.
- I added a README walkthrough for cloning the published project and running the installer.
- I explained that the install script needs to ship with `bin/whetstone` and `src`; it can’t install Whetstone by itself.
- I left a repository URL placeholder in the walkthrough until I have a public repository address.
- I expanded the install guide with the clone, install, code update, link refresh, and uninstall steps.

### December 5, 2026: Alpha-0.1 released

- I released Whetstone Alpha-0.1.
- I updated the README and this work log with the release date.
- I added a release heading near the top of the README so the date is easy to spot.

### December 6, 2026: Alpha-0.2 released

- I released Whetstone Alpha-0.2 with folder file selection, context-limited changes, fix entry, optional test-command grading, and caught/missed history by change type.
- I updated the README and work log to describe the release and its current limits.
- I set the package and CLI version to `0.2.0`.

## how a round works

Whetstone finds supported changes inside conditions and groups them by line. It picks at most one change from each line in a session, prints a changed copy of the file with line numbers, and asks me to identify the changed line and enter a fix before showing me the original and changed lines.

These are the changes Whetstone can make today:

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

## what’s still missing

- Whetstone only handles Python files and supported comparisons or boolean values inside conditions.
- Whetstone only runs my test suite when I provide a test command. Otherwise, it checks my fix against the original line.
- I haven’t added editor integration or writing drills.
- I’ve run the terminal app, but I haven’t run automated tests.

## what I want to work on next

I’m close to finishing the current Alpha-0.2 plans. Before I set the next release scope, I want to review the current drill flow and decide what needs attention first.

I’m considering broader language support and a full-screen terminal interface. I’ve kept those ideas in local notes under `ideas/`, which is gitignored, so they are not part of the public roadmap or a promise for the next release. Writing drills, rebuild-from-memory drills, and output prediction are also future directions; I haven’t set their order or release dates.

## December 6, 2026: practice drill improvements

- I added folder file selection, context-aware mutations, correction entry, optional test-command grading, and change-type history.
- I updated the CLI and app guides to explain the new practice flow and its limits.

### documentation

- I kept `README.md` short, as the project starting point.
- I put terminal commands in [cli.md](cli.md).
- I put the app purpose, implementation, and open work in [app.md](app.md).
- I use this file as the running work log.

### documentation updates

- On December 5, 2026, I added an installation script walkthrough to the README.
- I expanded the install guide with the steps for cloning the project, installing Whetstone, getting code updates, and uninstalling it.
