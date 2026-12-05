# how the app is built

This page describes the app itself: its purpose, how the current version works, and what remains unfinished.

## what whetstone is for

Whetstone makes practice drills from code someone already has. It knows which token it changed, so it can give a clear answer after each round and keep a record of how the session went.

The first version focuses on spotting planted mistakes in Python files from the terminal. The idea also includes rebuilding code from memory, predicting program output, and practice from writing. Those parts are not built yet.

## what happens in a session

1. The user points Whetstone at a Python file or a folder.
2. Whetstone finds comparison and boolean tokens it knows how to change.
3. It chooses a target line and changes one token in a temporary copy held in memory.
4. It prints the changed source with line numbers.
5. The user enters the line they think changed.
6. Whetstone shows the answer and saves the result locally, unless history is turned off.

Whetstone never writes to the original file and never runs it.

## implementation

- Python 3.10 or newer
- Python’s `tokenize` module finds supported tokens without changing strings or comments.
- Standard library `argparse` handles commands and options.
- Standard library `sqlite3` stores the score history.
- There are no runtime package dependencies.

The CLI code lives in `src/whetstone/cli.py`. `src/whetstone/__main__.py` supports `python -m whetstone`. Package setup and the installed command are in `pyproject.toml`.

## visual and writing direction

Keep the terminal screen about the task: the file name, the code, the answer, and the result. Use plain copy that fits Whetstone. Don’t add numbers, progress decorations, or interface pieces unless they help someone practice or understand their result.

The user’s design checklist and the references reviewed so far are recorded in [the work log](WORK_LOG.md).

## where it stands

This is a working direction and an early implementation, not a finished app. The current version has a multi-round terminal session, basic token changes, line-based scoring, and local history. It has not been run or tested yet.

The current grader can tell whether someone spotted the changed line. It cannot tell whether they understand the code or can repair it. Token changes are selected by syntax, not by whether the change makes sense in context. There is no file picker, test-based grading, editor integration, or desktop UI yet.

## next pieces of work

- Make the changes more meaningful by looking at their code context.
- Let the user choose a file from a folder instead of choosing one at random.
- Let the user repair the code and use their existing tests to check the answer.
- Add a clear way to review which kinds of changes they tend to miss.
- Consider a separate desktop app after the terminal practice loop is solid.
- Add writing drills and output prediction later.
