# whetstone work log

I use this page to keep track of what I’ve decided, built, and still need to do. I update it whenever I work on Whetstone, so I can see where the project stands without digging through the code.

## where I am now

I released Whetstone Alpha-0.1 on December 5, 2026. It’s an early Python terminal app. I can point it at a `.py` file or folder and get up to five rounds of planted changes. Whetstone asks me to spot each changed line, shows the original and changed code, and saves my score locally if I leave history on.

This is a start, not a finished app. I haven’t run it or its tests yet. There’s no desktop app or website.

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

- Dribbble code editor and code learning screens.
- Mobbin and Refero for real product screens and interaction patterns.
- Exercism for coding practice flow.
- Awwwards for complete website examples.
- The TeneX article about signs of generic web design. The Dizains Web link I shared wouldn’t open for me during the review.

I’m using these for reference, not copying their designs. The checklist and visual direction are in [the app guide](app.md).

## what I’ve built

### first terminal version

- Set up a Python 3.10+ package with no runtime dependencies.
- Added `whetstone path/to/file.py` and `python -m whetstone` as ways to start it.
- Added single-token changes for `==`, `!=`, `<`, `<=`, `>`, `>=`, `True`, and `False`.
- Used Python’s tokenizer so matching text in strings and comments stays untouched.
- Added line-number scoring and a local SQLite history.
- Added `--no-history` and `whetstone history`.

### terminal improvements

- Reformatted the CLI code and kept its names and docstring direct.
- Added folder input. Whetstone skips common build and cache folders and picks usable Python files at random.
- Changed one target line per round, with five rounds by default and `--rounds` to choose another count.
- Made invalid line-number input ask again. Each finished round is saved, then Whetstone shows a session score and time.
- Made the history screen show a short error if its database can’t be read.

### documentation

- Kept `README.md` short, as the project starting point.
- Put terminal commands in [cli.md](cli.md).
- Put the app purpose, implementation, and open work in [app.md](app.md).
- Kept this file as the running work log.
- Rewrote the docs in first person, as if I’m writing them myself.
- Removed third-person references and rewrote the README, CLI guide, app guide, and this log to use my voice throughout.

### December 5, 2026: Alpha-0.1 released

- Released Whetstone Alpha-0.1.
- Updated the README and this work log with the release date.
- Added a release heading near the top of the README so the date is easy to spot.

## how a round works

Whetstone finds supported tokens and groups them by line. It picks at most one change from each line in a session, prints a changed copy of the file with line numbers, then compares my answer with the line it changed. It shows me the original and changed line afterward.

Here are the changes it can make today:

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
- The changes are picked by token, not by whether they make sense in context.
- The grader checks the line I named. It doesn’t check whether I can fix the code or whether the fix passes my tests.
- I don’t have a clear view of the kinds of changes I tend to miss.
- There’s no editor integration, desktop app, or writing drill yet.
- I haven’t run the app or tests.

## what I want to work on next

- Choose a file from a folder instead of getting one at random.
- Make planted changes more meaningful in context.
- Let me enter a fix and use the file’s tests to grade it.
- Track the kinds of changes I catch and miss.
- Consider the desktop app after the terminal practice loop is solid.
- Add writing drills and output prediction later.

## keeping this current

Whenever I work on Whetstone, I add a dated note here with what changed and what I checked. I update the README when setup or commands change, and the CLI or app guide when their behavior or design changes.
