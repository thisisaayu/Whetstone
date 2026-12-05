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

When you pass a folder, Whetstone looks through it for Python files, skips common build and cache folders, and picks a usable file for each round. It uses each target line at most once per session.

You get five rounds by default. To change that, use `--rounds`:

```sh
whetstone path/to/project --rounds 10
```

If Whetstone finds fewer usable lines than you requested, it uses what it found. Enter the number of the line you think changed, or `q` to stop early. After each answer, it shows you the original and changed lines.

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

Whetstone reads Python tokens, so it leaves matching text in strings and comments alone. It doesn’t run or edit your original file.

## history

After each round, Whetstone saves the date, file name, time taken, and whether you caught the change. It doesn’t save your source code.

See recent rounds with:

```sh
whetstone history
```

The history screen shows up to 12 recent rounds and your total number of caught changes. Whetstone stores the database at `$XDG_DATA_HOME/whetstone/history.sqlite3`, or at `~/.local/share/whetstone/history.sqlite3` if you haven’t set `XDG_DATA_HOME`.

## other commands

```sh
whetstone --help
whetstone --version
```

## current limits

- Whetstone works with Python files only.
- A file needs at least one supported token to appear in a session.
- Whetstone won’t repeat a target line in one session, but it can use the same kind of change more than once.
- Whetstone scores whether you named the changed line. It doesn’t check your fix or run the file’s test suite.
- When you pass a folder, Whetstone picks files at random. You can’t choose from a file list or set include and exclude rules yet.
