# MD VIEWER — Windows V2

A read-only Markdown desktop viewer built with **Python, PySide6 and Qt WebEngine**. Windows V2 includes a black glass-style interface, document navigation, rich Markdown extensions, Mermaid diagrams, KaTeX mathematics and supported link/media previews.

> **Current Windows version: V2.** This guide covers the Windows edition only.

## Contents

- [V2 highlights](#v2-highlights)
- [Markdown features](#markdown-features)
- [Diagrams and mathematics](#diagrams-and-mathematics)
- [Links and media previews](#links-and-media-previews)
- [Interface and navigation](#interface-and-navigation)
- [Requirements](#requirements)
- [Install and run](#install-and-run)
- [Build a portable EXE](#build-a-portable-exe)
- [Create a desktop shortcut](#create-a-desktop-shortcut)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Project structure](#project-structure)
- [Troubleshooting](#troubleshooting)

---

## V2 highlights

- Modern black glass-style desktop interface with dark and light themes.
- Read-only Markdown viewer; the source document is never modified.
- Automatically generated table of contents with heading navigation.
- Search overlay with match navigation and Escape-to-close behaviour.
- Mermaid diagram rendering and KaTeX math rendering.
- Pygments syntax-highlighted code blocks.
- Footnotes, task lists, definition lists, heading anchors and YAML front matter handling.
- GitHub-style callouts and highlighted text.
- Plain URL detection and supported website/GitHub/YouTube preview cards.
- Supported video links and local media handling.
- Drag and drop, command-line file opening and automatic reload when the opened file changes.
- Portable single-file Windows EXE build.

## Markdown features

| Feature | Windows V2 support |
|---|---|
| Headings, paragraphs, blockquotes and lists | Yes |
| Tables and strikethrough | Yes |
| Task lists | Yes |
| Footnotes | Yes |
| Heading anchors / table of contents | Yes |
| Definition lists | Yes |
| YAML front matter recognition | Yes |
| Code blocks | Pygments syntax highlighting |
| Callouts | NOTE, TIP, IMPORTANT, WARNING and CAUTION |
| Highlighted text | `==highlighted text==` |
| Inline and display mathematics | KaTeX |
| Mermaid fenced blocks | Mermaid.js |
| Plain URL detection | linkify-it-py |
| Emoji shortcodes | emoji package (when installed) |

Supported file extensions: `.md`, `.markdown`, `.mdown` and `.mkd`.

### Callout example

> [!NOTE]
> This is a Windows V2 callout.

### Highlight example

This phrase contains ==highlighted text==.

## Diagrams and mathematics

Mermaid diagrams are rendered from fenced code blocks:

```mermaid
flowchart TD
    A[Open Markdown] --> B[Parse document]
    B --> C{Content type}
    C -->|Text| D[Render HTML]
    C -->|Mermaid| E[Mermaid.js]
    C -->|Math| F[KaTeX]
    D --> G[Qt WebEngine]
    E --> G
    F --> G
```

Inline mathematics: $E = mc^2$

Display mathematics:

```math
\int_0^1 x^2\,dx = \frac{1}{3}
```

The Windows folder must keep `mermaid.min.js` and `katex.min.js` beside `mdviewer.py`. The portable EXE build embeds both libraries.

## Links and media previews

Windows V2 can enhance supported plain URLs and Markdown links with preview cards. Depending on the destination and available metadata, this includes:

- Website title, description and preview image.
- Public GitHub repository details.
- YouTube thumbnail and destination link.
- Supported video URLs rendered in a media player.
- Local images and supported video resources.

Preview requests require internet access. Some websites block metadata requests or embedding, so a preview is not guaranteed for every URL. The application restricts preview requests to public web destinations and does not treat a missing preview as an invalid Markdown link.

## Interface and navigation

- Open files using the toolbar, file picker, drag and drop or a command-line argument.
- Browse document headings in the table-of-contents sidebar.
- Search within the current document.
- Zoom in, zoom out and reset zoom.
- Toggle dark/light theme.
- Hide or show the toolbar and sidebar.
- Reload the rendered document when the watched source file changes.
- Open external links using the Windows default application.

## Requirements

- Windows 10 or later (64-bit recommended).
- Python 3.10 or later; Python 3.11 is used by the automated build.
- Internet connection for the initial dependency installation and online previews.

Install Python from [python.org](https://www.python.org/downloads/) and enable **Add Python to PATH** during setup.

Dependencies are listed in `requirements-windows.txt`:

- PySide6
- markdown-it-py
- mdit-py-plugins
- Pygments
- linkify-it-py
- emoji
- PyInstaller (portable EXE builds)

## Install and run

1. Download or clone the repository.
2. Keep the complete `Windows` folder together.
3. Install Python 3 and ensure it is available on PATH.
4. Double-click `start.bat`.

Or run from PowerShell:

```powershell
cd Windows
.\start.bat
```

The launcher checks for Python and installs the dependencies from `requirements-windows.txt` when the core packages are missing.

Open a specific Markdown file:

```powershell
.\start.bat "C:\path\to\notes.md"
```

Manual dependency installation:

```powershell
py -3 -m pip install -r requirements-windows.txt
py -3 mdviewer.py
```

## Build a portable EXE

### Local Windows build

Open PowerShell in the repository's `Windows` directory and run:

```powershell
.\build-exe.bat
```

After a successful build, the executable is created at:

```text
Windows\dist\MD Viewer.exe
```

The build bundles the application icon, Mermaid and KaTeX libraries. The target computer does not need a separate Python installation.

### GitHub Actions build

The repository includes an automated workflow:

1. Open the repository's **Actions** tab.
2. Select **Build MD Viewer for Windows**.
3. Choose **Run workflow** to start a manual build.
4. Wait for the build job to complete.
5. Download the `MD-Viewer-Windows-V2-Portable` artifact.

The workflow also runs automatically when files inside `Windows/` or the workflow itself are changed. Artifacts are temporary and retained for 30 days.

The EXE is not code-signed. Windows SmartScreen or antivirus software may display a warning; verify the source and build before running it.

## Create a desktop shortcut

Double-click `create-desktop-icon.bat` to create an **MD Viewer** shortcut on the Windows Desktop. The shortcut launches the application through `start.bat`.

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + O` | Open a Markdown file |
| `Ctrl + S` | Show or hide the table of contents |
| `Ctrl + T` | Switch dark/light theme |
| `Ctrl + F` | Open or focus find in page |
| `Escape` | Close find overlay |
| `Ctrl + =` | Zoom in |
| `Ctrl + -` | Zoom out |
| `Ctrl + 0` | Reset zoom |
| `Ctrl + H` | Show or hide the toolbar |

## Rendering architecture

```mermaid
flowchart TD
    A[Markdown file] --> B[Python file reader]
    B --> C[markdown-it-py]
    C --> D{Content}
    D --> E[Markdown extensions]
    D --> F[Pygments]
    D --> G[Mermaid.js]
    D --> H[KaTeX]
    D --> I[Link and media previews]
    E --> J[Generated HTML]
    F --> J
    G --> J
    H --> J
    I --> J
    J --> K[Qt WebEngine]
    K --> L[Windows V2 reader]
```

## Project structure

```text
Windows/
├── mdviewer.py                 # Windows V2 application
├── mdviewer.svg                # Application icon
├── mermaid.min.js              # Mermaid diagram engine
├── katex.min.js                # KaTeX math engine
├── requirements-windows.txt    # Python dependencies
├── start.bat                   # Dependency check and launcher
├── build-exe.bat               # Local PyInstaller build
├── create-desktop-icon.bat     # Desktop shortcut creator
└── README.md                   # Windows V2 documentation
```

Keep the runtime files together when running from source. The EXE build embeds the icon and JavaScript libraries.

## Troubleshooting

**Python was not found**
- Install Python 3 and enable **Add Python to PATH**.
- Restart PowerShell or Command Prompt after installation.

**Dependency installation fails**
- Update pip: `py -3 -m pip install --upgrade pip`.
- Install dependencies manually: `py -3 -m pip install -r requirements-windows.txt`.
- The emoji distribution is named `emoji` on PyPI.

**Mermaid diagrams or math appear as code**
- Confirm `mermaid.min.js` and `katex.min.js` are beside `mdviewer.py`.
- Run the complete Windows folder rather than copying only the Python script.

**Link previews do not appear**
- Check internet access.
- Some websites do not expose preview metadata or block automated requests.

**The portable EXE build fails**
- Run `build-exe.bat` from the Windows folder.
- Confirm that dependency installation completes before building.
- Check whether security software is blocking PyInstaller.

**The application window is blank**
- Update the Windows graphics driver.
- Run `start.bat` from PowerShell to inspect startup errors.

---

## Notes

MD VIEWER Windows V2 is a reader, not an editor. It reads and renders documents without saving changes back to the Markdown source. Remote previews and media may contact third-party websites.

**MD VIEWER — Read Markdown. Explore Content. Understand Diagrams.**
