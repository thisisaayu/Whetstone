#!/bin/sh
set -eu

script_dir=$(CDPATH= cd "$(dirname "$0")" && pwd)
project_dir=$(CDPATH= cd "$script_dir/.." && pwd)
launcher=$project_dir/bin/whetstone
bin_dir=${XDG_BIN_HOME:-$HOME/.local/bin}
command_path=$bin_dir/whetstone

if [ -L "$command_path" ]; then
    current_target=$(readlink "$command_path")
    if [ "$current_target" != "$launcher" ]; then
        if [ -e "$current_target" ]; then
            printf 'The command at %s points to another Whetstone copy. I left it alone.\n' "$command_path" >&2
            exit 1
        fi
        rm "$command_path"
    fi
elif [ -e "$command_path" ]; then
    printf 'There is already a file at %s. I left it alone.\n' "$command_path" >&2
    exit 1
fi

sh "$script_dir/install.sh"
printf 'The command now points at this copy of Whetstone. I don’t download or replace project files.\n'
