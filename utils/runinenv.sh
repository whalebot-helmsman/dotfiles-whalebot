#!/usr/bin/env bash
set -e

venv=$1
if [ -z $venv ]; then
    echo "usage: runinenv [virtualenv_path] CMDS"
    exit 1
fi

. ${venv}/bin/activate
shift 1
echo "Executing $@ in ${venv}" >&2
exec "$@"
deactivate
