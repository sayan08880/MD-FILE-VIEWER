#!/usr/bin/env bash
# Remove MD Viewer. Your .md files are not touched.
set -euo pipefail
rm -f "$HOME/.Apps/mdviewer"/{mdviewer.py,mdviewer.svg,mermaid.min.js,katex.min.js}
rm -rf "$HOME/.Apps/mdviewer/__pycache__"
rmdir "$HOME/.Apps/mdviewer" 2>/dev/null || true
rm -f "$HOME/.local/share/applications/mdviewer.desktop"
update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
echo "MD Viewer removed."
