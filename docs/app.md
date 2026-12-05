# how I’m building whetstone

I use this page to describe what I want Whetstone to do, how the current version works, and what I still need to build.

## what I want it to do

I want Whetstone to make practice drills from code I already have. Since it knows what it changed, it can show me what I caught and what I missed.

I’m starting with planted mistakes in Python files in the terminal. I also want to add drills for rebuilding code from memory, predicting program output, and practicing with writing. I haven’t built those parts yet.

## how a session works today

1. I point Whetstone at a Python file or folder.
2. Whetstone looks for comparison and boolean tokens it knows how to change.
3. It picks a target line and changes one token in a copy held in memory.
4. It prints the changed source with line numbers.
5. I enter the line I think changed.
6. I see the answer, and Whetstone saves my result locally unless I turn history off.

Whetstone doesn’t write to my original file or run it.

## how I’ve put it together

- I use Python 3.10 or newer.
- I use Python’s `tokenize` module to find supported tokens without changing strings or comments.
- I use the standard library’s `argparse` module to handle commands and options.
- I use the standard library’s `sqlite3` module to store my score history.
- I don’t have any runtime package dependencies.
- I use `scripts/install.sh`, `scripts/update.sh`, and `scripts/uninstall.sh` to manage the terminal command.

I keep the terminal app in `src/whetstone/cli.py`. The `bin/whetstone` launcher points Python at that source, so I don’t have to reinstall after editing the code. The install scripts link the launcher into `~/.local/bin`. I explain the setup in [the install guide](install.md).

## visual and writing direction

I want the terminal screen to stay focused on the file, the code, my answer, and the result. The copy should sound like Whetstone. I’ll only add progress details or interface pieces when they help me practice or understand a result.

I keep the references and design notes in [the work log](WORK_LOG.md).

## where I am now

I’m still at the start, and Whetstone isn’t finished. It has multi-round sessions, basic token changes, line-based scoring, and local history. I haven’t run the app or its tests yet, and I haven’t made a desktop app or website.

The current grader can tell whether I spotted the changed line, but it can’t tell whether I understand the code or can repair it. Whetstone picks token changes based on syntax, not context. I haven’t added a file picker, test-based grading, editor integration, or desktop app yet.

## what I want to build next

- I want the changes to fit their code context.
- I want to choose a file from a folder instead of having Whetstone pick one at random.
- I want to repair the code and use its existing tests to check my answer.
- I want to see which kinds of changes I tend to miss.
- I’ll consider a separate desktop app after the terminal practice loop feels solid.
- I want to add writing drills and output prediction later.
