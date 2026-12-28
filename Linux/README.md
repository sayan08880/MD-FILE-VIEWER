# MD Viewer

A clean, view-only Markdown reader built with Qt (PySide6).  
Features a black glass-style interface, table of contents sidebar, syntax-highlighted code blocks, tables, task lists, footnotes, and light/dark themes.

**Supported platforms**

| Platform | Status | How to run |
|----------|--------|------------|
| **Android** | Ready APK | Install `Android/MdViewer.apk` |
| **Linux** | Installer + launcher | `bash Linux/mdviewer-setup.sh` or `bash Linux/start.sh` |
| **Windows** | Source + batch scripts + CI EXE | `Windows/start.bat` or build portable EXE |

---

## Project structure

```
MD-Viewer/
├── Android/
│   └── MdViewer.apk          # Ready-to-install Android package
├── Linux/
│   ├── mdviewer-setup.sh     # Full installer (packages + desktop entry)
│   └── start.sh              # Quick launcher / run-from-source
├── Windows/
│   ├── mdviewer.py           # Windows copy of the app
│   ├── requirements-windows.txt
│   ├── start.bat             # One-click launcher
│   ├── build-exe.bat         # Build portable MD Viewer.exe
│   └── create-desktop-icon.bat
├── .github/workflows/
│   └── build-windows-exe.yml # GitHub Actions → portable Windows EXE
├── mdviewer.py               # Main application source (Linux / shared)
├── mdviewer.svg              # Application icon
└── README.md
```

---

## Android

1. Copy `Android/MdViewer.apk` to your phone (USB, cloud, or download from Releases).
2. On the phone open the APK.  
   If installation is blocked, enable **Install from unknown sources** / **Allow from this source** for the file manager or browser you used.
3. Open **MD Viewer** from the app drawer.
4. Use the file picker or open a `.md` file with the app.

No extra setup is required. The APK is self-contained.

---

## Linux

### Full install (recommended)

Supported: Arch, Ubuntu/Debian, Fedora (and similar).

```bash
# From the repository root
bash Linux/mdviewer-setup.sh
```

What the script does:

- Installs system packages (Python, Qt/WebEngine, Markdown libraries) via the distro package manager where possible.
- Copies the app into `~/.Apps/mdviewer`.
- Creates a desktop entry so **MD Viewer** appears in the application menu.
- Associates `.md` files where possible.

After install you can:

- Launch **MD Viewer** from the menu, or  
- Open any `.md` file (right-click → Open With → MD Viewer).

### Quick start without full install

```bash
bash Linux/start.sh [path/to/file.md]
```

The launcher prefers the installed copy. If none exists it creates a local virtual environment and runs the source.

### Manual run

```bash
# After full install (Arch)
python ~/.Apps/mdviewer/mdviewer.py notes.md

# After full install (Ubuntu / Debian / Fedora)
~/.Apps/mdviewer/.venv/bin/python ~/.Apps/mdviewer/mdviewer.py notes.md
```

### Uninstall

```bash
rm -rf ~/.Apps/mdviewer
rm -f ~/.local/share/applications/mdviewer.desktop
```

---

## Windows

### Option A – Run from source (fastest)

1. Install [Python 3](https://www.python.org/downloads/) and tick **Add Python to PATH**.
2. Double-click `Windows/start.bat`  
   or open a terminal in the `Windows` folder and run:

```bat
start.bat
```

The script installs dependencies the first time and then launches the app. You can also pass a file:

```bat
start.bat C:\path\to\notes.md
```

### Option B – Create a desktop shortcut

```bat
Windows\create-desktop-icon.bat
```

This places an **MD Viewer** shortcut on your Desktop that points to `start.bat`.

### Option C – Portable EXE (no Python needed)

**Using GitHub Actions (recommended)**

1. Push this repository to GitHub.
2. Go to **Actions** → **Build MD Viewer for Windows** → **Run workflow**.
3. When the run finishes, download the artifact `MD-Viewer-Windows-Portable`.
4. Extract it and run `MD Viewer.exe`.

**Local build**

On a Windows machine with Python installed:

```bat
cd Windows
build-exe.bat
```

The EXE appears in `Windows\dist\MD Viewer.exe`. Copy it anywhere.

> Note: Windows may show a SmartScreen warning for unsigned builds. Click “More info” → “Run anyway”.

---

## Keyboard shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+O` | Open file |
| `Ctrl+H` | Toggle top bar |
| `Ctrl+S` | Toggle sidebar (table of contents) |
| `Ctrl+T` | Switch light / dark theme |
| `Ctrl+F` | Find in page |
| `Ctrl+=` / `Ctrl+-` | Zoom in / out |
| `Ctrl+0` | Reset zoom |

You can also drag and drop a `.md` file onto the window.

---

## Building / packaging notes

- **Android APK** – already provided in `Android/`. Rebuilding the APK requires the original Android project (not included in this release package).
- **Linux** – `mdviewer-setup.sh` embeds a full copy of the application and creates the desktop entry automatically.
- **Windows EXE** – produced by PyInstaller either locally (`build-exe.bat`) or via the included GitHub Actions workflow.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Linux: app does not start | Run from a terminal and read the error message. |
| Linux (Arch): package download 404 | `sudo pacman -Syu` then run the installer again. |
| Windows: “Python was not found” | Re-install Python and enable “Add to PATH”. |
| Windows SmartScreen warning | Expected for unsigned portable EXE – choose Run anyway. |
| Another app opens `.md` files | Right-click a Markdown file → Open with → choose MD Viewer → set as default. |

---

## License

This project is provided as-is for personal and educational use.  
(Add a formal license file if you publish the repository publicly.)

---

## Credits

Built with:

- [PySide6](https://doc.qt.io/qtforpython/) / Qt WebEngine  
- [markdown-it-py](https://github.com/executablebooks/markdown-it-py) + plugins  
- [Pygments](https://pygments.org/) for code highlighting  
