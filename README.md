# whetstone

Whetstone turns Python files you already have into short bug-spotting drills. It changes one comparison or boolean at a time, then asks you to find the line.

The app is still early. Right now it runs in the terminal, works with Python files, and saves your results locally. It never runs the code you give it.

## get started

```sh
python -m pip install -e .
whetstone path/to/file.py
```

You can also point Whetstone at a folder:

```sh
whetstone path/to/project
```

Whetstone picks usable Python files from the folder and gives you five rounds by default. See [the CLI guide](docs/cli.md) for commands and options.

## project docs

- [cli.md](docs/cli.md): install, run, and use the terminal app
- [app.md](docs/app.md): how the app is put together, what it does, and what still needs work
- [WORK_LOG.md](docs/WORK_LOG.md): the running record of decisions and changes
