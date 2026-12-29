#!/usr/bin/env bash
# Install or reinstall MDViewer on Debian-, Red Hat-, and Arch-based Linux.
# Run as your normal user; sudo is requested only for system packages.
set -euo pipefail
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$HOME/.Apps/mdviewer"
VENV_DIR="$APP_DIR/.venv"
FILES=(mdviewer.py chat.py rag.py local.py mdviewer.svg mermaid.min.js katex.min.js)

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
# Remove the shortcut that used the old name.
rm -f "$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")/MD Viewer.desktop"

# Terminal shortcut:  md file.md   |   md --version
BIN_DIR="$HOME/.local/bin"
MD_CMD="$BIN_DIR/md"
MARK="# MD Viewer terminal shortcut"
mkdir -p "$BIN_DIR"
if [[ -e "$MD_CMD" ]] && ! grep -qF "$MARK" "$MD_CMD"; then
    echo "Skipped the 'md' shortcut: $MD_CMD already exists and is not from MDViewer." >&2
else
    {
        echo '#!/usr/bin/env bash'
        echo "$MARK"
        printf 'PYTHON=%q\nAPP=%q\n' "$PYTHON" "$APP_DIR/mdviewer.py"
        cat <<'SCRIPT'
VERSION="v2"
case "${1:-}" in
    -v|--version) echo "MDViewer $VERSION"; exit 0 ;;
    -h|--help) printf 'Usage: md [file.md]\n       md --version\n'; exit 0 ;;
esac
if [[ $# -gt 0 && ! -f "$1" ]]; then echo "md: file not found: $1" >&2; exit 1; fi
LOG_DIR="${XDG_CACHE_HOME:-$HOME/.cache}"
mkdir -p "$LOG_DIR"
# Run in the background so the terminal stays free.
nohup "$PYTHON" "$APP" "$@" >"$LOG_DIR/mdviewer.log" 2>&1 &
SCRIPT
    } > "$MD_CMD"
    chmod 755 "$MD_CMD"
    echo "Terminal shortcut: $MD_CMD"

    # Make sure new terminals can find it.
    if [[ ":$PATH:" != *":$BIN_DIR:"* ]]; then
        case "$(basename "${SHELL:-bash}")" in
            fish) RC="$HOME/.config/fish/config.fish"; LINE='set -gx PATH $HOME/.local/bin $PATH' ;;
            zsh)  RC="$HOME/.zshrc"; LINE='export PATH="$HOME/.local/bin:$PATH"' ;;
            *)    RC="$HOME/.bashrc"; LINE='export PATH="$HOME/.local/bin:$PATH"' ;;
        esac
        mkdir -p "$(dirname "$RC")"
        grep -qxF "$LINE" "$RC" 2>/dev/null || printf '\n%s\n' "$LINE" >> "$RC"
        echo "Added $BIN_DIR to PATH in $RC. Open a new terminal to use 'md'."
    fi
fi

echo
echo "MDViewer installation completed."
echo "Distribution: ${PRETTY_NAME:-$DISTRO_ID}"
echo "Application folder: $APP_DIR"
echo "Python environment: $VENV_DIR"
echo "Launch MDViewer from your desktop application menu."
echo "Or from a terminal: md file.md"
