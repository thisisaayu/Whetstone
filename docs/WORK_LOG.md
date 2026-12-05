# whetstone work log

I use this page to keep track of what I’ve decided, what I’ve built, and what I still need to do. I update it whenever I work on Whetstone, so I can see where the project stands without digging through the code.

## where I am now

I released Whetstone Alpha-0.1 on December 5, 2026. It’s an early Python terminal app. You can point it at a `.py` file or folder and get up to five rounds of planted changes. Whetstone asks you to spot each changed line, then shows you the original and changed code. It saves your score locally unless you turn history off.

I’m at the beginning, and Whetstone isn’t finished. I haven’t run it or its tests yet, and I haven’t made a desktop app or website.

## the idea

I want to use my own code and writing to make practice drills with answers Whetstone already knows. My first ideas are:

- plant small mistakes for me to find
- hide a function or paragraph and ask me to rebuild it from memory
- ask me to predict a script’s output before I run it

I’m starting with planted changes in Python files in the terminal. My original concept note also points to the older practice of “bebugging” and the CodeOwnership pilot as related work.

## product and design decisions

- I’m keeping the first version local and small. It needs no external service or GPU.
- Whetstone doesn’t run or change my original file.
- The first score is based on whether I name the changed line. My own test suite isn’t used yet.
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
- I added folder input. Whetstone skips common build and cache folders, then picks usable Python files at random.
- I set each round to change one target line, with five rounds by default. I can use `--rounds` to choose another count.
- I made invalid line-number input ask again. Whetstone saves each finished round, then shows me a session score and time.
- I made the history screen show a short error if it can’t read the database.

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

## how a round works

Whetstone finds supported tokens and groups them by line. It picks at most one change from each line in a session, prints a changed copy of the file with line numbers, then compares my answer with the line it changed. It shows me the original and changed line afterward.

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

- Whetstone picks a file at random when I give it a folder. I can’t choose from a file list yet.
- Whetstone picks changes by token, not by whether they make sense in context.
- The grader checks whether I named the right line. It doesn’t check whether I can fix the code or whether the fix passes my tests.
- I don’t yet have a clear view of the kinds of changes I tend to miss.
- I haven’t added editor integration, a desktop app, or writing drills.
- I haven’t run the app or its tests.

## what I want to work on next

- I want to choose a file from a folder instead of getting one at random.
- I want planted changes to make more sense in context.
- I want to enter a fix and use the file’s tests to grade it.
- I want to track the kinds of changes I catch and miss.
- I’ll consider a desktop app after the terminal practice loop feels solid.
- I want to add writing drills and output prediction later.

### documentation

- I kept `README.md` short, as the project starting point.
- I put terminal commands in [cli.md](cli.md).
- I put the app purpose, implementation, and open work in [app.md](app.md).
- I use this file as the running work log..

### documentation updates

- On December 5, 2026, I added an installation script walkthrough to the README.
- I expanded the install guide with the steps for cloning the project, installing Whetstone, getting code updates, and uninstalling it.
