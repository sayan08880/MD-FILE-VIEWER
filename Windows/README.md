# MD Viewer — Windows Edition

A lightweight, read-only Markdown viewer for Windows, built with **Python, PySide6, Qt WebEngine, markdown-it-py and Pygments**.

The Windows edition provides a clean desktop reader with a dark/light glass-style interface, document navigation, live reload, search, zoom and syntax-highlighted code blocks. It is designed for reading Markdown files — it is not a Markdown editor.

> **Feature-parity note:** The Windows edition is a separate, more limited build. It is **not feature-equivalent to the Linux V2 edition**. In particular, Mermaid diagram rendering and several of the richer Linux V2 Markdown extensions are not implemented here. This README documents the Windows code as it exists in this repository; it does not promise features that the Windows renderer does not currently provide.

---

## Contents

- [Features](#features)
- [Supported Markdown](#supported-markdown)
- [Windows vs Linux V2](#windows-vs-linux-v2)
- [Installation](#installation)
- [Run the application](#run-the-application)
- [Build a portable EXE](#build-a-portable-exe)
- [Create a desktop shortcut](#create-a-desktop-shortcut)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [How rendering works](#how-rendering-works)
- [Limitations](#limitations)
- [Troubleshooting](#troubleshooting)
- [Windows folder structure](#windows-folder-structure)

---

## Features

### Reading and navigation

- **Read-only Markdown viewer:** opens Markdown documents without editing their contents.
- **Open file dialog:** choose a Markdown document from the toolbar or press `Ctrl+O`.
- **Drag and drop:** drop a supported Markdown file onto the application window.
- **Table of contents:** headings are collected into a navigable sidebar. Select a heading to jump to that section.
- **Find in page:** search for text inside the currently open document.
- **Live file reload:** when the opened file changes on disk, the viewer refreshes it automatically and attempts to preserve the current scroll position.
- **Relative paths:** relative image and link paths are resolved from the directory containing the Markdown file.
- **External links:** HTTP, HTTPS and mail links are handed to the Windows default application/browser.
- **Linked Markdown files:** clicking a local link to another supported Markdown file opens it in the viewer.

### Appearance and controls

- **Dark and light themes:** switch between the dark reading view and a light theme.
- **Glass-style interface:** rounded toolbar, sidebar and controls.
- **Zoom controls:** increase or decrease document zoom and reset it to the default.
- **Hideable toolbar:** hide the top toolbar to give the document more room.
- **Resizable sidebar:** adjust the contents panel and reading area.
- **Readable code blocks:** Pygments provides syntax highlighting for recognised programming languages.

### Supported file extensions

The viewer recognises these extensions:

- `.md`
- `.markdown`
- `.mdown`
- `.mkd`

---

## Supported Markdown

The Windows renderer is based on the **CommonMark** Markdown parser with the following extensions enabled in the current source:

| Feature | Windows support |
|---|---|
| Headings and paragraphs | Yes |
| Bold, italic and inline code | Yes |
| Ordered and unordered lists | Yes |
| Blockquotes and horizontal rules | Yes |
| Links and images | Yes |
| Tables | Yes |
| Strikethrough | Yes |
| Fenced code blocks | Yes |
| Pygments code syntax highlighting | Yes, for recognised lexers |
| Task lists | Yes |
| Footnotes | Yes |
| Heading anchors | Yes |
| YAML front matter recognition | Yes; front matter is parsed as metadata, not displayed as a rendered metadata panel |
| Raw HTML in Markdown | Basic HTML parsing is enabled; scripts are blocked by the generated page's Content Security Policy |
| Mermaid diagrams | **No — Mermaid blocks are not converted into diagrams** |
| Math / KaTeX | No |
| Special callout/admonition blocks | No dedicated callout syntax |
| `==highlight==` text extension | No |
| Definition lists | No dedicated definition-list extension |

### Examples

**Task list**

```markdown
- [x] Install the application
- [ ] Open a Markdown file
```

**Footnote**

```markdown
A statement with a note.[^note]

[^note]: The footnote text.
```

**Table**

```markdown
| Feature | Status |
|---|---|
| Search | Available |
| Dark theme | Available |
```

**Code block**

```python
def hello():
    print("Hello from MD Viewer")
```

---

## Windows vs Linux V2

The Windows and Linux editions share the same general purpose and a similar Qt-based reading interface, but their feature sets are not identical.

**Linux installation compatibility:** Linux V2 has one automatic installer for Debian-based distributions (APT), Red Hat-based distributions (DNF, with YUM fallback), and Arch-based distributions (Pacman). It detects the distribution and keeps Python application dependencies in an isolated virtual environment. See the [Linux installation guide](../Linux/README.md#install-on-linux).

| Capability | Windows edition | Linux V2 edition |
|---|---|---|
| Read-only Markdown viewing | Yes | Yes |
| Dark and light themes | Yes | Yes |
| Table of contents | Yes | Yes |
| Find in page | Yes | Yes |
| Zoom controls | Yes | Yes |
| Automatic reload after file changes | Yes | Yes |
| Tables, task lists and footnotes | Yes | Yes |
| Pygments syntax highlighting | Yes | Yes |
| Mermaid diagram rendering | **Not implemented** | Available in Linux V2 |
| KaTeX / mathematical rendering | **Not implemented** | Available in Linux V2 |
| Extended callouts and other richer Markdown extensions | Limited | More extensive |

**Important:** Do not assume that a Markdown file that renders with diagrams, mathematical notation or special extensions in Linux V2 will look the same in the Windows edition. Unsupported syntax may appear as ordinary text or code instead of a formatted component.

---

## Installation

There are two ways to use the Windows edition:

1. Run the Python application from the repository.
2. Build a portable executable (`MD Viewer.exe`) on a Windows computer.

### Requirements

For running from source:

- Windows 10 or Windows 11.
- Python 3.10 or newer recommended.
- Internet access during the first dependency installation.
- The Python packages listed in `requirements-windows.txt`.

For a portable EXE, Python and the build dependencies are required on the computer that creates the EXE. The target computer does not need a separate Python installation when the packaged executable is built and runs successfully.

### Step 1 — Download the repository

Download the repository as a ZIP from GitHub and extract it, or clone it with Git:

```powershell
git clone https://github.com/sayan08880/MD-FILE-VIEWER.git
cd MD-FILE-VIEWER
```

### Step 2 — Install Python

Install Python 3 for Windows from:

https://www.python.org/downloads/

During installation, enable **Add Python to PATH**.

Confirm that Python is available:

```powershell
py -3 --version
```

If the `py` launcher is unavailable, try:

```powershell
python --version
```

### Step 3 — Start MD Viewer

Open the repository's `Windows` folder and double-click:

`start.bat`

Or run it from PowerShell:

```powershell
cd Windows
.\start.bat
```

The launcher checks for Python, installs the packages from `requirements-windows.txt` when needed, and starts the viewer.

### Manual dependency installation

If you prefer to install the dependencies yourself:

```powershell
cd Windows
py -3 -m pip install -r requirements-windows.txt
.\start.bat
```

If your system uses `python` instead of `py -3`, replace the launcher command accordingly.

---

## Run the application

After starting the viewer:

1. Select **Open** or press `Ctrl+O`.
2. Choose a `.md`, `.markdown`, `.mdown` or `.mkd` file.
3. Use the **Contents** sidebar to jump between headings.
4. Use the search field to find text in the document.
5. Switch theme or adjust zoom from the toolbar.

You can also drag a supported Markdown file from File Explorer and drop it onto the viewer window.

### Open a file from the command line

From the repository root:

```powershell
py -3 mdviewer.py "C:\path\to\document.md"
```

Or use the Windows launcher and pass a file path:

```powershell
cd Windows
.\start.bat "C:\path\to\document.md"
```

---

## Build a portable EXE

The repository includes `Windows/build-exe.bat`, which uses PyInstaller to create a single-file, windowed executable.

### Build steps

1. Use a Windows computer with Python installed.
2. Open the repository's `Windows` directory.
3. Double-click `build-exe.bat`, or run:

```powershell
cd Windows
.\build-exe.bat
```

The script installs the packages in `requirements-windows.txt` and starts the PyInstaller build.

When the build completes, look for:

```text
Windows/
└── dist/
    └── MD Viewer.exe
```

You can copy the generated EXE to another Windows computer and try running it without installing Python separately.

**Packaging note:** The EXE build is a convenience build script, not a signed installer. Windows SmartScreen or antivirus software may show warnings for an unsigned executable. The current build script should also be tested on the target Windows version before distributing the EXE widely.

---

## Create a desktop shortcut

To create a desktop shortcut for the Python launcher:

1. Make sure the repository remains in its extracted folder.
2. Open the `Windows` folder.
3. Double-click `create-desktop-icon.bat`.

The script creates **MD Viewer.lnk** on the current user's Desktop. The shortcut launches `start.bat`, so the repository folder must remain in place.

The script notes that an SVG icon may not display correctly as a Windows shortcut icon. If the shortcut has no icon, assign a Windows `.ico` file through the shortcut's Properties.

---

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + O` | Open a Markdown file |
| `Ctrl + S` | Show or hide the contents sidebar |
| `Ctrl + T` | Switch dark/light theme |
| `Ctrl + F` | Focus the find-in-page field |
| `Ctrl + -` | Zoom out |
| `Ctrl + =` | Zoom in |
| `Ctrl + 0` | Reset zoom |
| `Ctrl + H` | Hide or show the toolbar |

The shortcuts are registered on the main window, so they continue to work when the toolbar is hidden.

---

## How rendering works

The Windows application uses Python for the desktop interface and Markdown parsing, then displays the generated HTML inside Qt WebEngine.

```mermaid
flowchart TD
    A[Open Markdown file] --> B[Read UTF-8 text]
    B --> C[markdown-it-py parser]
    C --> D[Markdown plugins]
    D --> E[Pygments code highlighting]
    E --> F[Generate themed HTML]
    F --> G[Qt WebEngine view]
    G --> H[Rendered document]
    G --> I[Table of contents and navigation]
```

### Application structure

```mermaid
flowchart LR
    A[Windows user] --> B[start.bat]
    B --> C[Python environment]
    C --> D[mdviewer.py]
    D --> E[PySide6 interface]
    D --> F[Markdown parser]
    F --> G[HTML output]
    G --> H[Qt WebEngine]
    J[build-exe.bat] --> K[PyInstaller]
    K --> L[MD Viewer.exe]
```

### File reload flow

```mermaid
sequenceDiagram
    participant U as User
    participant V as MD Viewer
    participant W as File watcher
    participant F as Markdown file
    U->>V: Open document
    V->>F: Read file
    V->>W: Watch file changes
    F-->>W: File changed
    W-->>V: Notify viewer
    V->>V: Debounce reload
    V->>F: Read updated content
    V->>U: Refresh rendered page
```

---

## Limitations

The following limitations are important when choosing the Windows edition:

1. **No Mermaid renderer:** Mermaid fenced blocks are not converted into flowcharts, sequence diagrams or other visual diagrams. They are treated as code/text.
2. **No mathematical typesetting:** LaTeX expressions are not rendered by KaTeX or MathJax.
3. **No full Linux V2 feature parity:** the Windows parser enables a smaller set of Markdown plugins and does not include all Linux V2 extensions.
4. **View-only application:** there is no Markdown editing, formatting toolbar, save operation or document authoring workflow.
5. **No PDF/export workflow:** the current Windows source does not provide PDF export or document conversion.
6. **No tabbed multi-document interface:** the current window displays one Markdown document at a time.
7. **Remote content requires a connection:** remote HTTP/HTTPS images need internet access. Local relative images depend on the referenced files remaining available.
8. **Only local Markdown navigation is supported:** local links to other supported Markdown files can open in the viewer; arbitrary local file types are not opened as documents.
9. **HTML is restricted:** the renderer permits basic HTML markup, but its Content Security Policy blocks scripts in Markdown content. Do not expect embedded JavaScript widgets to run.
10. **EXE distribution is not an installer:** the PyInstaller output is a portable executable, not a signed MSI or setup wizard. The build should be validated on the Windows machines where it will be used.

### Security and privacy behaviour

- The viewer reads the Markdown file selected by the user.
- It does not include an editor or upload feature.
- Scripts in rendered Markdown are blocked by the generated page's Content Security Policy.
- External web links are opened through the system's default browser or mail handler.
- Remote images may contact their hosting server when loaded.

Only open Markdown files from sources you trust, especially when they contain external links or remote images.

---

## Troubleshooting

### 'Python was not found'

Install Python 3 from https://www.python.org/downloads/ and enable **Add Python to PATH**. Close and reopen the terminal, then check:

```powershell
py -3 --version
```

### Dependency installation fails

Update pip and retry:

```powershell
py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements-windows.txt
```

Run these commands from the `Windows` folder.

### The application opens but a Markdown file does not

- Confirm that the file uses one of the supported extensions.
- Confirm that the file is readable and saved as UTF-8 where possible.
- Try opening it through **Open** instead of using a shortcut or drag and drop.

### Mermaid or math appears as plain text

This is expected in the current Windows edition. Mermaid rendering and KaTeX math rendering are not implemented in this Windows source.

### The desktop shortcut stops working

The shortcut points to `Windows/start.bat` inside the extracted repository. If you move or delete the repository folder, create the shortcut again from its new location.

### The EXE is blocked or shows a warning

The generated EXE is not code-signed. Use a build you created yourself from this repository and review your Windows security software's warning before allowing it to run.

---

## Windows folder structure

```text
MD-FILE-VIEWER/
├── mdviewer.py
├── mdviewer.svg
└── Windows/
    ├── README.md
    ├── mdviewer.py
    ├── requirements-windows.txt
    ├── start.bat
    ├── build-exe.bat
    └── create-desktop-icon.bat
```

| File | Purpose |
|---|---|
| `mdviewer.py` | Windows-compatible Python viewer source |
| `requirements-windows.txt` | Runtime and EXE-build dependencies |
| `start.bat` | Installs missing Python packages and launches the viewer |
| `build-exe.bat` | Builds the portable EXE with PyInstaller |
| `create-desktop-icon.bat` | Creates a desktop shortcut to the launcher |

---

## Project links

- **Repository:** https://github.com/sayan08880/MD-FILE-VIEWER
- **Windows source:** https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Windows
- **Linux edition:** https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Linux

---

**MD Viewer — Windows Edition**  
*A simple, focused Markdown reader for Windows.*
