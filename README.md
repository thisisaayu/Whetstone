# whetstone

I’m building Whetstone to turn code I already have into short practice drills. It changes one comparison or boolean at a time, then asks me to find the line.

The app is still early. For now, I run it in the terminal on Python files. It keeps my results locally and never runs the code I give it.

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

I keep the running record of decisions and changes in the [work log](docs/WORK_LOG.md). I’ve also put a copy-ready [discussion welcome](docs/discussion-welcome.md) here.
