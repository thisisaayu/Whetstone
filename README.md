# whetstone

Whetstone turns a Python file you already have into a short bug-spotting drill. It makes one small change, shows you the file, and asks which line looks wrong.

This is the first pass: a terminal app for Python files. It does not run your code or save a copy of it.

## try it

From this folder, install Whetstone and point it at a Python file or folder:

```sh
python -m pip install -e .
whetstone path/to/file.py
whetstone path/to/project
```

When you point it at a folder, Whetstone picks a usable Python file from it. It skips common build and cache folders. Enter the line number you think changed. Whetstone tells you whether you caught it and shows the original and changed line. Enter `q` if you want to leave the round.

To play without saving your result:

```sh
whetstone path/to/file.py --no-history
```

To see recent results:

```sh
whetstone history
```

## what it changes

Each round changes one token from this list:

- `==` and `!=`
- `<`, `<=`, `>` and `>=`
- `True` and `False`

It reads Python tokens, so it leaves matching text inside strings and comments alone. It does not run the file. The current score is based on whether you named the changed line; your own test suite is not used yet.

## your history

Whetstone saves the date, file name, result and time taken in a small SQLite database on your computer. It does not save the file contents. By default, history lives at `$XDG_DATA_HOME/whetstone/history.sqlite3`, or `~/.local/share/whetstone/history.sqlite3` when `XDG_DATA_HOME` is not set.

## what's in this folder

```text
src/whetstone/cli.py       the drill and command-line interface
src/whetstone/__main__.py  lets you run it with python -m whetstone
pyproject.toml             package setup and the whetstone command
docs/WORK_LOG.md           a running record of decisions and changes
```

## current limits

Whetstone makes one round each time you run it. It does not yet let you choose a file from a folder, plant swapped arguments, check a proposed fix with tests, rebuild code from memory, or track writing drills. The history view shows the latest 12 rounds and the overall caught count.

For the fuller record of what’s been done and what should come next, see [the work log](docs/WORK_LOG.md).
