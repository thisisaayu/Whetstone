# whetstone

Whetstone turns Python projects into short practice drills. It plants a small change in a condition, then asks you to find and fix it. The original files stay untouched.

Whetstone Alpha-0.2 adds file selection, changes chosen with their surrounding code in mind, fix entry, optional test-based grading, and a local record of the kinds of changes you catch and miss.

The source code is public on [GitHub](https://github.com/thisisaayu/Whetstone).

## Alpha-0.2

- Choose a Python file from a folder, or give Whetstone a file directly.
- Practice for five rounds by default, or set another count with `--rounds`.
- Find changes to comparisons and boolean values used in conditions.
- Enter a fix after each round. Whetstone can compare it with the original or run a test command against a temporary project copy.
- Keep local history and see caught and missed changes by type.
- Keep your source files out of the drill and test run; Whetstone uses temporary copies for practice and grading.

Python 3.10 or newer is required. Clone the repository and run the installer:

```sh
git clone https://github.com/thisisaayu/Whetstone.git
cd Whetstone
./scripts/install.sh
```

Start a drill with a file or folder:

```sh
whetstone path/to/file.py
whetstone path/to/project
```

The [install guide](docs/install.md) covers setup, updates, and removal. The [CLI guide](docs/cli.md) explains commands and options, and the [app guide](docs/app.md) describes how the drills work and what is still planned.

## in use

![Whetstone terminal session showing a one-round Python bug-spotting drill](docs/images/whetstone-terminal.png)

## project notes

The [work log](docs/WORK_LOG.md) records project decisions and changes.
