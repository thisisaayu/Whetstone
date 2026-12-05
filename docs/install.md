# installing whetstone

Use this page to install, update, and remove the terminal command.

## what you need

- Python 3.10 or newer
- a POSIX shell, such as Bash on Linux or macOS
- permission to create a command link in `~/.local/bin`, or in `$XDG_BIN_HOME` if you set it

## install

Once you have the public repository address, clone the project and move into its folder:

```sh
git clone <whetstone-repository-url>
cd Whetstone
```

Replace `<whetstone-repository-url>` with the public address when it’s ready. The installer needs to ship with the rest of the project because `install.sh` links to `bin/whetstone`, and that launcher runs the Python code in `src`. The installer alone isn’t enough to install Whetstone.

From the project folder, run:

```sh
./scripts/install.sh
```

The script links `~/.local/bin/whetstone` to `bin/whetstone` in this project. If you set `XDG_BIN_HOME`, the script uses that folder instead. If another file or link already uses the command name, the script leaves it alone. It prints the command location when it finishes.

If the install folder is on your `PATH`, run:

```sh
whetstone path/to/file.py
```

If the install folder isn’t on your `PATH` yet, use the full command path printed by the installer. You can also run the launcher directly with `./bin/whetstone`.

## get code updates

To get a code update, pull the latest changes into the project:

```sh
git pull
```

Then launch `whetstone` again. The command points to this project, so it uses the updated source. If you move the project folder, refresh the link with:

```sh
./scripts/update.sh
```

Because the command points to this project, it uses the updated source the next time you launch Whetstone. You don’t need to run `update.sh` after ordinary code edits. That script only refreshes the local link; it doesn’t download code or change your source files.

## uninstall

From the project folder, run:

```sh
./scripts/uninstall.sh
```

The script removes the command link if it points to this copy of Whetstone. It leaves your project files and saved history in place.
