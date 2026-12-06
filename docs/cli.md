# using whetstone

Use this page to install and run Whetstone from the terminal.

## install

Install the terminal command with:

```sh
./scripts/install.sh
```

For setup, removal, and code updates, see the [install guide](install.md).

## start a session

Give Whetstone a Python file:

```sh
whetstone path/to/file.py
```

Or point it at a folder:

```sh
whetstone path/to/project
```

When you pass a folder, Whetstone looks through it for Python files, skips common build and cache folders, and lets you choose a file. It uses each target line at most once per session.

You get five rounds by default. To change that, use `--rounds`:

```sh
whetstone path/to/project --rounds 10
```

If Whetstone finds fewer usable lines than you requested, it uses what it found. Enter the number of the line you think changed, or `q` to stop early. Whetstone then asks you to enter the corrected line or press Enter to skip it, and shows you the original and changed lines afterward. Without a test command, it checks your fix against the original line.

To grade your fix with the project’s tests, pass the command you normally use to run them:

```sh
whetstone path/to/project --test-command "python -m pytest"
```

Whetstone copies the project to a temporary folder, applies your fix there, and runs the command from that copy. It removes the temporary folder when the command finishes. The command must be available in your current environment. Whetstone never changes the source project.

To play without saving your results, use:

```sh
whetstone path/to/file.py --no-history
```

## what can change

In each round, Whetstone picks one token from this list:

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

Whetstone parses the Python file and only changes single comparison operators or boolean values inside conditions. It leaves strings, comments, and comparisons outside supported contexts alone. It doesn’t run or edit your original file.

## history

After each round, Whetstone saves the date, file name, time taken, and whether you caught the change. It doesn’t save your source code.

See recent rounds with:

```sh
whetstone history
```

The history screen shows up to 12 recent rounds, your total number of caught changes, and catches and misses by change type. It also marks whether you fixed each recent round. Whetstone stores the database at `$XDG_DATA_HOME/whetstone/history.sqlite3`, or at `~/.local/share/whetstone/history.sqlite3` if you haven’t set `XDG_DATA_HOME`.

## other commands

```sh
whetstone --help
whetstone --version
```

## current limits

- Whetstone works with Python files only.
- A file needs a supported comparison or boolean value inside a condition to appear in a session.
- Whetstone won’t repeat a target line in one session, but it can use the same kind of change more than once.
- Whetstone only runs a test suite when you provide `--test-command`.
- Without a test command, Whetstone checks your fix against the original line.
