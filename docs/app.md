# how I’m building whetstone

I use this page to describe what I want Whetstone to do, how the current version works, and what I still need to build.

## what I want it to do

I want Whetstone to make practice drills from code I already have. Since it knows what it changed, it can show me what I caught and what I missed.

I’m starting with planted mistakes in Python files in the terminal. I also want to add drills for rebuilding code from memory, predicting program output, and practicing with writing. I haven’t built those parts yet.

## how a session works today

1. I point Whetstone at a Python file or folder.
2. Whetstone parses the file and looks for supported comparisons and boolean values inside conditions.
3. It picks a target line and changes one token in a copy held in memory.
4. It prints the changed source with line numbers.
5. I enter the line I think changed.
6. I enter a corrected line, or skip the fix. Whetstone checks it against the original line or, if I provide a test command, runs my tests against a temporary copy of the project. It then shows me the original and changed lines.
7. Whetstone saves my result locally unless I turn history off, including the change type and whether I caught or fixed it.

Whetstone doesn’t write to my original file or run it. When I provide a test command, it runs against a temporary project copy.

## how I’ve put it together

- I use Python 3.10 or newer.
- I use the `ast` module to find comparisons and boolean values inside conditions. Python’s `tokenize` module keeps changes away from strings and comments.
- I use the standard library’s `argparse` module to handle commands and options.
- I use the standard library’s `sqlite3` module to store my score history.
- I don’t have any runtime package dependencies.
- I use `scripts/install.sh`, `scripts/update.sh`, and `scripts/uninstall.sh` to manage the terminal command.

I keep the terminal app in `src/whetstone/cli.py`. The `bin/whetstone` launcher points Python at that source, so I don’t have to reinstall after editing the code. The install scripts link the launcher into `~/.local/bin`. I explain the setup in [the install guide](install.md).

## visual and writing direction

I want the terminal screen to stay focused on the file, the code, my answer, and the result. The copy should sound like Whetstone. I’ll only add progress details or interface pieces when they help me practice or understand a result.

I keep the references and design notes in [the work log](WORK_LOG.md).

## where I am now

Whetstone is still an early app, not a finished product. It has multi-round sessions, context-limited comparison changes, file selection, fix entry, optional test-command grading, line-based scoring, and local history grouped by change type. I’ve run the terminal app, but I haven’t run automated tests. There’s no interface beyond the current terminal flow or a website.

The current grader can tell whether I spotted the changed line. Without a test command, it checks my fix against the original line; with one, it runs the tests against a temporary project copy. That still doesn’t prove I understand the code. I haven’t added editor integration or writing drills yet.

## what I want to build next

- I want to make the drill flow and mutation choices more useful.
- I want to improve how I review my history and progress.
- I want to add writing drills and output prediction later.
