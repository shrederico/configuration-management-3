#!/bin/sh
set -eu
cd_to_project=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
PYTHONPATH="$cd_to_project${PYTHONPATH:+:$PYTHONPATH}" exec python3 -m src "$@"
