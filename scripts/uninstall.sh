#!/bin/sh
set -eu

script_dir=$(CDPATH= cd "$(dirname "$0")" && pwd)
project_dir=$(CDPATH= cd "$script_dir/.." && pwd)
launcher=$project_dir/bin/whetstone
bin_dir=${XDG_BIN_HOME:-$HOME/.local/bin}
command_path=$bin_dir/whetstone

if [ ! -L "$command_path" ]; then
    printf 'I couldn’t find an installed Whetstone command at %s.\n' "$command_path"
    exit 0
fi

current_target=$(readlink "$command_path")
if [ "$current_target" != "$launcher" ]; then
    printf 'The command at %s points somewhere else, so I left it alone.\n' "$command_path" >&2
    exit 1
fi

rm "$command_path"
printf 'I removed the Whetstone command. Your project files and saved history are still here.\n'
