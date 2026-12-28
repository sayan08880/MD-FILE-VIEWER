# MD VIEWER

**A lightweight, read-only Markdown viewer available across Android, Linux, Windows and the Web.**

MD VIEWER turns Markdown source into a readable document with a clean interface. The project contains four platform editions, but they do not all have the same feature set or rendering engine. This README is the central guide to the versions, features, installation paths and known differences.

<p align="center">
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Android">Android</a> ·
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Linux">Linux</a> ·
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Windows">Windows</a> ·
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/blob/main/index.html">Web</a>
</p>

---

## Contents

- [Platform overview](#platform-overview)
- [What MD VIEWER does](#what-md-viewer-does)
- [Platform feature comparison](#platform-feature-comparison)
- [Android edition](#android-edition)
- [Linux edition](#linux-edition)
- [Windows edition](#windows-edition)
- [Web edition](#web-edition)
- [How the project works](#how-the-project-works)
- [Markdown compatibility notes](#markdown-compatibility-notes)
- [Privacy and network behaviour](#privacy-and-network-behaviour)
- [Repository structure](#repository-structure)
- [Troubleshooting](#troubleshooting)
- [Contributing and feedback](#contributing-and-feedback)

---

## Platform overview

| Platform | Current files in this repository | Main technology | Main purpose |
|---|---|---|---|
| Android | V1 and V2 APKs | Kotlin, Android WebView, JavaScript | Mobile Markdown reader with enhanced previews in V2 |
| Linux | V2 source and installer | Python, PySide6, Qt WebEngine | Full desktop reader with Mermaid, KaTeX and rich previews |
| Windows | Python source, batch scripts and CI build workflow | Python, PySide6, Qt WebEngine | Desktop reader with core Markdown features |
| Web | `index.html`, `Web/app.js`, `Web/style.css` | HTML, CSS, JavaScript, marked, highlight.js | Browser-based local Markdown file preview |

**Feature parity:** the editions share the goal of reading Markdown, not a single identical implementation. Linux V2 has the richest desktop Markdown renderer. Android V2 adds mobile link and media previews. Windows currently focuses on core reading features and does not render Mermaid or KaTeX. The Web edition is a smaller browser-based file previewer.

## What MD VIEWER does

- Opens Markdown documents for reading; it is not a Markdown authoring tool.
- Converts Markdown syntax into a formatted document.
- Provides platform-specific reading controls and themes.
- Supports code blocks and syntax highlighting where implemented.
- Supports diagrams, mathematics or link previews only in the editions listed below.
- Keeps core local-document reading available without a server account.

Typical supported Markdown file extensions in the desktop editions are `.md`, `.markdown`, `.mdown` and `.mkd`. The Web file picker accepts `.md`, `.markdown` and `.txt`.

---

## Platform feature comparison

This table describes the current implementations and documentation in this repository. “Partial” means support depends on the platform renderer, file type, network or content syntax.

| Feature | Android V1 | Android V2 | Linux V2 | Windows | Web |
|---|:---:|:---:|:---:|:---:|:---:|
| Markdown reading | Yes | Yes | Yes | Yes | Yes |
| Dark theme | Yes | Yes | Yes | Yes | Yes |
| Light theme | Yes | Yes | Yes | Yes | Yes |
| Additional OLED theme | — | — | — | — | Yes |
| Table of contents | Yes | Yes | Yes | Yes | — |
| In-document search | Yes | Yes | Yes | Yes | — |
| Zoom controls | Yes | Yes | Yes | Yes | — |
| Tables and task lists | Yes | Yes | Yes | Yes | Yes |
| Code highlighting | Yes | Yes | Yes | Yes | Yes |
| Mermaid diagrams | Existing support | Improved support | Yes | No | No |
| Mathematical rendering / KaTeX | Documented support | Documented support | Yes | No | No |
| Callouts / admonitions | Renderer-dependent | Renderer-dependent | Yes | No dedicated syntax | No |
| Highlighted text syntax | Renderer-dependent | Renderer-dependent | Yes | No | No |
| Definition lists | Renderer-dependent | Renderer-dependent | Yes | No | No |
| Plain URL detection | Basic | Improved | Yes, optional dependency | Standard Markdown links | Standard Markdown links |
| Website preview cards | — | Yes | Yes, supported URLs | No | No |
| GitHub repository previews | — | Yes | Yes | No | No |
| YouTube previews | Basic | Yes | Yes | No | No |
| HTML5 video | Basic | Yes | Supported media | Not a dedicated feature | Not documented as a feature |
| Drag and drop | — | — | Yes | Yes | Yes |
| Automatic reload after disk changes | — | — | Yes | Yes | No |
| Read-only | Yes | Yes | Yes | Yes | Yes |

A dash means the feature is not listed as part of that edition's documented feature set. It does not necessarily mean the underlying platform could never support it.

---

## Android edition

<sub><b>Native Android application · Kotlin · Android WebView</b></sub>

The Android folder contains two installable builds:

- **V1:** original Markdown reader.
- **V2:** enhanced reader with richer link previews, media handling and improved Mermaid integration.

### Download

| Build | APK | Size in repository |
|---|---|---:|
| V1 | [MD.apk](Android/MD.apk) | About 3.7 MB |
| V2 | [MDV2.apk](Android/MDV2.apk) | About 3.7 MB |

[Open Android documentation](Android/README.md)

### V1 — core reader

- Dark and light themes.
- Markdown rendering for headings, paragraphs, lists, tables, blockquotes, links and images.
- Task lists and strikethrough.
- Syntax-highlighted code blocks.
- Table of contents generated from headings.
- Search within the open document, including next/previous matches and match highlighting.
- Zoom controls.
- Android file picker and local document resources.
- External browser handling for web links.
- Existing Mermaid support as documented for the original renderer.

### V2 — enhanced reader

V2 builds on the V1 reading experience and adds or improves:

- **Mermaid:** improved diagram rendering using a local Mermaid JavaScript library.
- **Clickable plain URLs:** detects web addresses written without Markdown link syntax.
- **Website preview cards:** can show available title, description and preview image metadata.
- **GitHub repository cards:** can show repository name, description, language, stars and forks when public metadata is available.
- **YouTube previews:** recognises supported links and can show a thumbnail and video destination.
- **HTML5 video:** displays compatible video content through WebView.
- **Emoji shortcodes:** converts examples such as `:rocket:`, `:smile:`, `:heart:` and `:fire:`.
- **Local media:** improved handling of local image and video resources.

Preview information is not guaranteed for every URL. It can depend on internet access, the destination site's metadata, API availability and WebView restrictions. YouTube playback may need to open in an external browser.

### Install Android APK

1. Download `MD.apk` or `MDV2.apk` from the table above.
2. Open the downloaded APK on your Android device.
3. If Android asks, allow installation from the browser or file manager used to download the file.
4. Install and launch **MD VIEWER**.
5. Open a Markdown document with the app or use its document picker.

**Updating V1 to V2:** Android only permits an in-place update when the package identity and signing certificate are compatible. If Android refuses the update, the builds may need to be installed separately or the previous build uninstalled. Uninstalling an app can remove its local app data.

### Android architecture

```mermaid
flowchart TD
    A[Android user] --> B[MD VIEWER Kotlin app]
    B --> C[Choose Markdown document]
    C --> D[Markdown processing]
    D --> E[HTML document]
    E --> F[Android WebView]
    F --> G[Formatted Markdown]
    F --> H[Mermaid in V2]
    F --> I[Link and media previews in V2]
    H --> J[Rendered diagram]
    I --> K[Preview content]
    G --> L[Readable document]
    J --> L
    K --> L
```

**Technology:** Kotlin, Android SDK, Android WebView, HTML, CSS, JavaScript, CommonMark-based Markdown processing, Mermaid.js and Gradle build tooling.

> The repository currently contains APK releases and Android documentation, not the complete Android Gradle source project. Rebuilding the APK from source therefore requires the original Android project files.

---

## Linux edition

<sub><b>Linux V2 · Python · PySide6 · Qt WebEngine</b></sub>

Linux V2 is the most feature-rich desktop implementation in this repository. It includes a black glass-style interface, a resizable table-of-contents sidebar, document search, rich Markdown extensions and locally bundled diagram/math libraries.

[Open Linux documentation](Linux/README.md) · [Browse Linux files](Linux/)

### Main features

**Reading and navigation**
- Open documents from the toolbar, command line or drag and drop.
- Automatically build a table of contents from headings.
- Navigate to document sections from the sidebar.
- Search within the document; use Escape to close the find overlay.
- Watch the opened file and reload it after changes on disk.
- Zoom in, zoom out and reset zoom.
- Switch between dark and light themes.
- Hide or show the toolbar and sidebar.

**Markdown rendering**
- Headings, paragraphs, links, images and lists.
- Tables, strikethrough, task lists and footnotes.
- Definition lists.
- Heading anchors.
- YAML front matter recognition.
- Pygments syntax highlighting.
- Highlighted text using `==text==`.
- Callouts using `[!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]` and `[!CAUTION]`.
- Inline and display mathematics using KaTeX.
- Mermaid flowcharts, sequence diagrams and other diagram types supported by the bundled Mermaid version.

**Rich links and media**
- Plain URL detection when the optional linkify dependency is installed.
- Supported website preview cards.
- GitHub repository previews.
- YouTube thumbnail/link previews.
- Supported video content.
- Emoji shortcodes when the optional emoji package is installed.
- Improved local image and video resource handling. The source applies a 50 MB threshold for local media embedding.

### Linux installation — automatic distribution detection

The Linux V2 installer reads `/etc/os-release` and supports three package-manager families:

| Linux family | Package manager | Examples |
|---|---|---|
| Debian-based | APT | Debian, Ubuntu, Linux Mint, Pop!_OS |
| Red Hat-based | DNF (YUM fallback) | Fedora, RHEL, Rocky Linux, AlmaLinux |
| Arch-based | Pacman | Arch, Manjaro, EndeavourOS |

Clone the repository and run the installer as your normal user (not with sudo):

```bash
git clone https://github.com/sayan08880/MD-FILE-VIEWER.git
cd MD-FILE-VIEWER
bash Linux/install.sh
```

The installer uses the detected system package manager for Python prerequisites and creates an isolated environment at `~/.Apps/mdviewer/.venv` for application dependencies. It also creates an `MD Viewer.desktop` shortcut in your configured Desktop folder and registers the app in the application menu, both using the bundled SVG icon. See the [Linux installation guide](Linux/README.md#install-on-linux) for details.

Launch from the application menu, or run:

```bash
~/.Apps/mdviewer/.venv/bin/python ~/.Apps/mdviewer/mdviewer.py
```

Open a specific file:

```bash
~/.Apps/mdviewer/.venv/bin/python ~/.Apps/mdviewer/mdviewer.py ~/Documents/notes.md
```

### Run Linux directly from the repository

After installing the required dependencies:

```bash
python Linux/mdviewer.py
python Linux/mdviewer.py ~/Documents/notes.md
```

Keep the runtime files together:

```text
Linux/
├── mdviewer.py
├── mdviewer.svg
├── mermaid.min.js
└── katex.min.js
```

### Linux keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + O` | Open a Markdown file |
| `Ctrl + H` | Show or hide the top toolbar |
| `Ctrl + S` | Show or hide the table of contents |
| `Ctrl + T` | Switch dark / light theme |
| `Ctrl + F` | Open find in page |
| `Esc` | Close find in page |
| `Ctrl + =` | Zoom in |
| `Ctrl + -` | Zoom out |
| `Ctrl + 0` | Reset zoom |

### Linux rendering pipeline

```mermaid
flowchart TD
    A[Markdown file] --> B[Python file reader]
    B --> C[markdown-it-py]
    C --> D{Document content}
    D --> E[Markdown elements]
    D --> F[Pygments code]
    D --> G[Mermaid blocks]
    D --> H[KaTeX mathematics]
    D --> I[URL and media previews]
    E --> J[Generated HTML]
    F --> J
    G --> J
    H --> J
    I --> J
    J --> K[Qt WebEngine]
    K --> L[Reader interface]
    L --> M[TOC, search, zoom and themes]
```

### Uninstall Linux

From the repository directory:

```bash
bash Linux/uninstall.sh
```

The uninstaller removes the installed MD VIEWER runtime and desktop entry. It does not delete your Markdown documents or remove system packages installed for the application.

---

## Windows edition

<sub><b>Windows desktop · Python · PySide6 · Qt WebEngine</b></sub>

The Windows edition is a read-only desktop reader with a dark/light glass-style interface. It has core navigation and Markdown features, but is **not feature-equivalent to Linux V2**.

[Open Windows documentation](Windows/README.md) · [Browse Windows files](Windows/)

### Features

- Open Markdown documents using the file picker or drag and drop.
- Table-of-contents sidebar with heading navigation.
- Find text in the current document.
- Dark and light themes.
- Zoom in, zoom out and reset.
- Hide/show the toolbar and sidebar.
- Automatic file reload after the opened file changes on disk.
- Relative local image and link paths.
- External HTTP, HTTPS and mail links open with the Windows default application.
- Local links to other supported Markdown files can open in MD VIEWER.
- Pygments syntax highlighting.
- Tables, strikethrough, task lists, footnotes and heading anchors.
- Basic raw HTML parsing, with scripts blocked by the generated page's Content Security Policy.

Supported extensions: `.md`, `.markdown`, `.mdown` and `.mkd`.

### Important Windows limitations

- Mermaid code blocks are **not** rendered as diagrams.
- KaTeX/MathJax mathematical rendering is **not** implemented.
- No dedicated callout/admonition, highlighted-text or definition-list extension.
- No Markdown editing, PDF export or tabbed multi-document interface.
- Remote images need an internet connection.
- The portable EXE is not a signed Windows installer.

### Run from source

1. Install Python 3 for Windows and enable **Add Python to PATH**.
2. Clone or download this repository.
3. Open the `Windows` directory.
4. Double-click `start.bat`, or run:

```powershell
cd Windows
.\start.bat
```

The launcher checks for Python and installs the packages from `requirements-windows.txt` if needed.

Manual dependency installation:

```powershell
py -3 -m pip install -r requirements-windows.txt
.\start.bat
```

Open a document from the command line:

```powershell
.\start.bat "C:\path\to\notes.md"
```

### Build a portable Windows EXE

On a Windows computer with Python installed:

```powershell
cd Windows
.\build-exe.bat
```

The local build script creates `Windows\dist\MD Viewer.exe` when the build succeeds.

A GitHub Actions workflow is also included at `.github/workflows/build-windows-exe.yml`. It can be started manually from the repository's **Actions** tab. Download the `MD-Viewer-Windows-Portable` artifact after a successful run. The workflow artifact is temporary and has a configured retention period.

The EXE is unsigned, so Windows SmartScreen or antivirus software may show a warning. Review the source and build before running an executable.

### Windows keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + O` | Open a Markdown file |
| `Ctrl + S` | Show or hide the contents sidebar |
| `Ctrl + T` | Switch dark / light theme |
| `Ctrl + F` | Focus find in page |
| `Ctrl + -` | Zoom out |
| `Ctrl + =` | Zoom in |
| `Ctrl + 0` | Reset zoom |
| `Ctrl + H` | Hide or show the toolbar |

### Windows rendering flow

```mermaid
flowchart TD
    A[Windows user] --> B[start.bat]
    B --> C[Python environment]
    C --> D[PySide6 application]
    D --> E[markdown-it-py]
    E --> F[Pygments highlighting]
    F --> G[Generated HTML]
    G --> H[Qt WebEngine]
    H --> I[Rendered Markdown]
    J[build-exe.bat or GitHub Actions] --> K[PyInstaller]
    K --> L[Portable EXE]
```

---

## Web edition

<sub><b>Browser-based · HTML · CSS · JavaScript</b></sub>

The Web edition is a lightweight Markdown preview page. It runs in the browser and reads a document selected from the user's device. It does not upload the selected Markdown file to a project backend.

[Open the Web entry page](index.html) · [Browse Web assets](Web/)

### Features

- Select a local `.md`, `.markdown` or `.txt` file.
- Drag and drop a supported file into the viewer.
- Render Markdown using the `marked` JavaScript library with GitHub-Flavored Markdown options.
- Highlight code using highlight.js.
- Switch between **Dark Glass**, **Light** and **OLED Black** themes.
- Remember the selected theme in browser local storage.
- Load a built-in sample Markdown document.
- Clear the current document.
- Use `Ctrl + O` / `Cmd + O` to open the file picker.

### Use the Web edition

1. Open `index.html` in a modern browser.
2. Select **Open .md** and choose a local file, or drag a Markdown file onto the viewer.
3. Choose a theme from the theme menu.
4. Use **Sample** to load the example document or **Clear** to reset the viewer.

The page can be hosted as static files on a static web host. The repository itself contains the HTML, CSS and JavaScript files; no backend API is implemented in the Web edition.

### Web limitations

- No table-of-contents sidebar, in-document search or zoom controls are implemented.
- Mermaid and KaTeX rendering are not implemented.
- Website, GitHub and YouTube preview cards are not implemented.
- The Web edition does not watch local files for changes after they are loaded.
- Markdown is rendered in the browser; it is not edited or saved by the app.
- The page loads Markdown and syntax-highlighting libraries/styles from public CDNs, so those resources need network access unless separately made available locally.
- The selected local file is read by the browser's FileReader API. Browser security rules apply to local files and remote content.

### Web rendering flow

```mermaid
flowchart TD
    A[Open index.html] --> B[Choose file or drag and drop]
    B --> C[Browser FileReader]
    C --> D[Markdown text]
    D --> E[marked parser]
    E --> F[HTML content]
    F --> G[Viewer page]
    G --> H[highlight.js code highlighting]
    I[Theme menu] --> J[Save theme in localStorage]
    J --> G
```

---

## How the project works

Each edition uses a platform-appropriate interface and renderer. The high-level workflow is similar:

```mermaid
flowchart TD
    A[User selects a Markdown file] --> B{Platform edition}
    B --> C[Android]
    B --> D[Linux]
    B --> E[Windows]
    B --> F[Web]
    C --> G[Platform Markdown processing]
    D --> G
    E --> G
    F --> G
    G --> H[HTML or WebView document]
    H --> I[Readable Markdown]
    I --> J[Platform-specific controls]
```

### Technology by platform

| Platform | Main technologies |
|---|---|
| Android | Kotlin, Android SDK, Android WebView, JavaScript, HTML, CSS, Mermaid.js |
| Linux | Python 3, PySide6, Qt WebEngine, markdown-it-py, mdit-py-plugins, Pygments, Mermaid.js, KaTeX |
| Windows | Python 3, PySide6, Qt WebEngine, markdown-it-py, mdit-py-plugins, Pygments, PyInstaller |
| Web | HTML5, CSS, JavaScript, marked, highlight.js, browser FileReader and localStorage |

### Document lifecycle

```mermaid
sequenceDiagram
    actor Reader
    participant Viewer as MD VIEWER
    participant Parser as Markdown renderer
    participant Output as Document view
    Reader->>Viewer: Select a Markdown file
    Viewer->>Viewer: Read local file content
    Viewer->>Parser: Pass Markdown text
    Parser->>Parser: Parse supported syntax
    Parser-->>Viewer: Return rendered HTML
    Viewer->>Output: Display document
    Output-->>Reader: Show readable content
```

---

## Markdown compatibility notes

Markdown is not rendered identically by every engine. A document may look different between Android, Linux, Windows and Web because each edition uses a different implementation and extension set.

For the most advanced documented desktop Markdown features, use **Linux V2**. For Android-specific link and media previews, use **Android V2**.

### Mermaid example

Linux V2 and Android V2 are the editions documented to render Mermaid diagrams. Windows and Web currently show Mermaid fenced blocks as code/text rather than drawing a diagram.

```mermaid
flowchart LR
    A[Markdown source] --> B{Renderer}
    B -->|Linux V2| C[Mermaid diagram]
    B -->|Android V2| D[Mermaid diagram]
    B -->|Windows| E[Code block]
    B -->|Web| F[Code block]
```

### Mathematical notation

- Linux V2: KaTeX rendering is included.
- Windows: no KaTeX or MathJax renderer.
- Web: no mathematical renderer is configured.
- Android: math support is described in the Android documentation as renderer-dependent; do not assume every math expression is supported in every APK.

### Preview and online content

Link previews and remote media need a network connection. A destination can block metadata requests, restrict embedding or change its API. A missing preview does not necessarily mean the Markdown link is invalid.

---

## Privacy and network behaviour

- The desktop and Web editions are designed for reading local documents, not uploading them to a MD VIEWER account.
- The Web edition reads the selected file in the browser using FileReader.
- Linux and Windows load the file selected by the user and render it locally in the desktop application.
- Android reads documents through Android's document/file access mechanisms.
- Linux V2 and Android V2 can request external metadata or media for supported previews.
- Remote images, videos, thumbnails, fonts or CDN-hosted scripts/styles may contact their respective hosting services.
- The Web edition loads `marked` and highlight.js assets from public CDNs in the current HTML.
- Windows applies a Content Security Policy that blocks scripts embedded in Markdown content. Do not assume arbitrary embedded HTML/JavaScript is supported across all editions.

Only open Markdown documents from sources you trust. External links and remote media can contact third-party services.

---

## Repository structure

```text
MD-FILE-VIEWER/
├── Android/
│   ├── MD.apk                 # Android V1 APK
│   ├── MDV2.apk               # Android V2 APK
│   └── README.md              # Android feature and version guide
├── Linux/
│   ├── mdviewer.py            # Linux V2 application
│   ├── mdviewer.svg           # Linux app icon
│   ├── mermaid.min.js         # Local Mermaid library
│   ├── katex.min.js           # Local KaTeX library
│   ├── install.sh             # APT / DNF / Pacman auto-detecting installer
│   ├── uninstall.sh           # Linux uninstaller
│   └── README.md              # Linux guide
├── Windows/
│   ├── mdviewer.py            # Windows desktop application
│   ├── requirements-windows.txt
│   ├── start.bat              # Source launcher
│   ├── build-exe.bat          # Local PyInstaller build
│   ├── create-desktop-icon.bat
│   └── README.md              # Windows guide
├── Web/
│   ├── app.js                 # Browser file loading and Markdown rendering
│   └── style.css              # Web themes and layout
├── .github/
│   └── workflows/
│       └── build-windows-exe.yml
├── index.html                 # Web entry page
├── mdviewer.py                # Earlier/shared desktop source
├── mdviewer.svg               # Project icon
└── README.md                  # This overview
```

---

## Troubleshooting

| Problem | Platform | What to check |
|---|---|---|
| APK cannot update an existing install | Android | Package identity and signing certificate may differ. |
| Android preview does not appear | Android V2 | Check internet access and whether the destination exposes metadata. |
| YouTube video does not play inside the app | Android | Try opening the video destination in an external browser. |
| Installer says a file is missing | Linux | Clone/download the complete repository and keep the Linux runtime files together. |
| Linux installer rejects sudo | Linux | Run `bash Linux/install.sh` as your normal user. |
| Linux package manager cannot find a package | Linux | Refresh APT, DNF or Pacman metadata for your distribution, then retry. |
| Mermaid appears as code | Linux | Confirm `Linux/mermaid.min.js` is present beside `mdviewer.py`. |
| Math is not rendered | Linux | Confirm `Linux/katex.min.js` is present and use supported dollar-delimited syntax. |
| Python was not found | Windows | Install Python 3 and enable Add Python to PATH. |
| Windows EXE shows a warning | Windows | The build is unsigned; verify the source/build before running. |
| Markdown file does not open in Web | Web | Use a supported extension and select the file through the browser picker. |
| Web page has no syntax highlighting | Web | Check network access to the highlight.js CDN stylesheet/script. |
| Web theme does not persist | Web | Check whether browser local storage is enabled for the page. |

For platform-specific steps, see the linked Android, Linux and Windows guides above.

---

## Contributing and feedback

Bug reports and feature suggestions are welcome. When reporting a rendering issue, include:

1. Platform and operating system version.
2. MD VIEWER edition (Android V1/V2, Linux V2, Windows or Web).
3. A small Markdown example that reproduces the issue.
4. What you expected and what actually appeared.
5. A screenshot or error message when useful.

Please distinguish platform-specific bugs from Markdown syntax that is not implemented by that edition.

---

## Project links

- **Repository:** https://github.com/sayan08880/MD-FILE-VIEWER
- **Android guide:** https://github.com/sayan08880/MD-FILE-VIEWER/blob/main/Android/README.md
- **Linux guide:** https://github.com/sayan08880/MD-FILE-VIEWER/blob/main/Linux/README.md
- **Windows guide:** https://github.com/sayan08880/MD-FILE-VIEWER/blob/main/Windows/README.md
- **Web entry page:** https://github.com/sayan08880/MD-FILE-VIEWER/blob/main/index.html

---

**MD VIEWER — Read Markdown. Explore Content. Understand Diagrams.**
