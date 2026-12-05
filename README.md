# whetstone

I’m building Whetstone to turn code I already have into short practice drills. It changes one comparison or boolean at a time, then asks me to find the line.

It runs in the terminal on Python files, keeps my results locally, and never runs the code I give it.
## release

Whetstone Alpha-0.1 was released on December 5, 2026.


## get started

```sh
python -m pip install -e .
whetstone path/to/file.py
```

I can also point it at a folder:

```sh
whetstone path/to/project
```

Whetstone gives me five rounds by default. The [CLI guide](docs/cli.md) has the commands and options. The [app guide](docs/app.md) explains how it’s put together and what I still need to build.

## project notes

I keep the running record of decisions and changes in the [work log](docs/WORK_LOG.md).
