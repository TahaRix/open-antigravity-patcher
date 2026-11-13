#!/bin/bash
# Open AG Patcher Launcher by TahaRix (taharix.dev)
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ -f "$DIR/Open_AG_Patcher_Linux" ]; then
    exec "$DIR/Open_AG_Patcher_Linux" "$@"
else
    python3 "$DIR/source/main.py" "$@"
fi
