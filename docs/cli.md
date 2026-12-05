# using whetstone

This page covers the terminal commands and what happens when you run them.

## install

From the project folder:

```sh
python -m pip install -e .
```

This installs the `whetstone` command. You can also start it with `python -m whetstone`.

## start a session

Use a Python file:

```sh
whetstone path/to/file.py
```

Or point it at a folder:

```sh
whetstone path/to/project
```

For a folder, Whetstone scans for Python files, skips common build and cache folders, and chooses a usable file for each round. It picks at most one change from each line in a session.

Whetstone gives you five rounds by default. Set a different number with `--rounds`:

```sh
whetstone path/to/project --rounds 10
```

If there are fewer usable lines than the number you asked for, it uses what it found. Enter the changed line number. Enter `q` to stop early. A wrong answer shows the line that changed and the original and changed code.

To play without saving results:

```sh
whetstone path/to/file.py --no-history
```

## what can change

Whetstone picks one token per round from this list:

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

It reads Python tokens, so matching text inside strings and comments is left alone. It does not run or edit the original file.

## history

Each finished round saves the date, file name, time taken, and whether you caught the change. The source code is not saved.

Show recent rounds with:

```sh
whetstone history
```

The history screen shows up to 12 recent rounds and the overall caught count. The database is stored at `$XDG_DATA_HOME/whetstone/history.sqlite3`, or `~/.local/share/whetstone/history.sqlite3` if `XDG_DATA_HOME` is not set.

## other commands

```sh
whetstone --help
whetstone --version
```

## current limits

- Only Python files are supported.
- A file needs at least one supported token to appear in a session.
- A session will not repeat a target line, but the same kind of change can appear in another round.
- Scoring checks whether you named the changed line. It does not check a fix or run the file’s test suite.
- Folder scanning skips common generated folders, but does not have a file picker or include/exclude options yet.
