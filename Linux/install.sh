#!/usr/bin/env bash
# Install or reinstall MD Viewer on Debian-, Red Hat-, and Arch-based Linux.
# Run as your normal user; sudo is requested only for system packages.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$HOME/.Apps/mdviewer"
VENV_DIR="$APP_DIR/.venv"
FILES=(mdviewer.py chat.py rag.py mdviewer.svg mermaid.min.js katex.min.js)

if [[ "${EUID}" -eq 0 ]]; then
    echo "Do not run this installer with sudo. Use: bash Linux/install.sh" >&2
    exit 1
fi
for file in "${FILES[@]}"; do
    [[ -f "$SRC/$file" ]] || { echo "Missing file: $file (extract or clone the complete repository first)." >&2; exit 1; }
done
[[ -r /etc/os-release ]] || { echo "Cannot identify Linux: /etc/os-release is missing." >&2; exit 1; }
# shellcheck disable=SC1091
. /etc/os-release
ID="${ID:-linux}"
ID_LIKE="${ID_LIKE:-}"  # optional: Arch and Debian do not set it
DISTRO_ID="${ID,,}"
DISTRO_LIKE="${ID_LIKE,,}"
has_family() { [[ " $DISTRO_ID $DISTRO_LIKE " == *" $1 "* ]]; }
echo "Detected distribution: ${PRETTY_NAME:-$DISTRO_ID}"

if has_family debian || has_family ubuntu || has_family linuxmint || has_family pop; then
    command -v apt-get >/dev/null 2>&1 || { echo "APT is not available." >&2; exit 1; }
    echo "Package family: Debian / Ubuntu (APT)"
    sudo apt-get update
    sudo apt-get install -y python3 python3-venv python3-pip
    SYSTEM_PYTHON="$(command -v python3)"
elif has_family fedora || has_family rhel || has_family centos || has_family rocky || has_family almalinux || has_family ol; then
    if command -v dnf >/dev/null 2>&1; then
        echo "Package family: Red Hat (DNF)"
        sudo dnf install -y python3 python3-pip
    elif command -v yum >/dev/null 2>&1; then
        echo "Package family: Red Hat (YUM)"
        sudo yum install -y python3 python3-pip
    else
        echo "Neither DNF nor YUM is available." >&2; exit 1
    fi
    SYSTEM_PYTHON="$(command -v python3)"
elif has_family arch || has_family manjaro || has_family endeavouros; then
    command -v pacman >/dev/null 2>&1 || { echo "Pacman is not available." >&2; exit 1; }
    echo "Package family: Arch (Pacman)"
    sudo pacman -S --needed --noconfirm python python-pip
    SYSTEM_PYTHON="$(command -v python)"
else
    echo "Unsupported Linux distribution: ID=$DISTRO_ID ID_LIKE=$DISTRO_LIKE" >&2
    echo "Supported families: Debian/Ubuntu (APT), Red Hat (DNF/YUM), and Arch (Pacman)." >&2
    exit 1
fi

mkdir -p "$APP_DIR"
for file in "${FILES[@]}"; do install -m 644 "$SRC/$file" "$APP_DIR/$file"; done
# Isolate Python libraries from distribution-managed packages.
if [[ ! -x "$VENV_DIR/bin/python" ]]; then "$SYSTEM_PYTHON" -m venv "$VENV_DIR"; fi
PYTHON="$VENV_DIR/bin/python"
"$PYTHON" -m pip install --upgrade pip
"$PYTHON" -m pip install PySide6 markdown-it-py mdit-py-plugins Pygments linkify-it-py emoji
"$PYTHON" "$APP_DIR/mdviewer.py" --install

echo
echo "MD Viewer installation completed."
echo "Distribution: ${PRETTY_NAME:-$DISTRO_ID}"
echo "Application folder: $APP_DIR"
echo "Python environment: $VENV_DIR"
echo "Launch MD Viewer from your desktop application menu."
