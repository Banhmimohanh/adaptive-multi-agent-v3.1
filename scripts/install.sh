#!/bin/sh
# Run with sh scripts/install.sh; all arguments go to the shared safe installer.
set -eu
command -v python3 >/dev/null 2>&1 || { echo 'Python 3.12+ required' >&2; exit 1; }
exec python3 "$(dirname "$0")/install_skill.py" "$@"
