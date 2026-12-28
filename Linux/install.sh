#!/usr/bin/env bash
# Install or reinstall MD Viewer (Arch Linux). Run as your normal user, not with sudo.
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$HOME/.Apps/mdviewer"
PYTHON=/usr/bin/python
FILES=(mdviewer.py mdviewer.svg mermaid.min.js katex.min.js)
PKGS=(python pyside6 qt6-webengine qt6-webchannel qt6-svg
      python-markdown-it-py python-mdit_py_plugins python-pygments
      python-linkify-it-py python-emoji)

if [[ $EUID -eq 0 ]]; then
    echo "Run this without sudo: bash install.sh" >&2
    exit 1
fi

for f in "${FILES[@]}"; do
    [[ -f "$SRC/$f" ]] || { echo "Missing file: $f (extract the whole zip first)" >&2; exit 1; }
done

missing=$(pacman -T "${PKGS[@]}" || true)
if [[ -n "$missing" ]]; then
    echo "Installing: $(echo $missing)"
    sudo pacman -S --needed $missing
fi

mkdir -p "$APP_DIR"
if [[ "$SRC" != "$(cd "$APP_DIR" && pwd)" ]]; then
    for f in "${FILES[@]}"; do
        install -m 644 "$SRC/$f" "$APP_DIR/$f"
    done
fi

"$PYTHON" "$APP_DIR/mdviewer.py" --install
echo "App folder: $APP_DIR"
