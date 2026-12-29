#!/usr/bin/env bash
# Remove MDViewer. Your Markdown documents are not touched.
set -euo pipefail

rm -f "$HOME/.Apps/mdviewer"/{mdviewer.py,chat.py,rag.py,local.py,mdviewer.svg,mermaid.min.js,katex.min.js}
rm -rf "$HOME/.Apps/mdviewer"
rm -rf "$HOME/.config/mdviewer"  # saved Gemini API key
rm -f "$HOME/.local/share/applications/mdviewer.desktop"
# Only remove 'md' if MDViewer created it.
if grep -qF "# MD Viewer terminal shortcut" "$HOME/.local/bin/md" 2>/dev/null; then
    rm -f "$HOME/.local/bin/md"
fi

DESKTOP_DIR=""
if command -v xdg-user-dir >/dev/null 2>&1; then
    DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || true)"
fi
if [[ -z "$DESKTOP_DIR" ]]; then
    DESKTOP_DIR="$HOME/Desktop"
fi
rm -f "$DESKTOP_DIR/MDViewer.desktop" "$DESKTOP_DIR/MD Viewer.desktop"

if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
fi
echo "MDViewer and its desktop shortcut have been removed."
echo "Your Markdown documents and system packages were not changed."
