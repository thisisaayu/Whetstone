#!/bin/sh
set -eu

script_dir=$(CDPATH= cd "$(dirname "$0")" && pwd)
project_dir=$(CDPATH= cd "$script_dir/.." && pwd)
launcher=$project_dir/bin/whetstone
bin_dir=${XDG_BIN_HOME:-$HOME/.local/bin}
command_path=$bin_dir/whetstone
python=${WHETSTONE_PYTHON:-python3}

if ! command -v "$python" >/dev/null 2>&1; then
    printf 'I couldn’t find Python. Install Python 3.10 or newer first.\n' >&2
    exit 1
fi

if ! "$python" -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
    printf 'Whetstone needs Python 3.10 or newer.\n' >&2
    exit 1
fi

mkdir -p "$bin_dir"

if [ -L "$command_path" ]; then
    current_target=$(readlink "$command_path")
    if [ "$current_target" != "$launcher" ]; then
        printf 'There is already a different whetstone command at %s.\n' "$command_path" >&2
        printf 'I left it alone.\n' >&2
        exit 1
    fi
elif [ -e "$command_path" ]; then
    printf 'There is already a file at %s.\n' "$command_path" >&2
    printf 'I left it alone.\n' >&2
    exit 1
else
    ln -s "$launcher" "$command_path"
fi

printf 'Whetstone is installed at %s.\n' "$command_path"
printf 'It runs from this project, so code changes are picked up the next time I launch it.\n'

case ":${PATH:-}:" in
    *":$bin_dir:"*) printf 'I can now run `whetstone` from the terminal.\n' ;;
    *)
        printf 'Add this folder to PATH to run `whetstone` from anywhere:\n%s\n' "$bin_dir"
        printf 'Until then, I can run it with:\n%s\n' "$command_path"
        ;;
esac
