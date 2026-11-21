#!/usr/bin/env bash
# Run frog_gui.py on macOS (or Linux) from any folder.
# The paths below are resolved from this script's own directory,
# so it does not matter where it is started from.
#
# Usage:  ./run_frog.sh          (first time: chmod +x run_frog.sh)
#
# Optional: set VENV_DIR to a virtual environment with PySide6 installed, e.g.
#   VENV_DIR="$HOME/Python_env/env-pyside6" ./run_frog.sh

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${VENV_DIR:-$HOME/Python_env/env-pyside6}"

cd "$PROJECT_DIR"

# Activate the virtual environment if there is one.
if [ -f "$VENV_DIR/bin/activate" ]; then
    # shellcheck disable=SC1091
    source "$VENV_DIR/bin/activate"
fi

if command -v python3 >/dev/null 2>&1; then
    PYTHON=python3
else
    PYTHON=python
fi

exec "$PYTHON" "frog_gui.py" "$@"
