#!/usr/bin/env bash
# MD Viewer - Quick start / launcher for Linux
# Prefer the installed version if present, otherwise run from source.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
INSTALL_DIR="$HOME/.Apps/mdviewer"
SRC="$PROJECT_ROOT/mdviewer.py"

# Prefer installed copy
if [[ -f "$INSTALL_DIR/mdviewer.py" ]]; then
  if [[ -x "$INSTALL_DIR/.venv/bin/python" ]]; then
    exec "$INSTALL_DIR/.venv/bin/python" "$INSTALL_DIR/mdviewer.py" "$@"
  else
    exec python3 "$INSTALL_DIR/mdviewer.py" "$@"
  fi
fi

# Fall back to source in this repository
if [[ -f "$SRC" ]]; then
  # Try system packages first (Arch style)
  if python3 -c "import PySide6" 2>/dev/null; then
    exec python3 "$SRC" "$@"
  fi
  # Or a local venv next to the script
  VENV="$SCRIPT_DIR/.venv"
  if [[ ! -d "$VENV" ]]; then
    echo "Creating local virtual environment..."
    python3 -m venv "$VENV"
    "$VENV/bin/pip" install --upgrade pip
    "$VENV/bin/pip" install PySide6 markdown-it-py mdit-py-plugins pygments
  fi
  exec "$VENV/bin/python" "$SRC" "$@"
fi

echo "Could not find mdviewer.py. Run the installer first:"
echo "  bash $SCRIPT_DIR/mdviewer-setup.sh"
exit 1
