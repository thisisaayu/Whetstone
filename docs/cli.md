# using whetstone

This page is how I install and use Whetstone from the terminal.

## install

From the project folder, I run:

```sh
python -m pip install -e .
```

That installs the `whetstone` command. I can also start it with `python -m whetstone`.

## start a session

I can give Whetstone a Python file:

```sh
whetstone path/to/file.py
```

Or I can point it at a folder:

```sh
whetstone path/to/project
```

When I pass a folder, Whetstone looks through it for Python files, skips common build and cache folders, and picks a usable file for each round. It uses each target line at most once in a session.

I get five rounds by default. To change that, I use `--rounds`:

```sh
whetstone path/to/project --rounds 10
```

If there are fewer usable lines than I asked for, Whetstone uses what it found. I enter the line number I think changed. I can enter `q` to stop early. After each answer, Whetstone shows the original and changed line.

To play without saving my results, I use:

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

It reads Python tokens, so it leaves matching text inside strings and comments alone. It doesn’t run or edit my original file.

## history

After each finished round, Whetstone saves the date, file name, time taken, and whether I caught the change. It doesn’t save my source code.

I can see recent rounds with:

```sh
whetstone history
```

The history screen shows up to 12 recent rounds and my overall caught count. The database is stored at `$XDG_DATA_HOME/whetstone/history.sqlite3`, or `~/.local/share/whetstone/history.sqlite3` if `XDG_DATA_HOME` is not set.

## other commands

```sh
whetstone --help
whetstone --version
```

## current limits

- Whetstone only works with Python files.
- A file needs at least one supported token to appear in a session.
- A session won’t repeat a target line, but the same kind of change can appear more than once.
- Scoring checks whether I named the changed line. It doesn’t check my fix or run the file’s test suite.
- When I pass a folder, Whetstone picks files at random. I can’t choose a file from a list or set include and exclude rules yet.
