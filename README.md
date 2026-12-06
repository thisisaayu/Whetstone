# whetstone

Whetstone turns existing Python code into short practice drills. In each round, it changes one comparison or boolean and asks the player to find the line.

It runs in the terminal and saves results locally. It never edits the original project. If you provide a test command, Whetstone runs it against a temporary copy to grade your fix.

The source code is public on [GitHub](https://github.com/thisisaayu/Whetstone).

## release

Whetstone Alpha-0.1 was released on December 5, 2026.

## install from the script

Whetstone requires Python 3.10 or newer. Clone the repository and run the installer:

```sh
git clone https://github.com/thisisaayu/Whetstone.git
cd Whetstone
./scripts/install.sh
```

The installer links the `whetstone` command to this project instead of installing a separate copy. The [install guide](docs/install.md) covers setup, updates, and removal.

## get started

```sh
./scripts/install.sh
whetstone path/to/file.py
```

The command also accepts a folder:

```sh
whetstone path/to/project
```

Whetstone gives five rounds by default. The [CLI guide](docs/cli.md) covers commands, and the [app guide](docs/app.md) describes the implementation and planned work.

When you choose a folder, you can pick the Python file to practice. Whetstone limits changes to comparisons and boolean values inside conditions, then lets you enter a fix. You can grade that fix against the original line or run a test command against a temporary project copy. Local history tracks catches and misses by change type.

## in use

![Whetstone terminal session showing a one-round Python bug-spotting drill](docs/images/whetstone-terminal.png)

## project notes

The [work log](docs/WORK_LOG.md) records project decisions and changes.
