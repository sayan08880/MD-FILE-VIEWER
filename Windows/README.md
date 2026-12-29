# MD Viewer — Windows

A clean, view-only Markdown reader built with Python, PySide6 and Qt WebEngine. It provides a black glass-style interface, a table-of-contents sidebar, syntax-highlighted code, diagrams, mathematical notation and rich link previews.

> **Current Windows release: V2.** Same feature set as the Linux V2 edition. This guide documents Windows only.

## Contents

- [V1 vs V2](#v1-vs-v2)
- [V2 features](#v2-features)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Install on Windows](#install-on-windows)
- [Run from source](#run-from-source)
- [Build a portable EXE](#build-a-portable-exe)
- [Create a desktop shortcut](#create-a-desktop-shortcut)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Project structure](#project-structure)
- [Troubleshooting](#troubleshooting)

---

## V1 vs V2

V1 introduced the core desktop Markdown reader. V2 retains the reading workflow and significantly expands Markdown rendering and rich content.

| Area | Windows V1 | Windows V2 |
|---|---|---|
| Markdown | CommonMark, tables, strikethrough | Expanded syntax and plugin support |
| Code | Pygments syntax highlighting | Pygments plus Mermaid code-block rendering |
| Diagrams | Not included | Mermaid.js |
| Mathematics | Not included | KaTeX, inline and display math |
| Markdown extras | Tables, tasks, footnotes, heading anchors | Adds definition lists, dollar math, callouts and highlighted text |
| URLs | Standard Markdown links | Plain URL detection and rich previews |
| Media | Standard image rendering | Video handling and YouTube previews |
| GitHub | Normal links | Repository preview cards |
| Find | Toolbar search field | Centered find overlay and Escape-to-close |
| Sidebar | Table of contents | Animated, resizable sidebar |

### V1 — core reader

- View Markdown without editing the source file.
- Render headings, paragraphs, lists, tables and task lists.
- Highlight fenced code blocks using Pygments.
- Generate a table of contents from document headings.
- Switch between dark and light themes.
- Open a document through the file picker, a command-line argument or drag and drop.
- Watch the open file and refresh the rendered page when it changes.

### V2 — richer rendering

- **Mermaid diagrams:** render fenced `mermaid` blocks as diagrams.
- **KaTeX:** render inline and display mathematical expressions.
- **Callouts:** support NOTE, TIP, IMPORTANT, WARNING and CAUTION.
- **Highlighted text:** support `==highlighted text==`.
- **Definition lists:** render definition-list syntax.
- **Link previews:** create cards for supported plain URLs.
- **GitHub previews:** show repository details.
- **YouTube previews:** show a video thumbnail and link.
- **Video support:** render supported video URLs in a player.
- **URL and emoji enhancements:** use linkify-it-py and python-emoji when installed.
- **Interface improvements:** animated sidebar, centered find overlay, icon toolbar and improved tooltips.
- **Safer rendering:** Markdown is displayed under a restrictive Content Security Policy; enhancement code runs in an isolated WebEngine application world.

V2 expects `mermaid.min.js` and `katex.min.js` beside `mdviewer.py`. Keep the complete Windows folder together.

---

## V2 features

### Supported document content

| Feature | Syntax / details |
|---|---|
| Headings, paragraphs and lists | Standard Markdown |
| Tables | Markdown pipe tables |
| Strikethrough | `~~text~~` |
| Task lists | `- [ ] Pending`, `- [x] Done` |
| Footnotes | Footnote plugin |
| Heading anchors | Generated for navigation |
| Definition lists | Definition-list plugin |
| Mathematics | Dollar-delimited math rendered by KaTeX |
| Diagrams | Mermaid fenced code blocks |
| Callouts | `> [!NOTE]`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION` |
| Highlight | `==important text==` |
| Code blocks | Pygments syntax highlighting |
| Link previews | Supported URLs, GitHub repositories and YouTube |
| Media | Images and supported video formats |

### Mermaid example

```mermaid
flowchart TD
    A[Open Markdown] --> B[Parse document]
    B --> C{Content type}
    C -->|Text or table| D[Render HTML]
    C -->|Mermaid| E[Draw diagram]
    C -->|Math| F[Render with KaTeX]
    D --> G[Qt WebEngine]
    E --> G
    F --> G
    G --> H[Readable document]
```

### Math example

Inline: `$E = mc^2$`

Block:

```math
\int_0^1 x^2\,dx = \frac{1}{3}
```

### Callout examples

> [!NOTE]
> This is a note callout.

> [!TIP]
> Use the table of contents to jump between sections.

> [!WARNING]
> External link previews require an internet connection and may be unavailable when a website blocks metadata requests.

### Highlight example

This sentence contains ==highlighted text==.

---

## Architecture

The V2 rendering pipeline uses markdown-it-py with plugins, Pygments for code, and injects Mermaid + KaTeX via Qt WebEngine for diagrams and math. The application is a pure viewer: it never writes back to the Markdown file.

---

## Requirements

- **Windows 10 or later** (64-bit recommended)
- **Python 3.10+** (3.11 or 3.12 recommended)
  - Download from https://www.python.org/downloads/
  - During installation, check **"Add Python to PATH"**
- Internet connection for the first dependency install and for optional link/GitHub/YouTube previews

Python packages (installed automatically by `start.bat` or listed in `requirements-windows.txt`):

- PySide6
- markdown-it-py
- mdit-py-plugins
- Pygments
- linkify-it-py (optional but recommended)
- python-emoji (optional but recommended)
- PyInstaller (only needed if you build a portable EXE)

---

## Install on Windows

1. Extract the entire `Windows` folder somewhere permanent, for example:
   ```
   C:\Users\<You>\Apps\mdviewer\
   ```
   Keep all files together (`mdviewer.py`, `mermaid.min.js`, `katex.min.js`, `mdviewer.svg`, the `.bat` files and this README).

2. Make sure Python 3 is installed and available on PATH.

3. Double-click **`start.bat`** (or run it from a Command Prompt / PowerShell).
   - The first run installs the required packages via `pip`.
   - Later runs start the application immediately.

4. (Optional) Create a desktop shortcut by double-clicking **`create-desktop-icon.bat`**.

That is the complete installation. No system-wide installer or administrator rights are required for the normal source-based workflow.

---

## Run from source

```bat
cd path\to\Windows
start.bat
```

Or open a specific file:

```bat
start.bat "C:\path\to\document.md"
```

You can also run the Python file directly after dependencies are installed:

```bat
python mdviewer.py
python mdviewer.py document.md
```

---

## Build a portable EXE

If you want a single executable that does not require Python on the target machine:

1. Open a Command Prompt or PowerShell in the `Windows` folder.
2. Run:
   ```bat
   build-exe.bat
   ```
3. When the build finishes, the EXE is at:
   ```
   Windows\dist\MD Viewer.exe
   ```
4. Copy that EXE anywhere. It embeds the necessary JavaScript assets.

Note: the first launch of a PyInstaller EXE can be slower; subsequent launches are normal.

---

## Create a desktop shortcut

Run `create-desktop-icon.bat`. It places an “MD Viewer” shortcut on your Desktop that points at `start.bat`.

SVG icons are not always shown correctly by Windows shortcuts; you can later replace the icon with a `.ico` file if desired.

---

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl+O` | Open file |
| `Ctrl+F` | Find in page |
| `Escape` | Close find overlay |
| `Ctrl++` / `Ctrl+-` | Zoom in / out |
| `Ctrl+0` | Reset zoom |
| `Ctrl+T` | Toggle theme (dark / light) |
| `F11` or toolbar button | Toggle toolbar visibility |
| Drag & drop | Open a Markdown file |

---

## Project structure

```
Windows/
├── mdviewer.py                 # Main application (V2)
├── mermaid.min.js              # Mermaid diagram engine
├── katex.min.js                # KaTeX math engine
├── mdviewer.svg                # Application icon
├── requirements-windows.txt    # Python dependencies
├── start.bat                   # Recommended launcher (installs deps if needed)
├── build-exe.bat               # Build portable EXE with PyInstaller
├── create-desktop-icon.bat     # Create Desktop shortcut
└── README.md                   # This file
```

Keep the folder intact. The application looks for `mermaid.min.js` and `katex.min.js` next to `mdviewer.py`.

---

## Troubleshooting

**“Python was not found”**
- Install Python 3 from python.org and ensure “Add Python to PATH” was selected.
- Restart the terminal after installation.

**Missing packages / ImportError**
- Run `start.bat` once; it installs everything listed in `requirements-windows.txt`.
- Or manually: `python -m pip install -r requirements-windows.txt`

**Mermaid or math not rendering**
- Confirm `mermaid.min.js` and `katex.min.js` sit in the same folder as `mdviewer.py`.
- Do not run a lone copy of `mdviewer.py` without the two JavaScript files.

**Blank window or WebEngine errors**
- Update graphics drivers.
- On some locked-down machines, Qt WebEngine may need additional system libraries; running from a normal user account usually works.

**Link / GitHub / YouTube previews missing**
- These features need an internet connection.
- Some sites block metadata scraping; the viewer still opens the link in the default browser.

**EXE build fails**
- Ensure you have a working Python and that `pip install -r requirements-windows.txt` succeeds.
- Antivirus software can occasionally interfere with PyInstaller; temporarily allow the folder if needed.

---

## License / notes

This Windows V2 package is the counterpart of the Linux V2 release and shares the same rendering features. It is a pure viewer — it never modifies your Markdown files.
