# how I’m building whetstone

This page covers what I want Whetstone to do, how the current version works, and what I still need to build.

## what I want it to do

I want Whetstone to make practice drills from code I already have. Since it knows what it changed, it can show me what I caught and what I missed.

I’m starting with planted mistakes in Python files, in the terminal. The bigger idea also includes rebuilding code from memory, predicting program output, and practice from writing. I haven’t built those parts yet.

## how a session works today

1. I point Whetstone at a Python file or folder.
2. It looks for comparison and boolean tokens it knows how to change.
3. It picks a target line and changes one token in a copy held in memory.
4. It prints the changed source with line numbers.
5. I enter the line I think changed.
6. It shows me the answer and saves my result locally, unless I turn history off.

Whetstone doesn’t write to my original file or run it.

## how I’ve put it together

- Python 3.10 or newer
- Python’s `tokenize` module finds supported tokens without changing strings or comments.
- The standard library `argparse` handles commands and options.
- The standard library `sqlite3` stores my score history.
- There are no runtime package dependencies.

The terminal app lives in `src/whetstone/cli.py`. I can start it with `python -m whetstone` through `src/whetstone/__main__.py`. Package setup and the installed command are in `pyproject.toml`.

## visual and writing direction

I want the terminal screen to stay focused on the file, the code, my answer, and the result. The copy should sound like Whetstone. I’ll only add progress details or interface pieces when they help me practice or understand a result.

I keep the references and design notes in [the work log](WORK_LOG.md).

## where I am now

Whetstone is an early terminal app, not a finished product. It has multi-round sessions, basic token changes, line-based scoring, and local history. I haven’t run the app or tests yet.

The current grader can tell whether I spotted the changed line. It can’t tell whether I understand the code or can repair it. The token changes are picked by syntax, not by whether they make sense in context. I don’t have a file picker, test-based grading, editor integration, or desktop app yet.

## what I want to build next

- Make the changes fit their code context.
- Let me choose a file from a folder instead of picking one at random.
- Let me repair the code and use its existing tests to check my answer.
- Show which kinds of changes I tend to miss.
- Consider a separate desktop app after the terminal practice loop feels solid.
- Add writing drills and output prediction later.
