# MDViewer — Linux

A clean, view-only Markdown reader built with Python, PySide6 and Qt WebEngine. It provides a black glass-style interface, a table-of-contents sidebar, syntax-highlighted code, diagrams, mathematical notation and rich link previews.

> **Current Linux release: V2.** This guide documents Linux only. Android and Windows instructions are intentionally omitted.

## Contents

- [V1 vs V2](#v1-vs-v2)
- [V2 features](#v2-features)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Install on Linux](#install-on-linux)
- [Run from source](#run-from-source)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Project structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Uninstall](#uninstall)

---

## V1 vs V2

V1 introduced the core desktop Markdown reader. V2 retains the reading workflow and significantly expands Markdown rendering, rich content and the Linux installation experience.

| Area | Linux V1 | Linux V2 |
|---|---|---|
| Markdown | CommonMark, tables, strikethrough | Expanded syntax and plugin support |
| Code | Pygments syntax highlighting | Pygments plus Mermaid code-block rendering |
| Diagrams | Not included in the original renderer | Mermaid.js |
| Mathematics | Not included in the original renderer | KaTeX, inline and display math |
| Markdown extras | Tables, tasks, footnotes, heading anchors | Adds definition lists, dollar math, callouts and highlighted text |
| URLs | Standard Markdown links | Plain URL detection and rich previews |
| Media | Standard image rendering | Video handling and YouTube previews |
| GitHub | Normal links | Repository preview cards |
| Find | Toolbar search field | Centered find overlay and Escape-to-close |
| Sidebar | Table of contents | Animated, resizable sidebar |
| Installation | Run the Python source; register a desktop entry | Cross-distribution installer and uninstaller |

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

V2 expects `mermaid.min.js` and `katex.min.js` beside `mdviewer.py`. Keep the complete Linux folder together.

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

The V2 rendering pipeline:

```mermaid
flowchart TD
    A[Markdown file] --> B[Python file reader]
    B --> C[markdown-it-py parser]
    C --> D{Content}
    D --> E[Markdown HTML]
    D --> F[Pygments code highlighting]
    D --> G[KaTeX math]
    D --> H[Mermaid diagrams]
    D --> I[URL and media previews]
    E --> J[Qt WebEngine]
    F --> J
    G --> J
    H --> J
    I --> J
    J --> K[Rendered reader]
    K --> L[TOC, search, zoom and themes]
```

| Component | Responsibility |
|---|---|
| PySide6 / Qt Widgets | Main window, toolbar, dialogs and sidebar |
| Qt WebEngine | Displays rendered HTML |
| markdown-it-py | Parses Markdown |
| mdit-py-plugins | Anchors, footnotes, definition lists, math and task lists |
| Pygments | Syntax highlighting |
| Mermaid.js | Diagrams |
| KaTeX | Mathematical notation |
| Qt Network | Retrieves metadata for supported link previews |

### Rendering sequence

1. The user opens a Markdown document.
2. Python reads it as UTF-8.
3. markdown-it-py parses the document and enabled plugins process extra syntax.
4. Pygments prepares highlighted code.
5. Mermaid and KaTeX render diagrams and math in the WebEngine page.
6. Qt WebEngine displays the result.
7. The table of contents provides heading navigation.

---

## Requirements

A graphical desktop session and an internet connection for the first installation are required. The installer detects the distribution from `/etc/os-release`, installs system-level Python prerequisites with the matching package manager, and installs MDViewer libraries in an isolated virtual environment.

| Linux family | Package manager | System prerequisites |
|---|---|---|
| Debian-based (Debian, Ubuntu, Linux Mint, Pop!_OS) | APT | `python3`, `python3-venv`, `python3-pip` |
| Red Hat-based (Fedora, RHEL, Rocky Linux, AlmaLinux) | DNF (YUM fallback) | `python3`, `python3-pip` |
| Arch-based (Arch, Manjaro, EndeavourOS) | Pacman | `python`, `python-pip` |

PySide6, markdown-it-py, mdit-py-plugins, Pygments, linkify-it-py and emoji are installed inside `~/.Apps/mdviewer/.venv`. This avoids conflicts with system-managed Python packages.

---

## Install on Linux

### 1. Download the repository

```bash
git clone https://github.com/sayan08880/MD-FILE-VIEWER.git
cd MD-FILE-VIEWER
```

### 2. Run the installer

Run as your normal user — **do not run the script with sudo**. It detects your distribution and requests sudo only for system package installation.

```bash
bash Linux/install.sh
```

The installer:

1. Reads `/etc/os-release` to identify the Linux distribution.
2. Selects APT, DNF (or YUM fallback), or Pacman.
3. Installs Python and virtual-environment prerequisites.
4. Copies the application and local JavaScript libraries into `~/.Apps/mdviewer`.
5. Creates an isolated Python environment at `~/.Apps/mdviewer/.venv` and installs the required libraries.
6. Registers MDViewer in the desktop application menu and Markdown MIME types when supported by desktop utilities.
7. Creates an executable `MDViewer.desktop` shortcut in your configured Desktop folder (or `~/Desktop` as a fallback), using the bundled SVG icon.

### 3. Launch the application

Open **MDViewer** from the application menu, or run:

```bash
~/.Apps/mdviewer/.venv/bin/python ~/.Apps/mdviewer/mdviewer.py
```

From a terminal (the installer adds the `md` command):

```bash
md notes.md        # open a file
md --version       # MDViewer v2
```

Open a file directly:

```bash
~/.Apps/mdviewer/.venv/bin/~/.Apps/mdviewer/.venv/bin/python ~/.Apps/mdviewer/mdviewer.py ~/Documents/notes.md
```

---

## Run from source

If the dependencies are already installed, run V2 from the repository root:

```bash
python Linux/mdviewer.py
```

To open a document:

```bash
python Linux/mdviewer.py ~/Documents/notes.md
```

Keep these runtime files together:

```text
Linux/
├── mdviewer.py
├── mdviewer.svg
├── mermaid.min.js
└── katex.min.js
```

The JavaScript files provide Mermaid and KaTeX support. If a library file is missing, its feature cannot be loaded.

---

## Opening Markdown files

Supported extensions:

- `.md`
- `.markdown`
- `.mdown`
- `.mkd`

Open a document using the toolbar, a terminal argument or drag and drop. After installation, the desktop entry registers Markdown MIME types. If another application opens the file by default, use your file manager's **Open With** option to select MDViewer.

---

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + O` | Open a Markdown file |
| `Ctrl + H` | Show or hide the top toolbar |
| `Ctrl + S` | Show or hide the table of contents |
| `Ctrl + T` | Switch dark / light theme |
| `Ctrl + Shift + A` | Open or close the AI chat panel |
| `Ctrl + F` | Open find in page |
| `Esc` | Close find in page |
| `Ctrl + =` | Zoom in |
| `Ctrl + -` | Zoom out |
| `Ctrl + 0` | Reset zoom |

---

## AI chat — Gemini online AI and Ollama local AI

Linux V2 supports two AI providers in the same chat panel. Open the panel with **Ctrl + Shift + A**. The Markdown reader works normally even if you do not configure either provider.

### Online AI: Google Gemini

1. Create an API key at [Google AI Studio](https://aistudio.google.com/apikey).
2. Type `/connectca` in the AI panel.
3. Paste the key into the connection dialog and press **Connect**.
4. Ask questions about the currently open Markdown document.

The key is saved at `~/.config/mdviewer/gemini_key` with permissions restricted to the current user. Gemini uses document context to answer. For documents over 8,000 characters, the RAG pipeline creates heading-based chunks and ranks them using keyword matching and Gemini embeddings, then supplies up to six relevant excerpts.

### Local AI: Ollama

Ollama runs models on your own computer and does not require a Gemini API key.

1. Install Ollama using the [official Linux instructions](https://ollama.com/download/linux).
2. Ensure the Ollama service is running.
3. Download a chat model:

```bash
ollama pull llama3.2
```

4. Optional: download an embedding model for better semantic document retrieval:

```bash
ollama pull nomic-embed-text
```

5. Open the MD VIEWER AI panel and type `/connectla`. If one chat model is installed, it is selected automatically.

The app communicates with Ollama through its local API at `http://127.0.0.1:11434`. You can select a model with `/la model-name`, or list available models with `/laall`.

### AI commands

| Command | Description |
|---|---|
| `/connectca` | Connect Google Gemini |
| `/connectla` | Connect local Ollama |
| `/la name` | Select one or more local chat models |
| `/laall` | List local chat and embedding models |
| `/statusla` | Show Ollama connection, selected/loaded models, RAM, CPU and GPU information |
| `/statusca` | Show Gemini model and connection status |
| `/use` | Show Gemini key and usage information |
| `/clear` | Clear the current chat history |
| `/help` | Show built-in help |

### How RAG works

Documents up to 8,000 characters are supplied as full context. Longer documents are split into heading-aware chunks. Keyword ranking is always available. If an Ollama embedding model is installed, the app also performs embedding-based retrieval and combines the rankings to select relevant excerpts. Gemini uses Gemini embeddings for its online retrieval path.

```mermaid
flowchart TD
    A[Open Markdown document] --> B{Document length}
    B -->|Up to 8000 characters| C[Full document context]
    B -->|Long document| D[Heading-based chunks]
    D --> E[Keyword retrieval]
    D --> F[Optional embeddings]
    G[Question] --> H[Query embedding]
    E --> I[Hybrid ranking]
    F --> I
    H --> I
    I --> J[Relevant excerpts]
    C --> K[Selected AI provider]
    J --> K
    K --> L[Answer in chat]
```

### Privacy

- **Gemini:** the question and document context/excerpts required for retrieval and generation are sent to Google's Gemini API. Review Google's current API terms and data practices before using confidential files.
- **Ollama:** prompts and document context are sent to the local Ollama service at `127.0.0.1:11434`. Local model inference and optional embeddings run on your computer.
- AI is optional. Reading Markdown does not require an AI provider or internet access beyond any external preview features you use.

---

## Project structure

Linux V2 files:

```text
MD-FILE-VIEWER/
├── Linux/
│   ├── mdviewer.py          # V2 Linux application
│   ├── chat.py              # Gemini + Ollama AI chat panel
│   ├── local.py             # Ollama connection, models and system status
│   ├── rag.py               # Document chunking and hybrid retrieval
│   ├── mdviewer.svg         # Application icon
│   ├── mermaid.min.js       # Mermaid diagram library
│   ├── katex.min.js         # KaTeX math library
│   ├── install.sh           # Arch Linux installer
│   ├── uninstall.sh         # Linux uninstaller
│   └── README.md            # Linux documentation
├── mdviewer.py              # Earlier shared / V1 source
└── README.md                # Repository overview
```

The installer copies the four runtime files into:

```text
~/.Apps/mdviewer/
```

The application-menu entry is stored at:

```text
~/.local/share/applications/mdviewer.desktop
```

An additional clickable desktop shortcut is created automatically at the user's configured XDG Desktop folder (normally `~/Desktop/MDViewer.desktop`). Both entries use the bundled `mdviewer.svg` icon. Some desktop environments may ask you to confirm **Allow Launching** the first time you use the desktop shortcut.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Installer reports a missing file | Clone the repository or extract the complete package. |
| Installer says not to use sudo | Run `bash Linux/install.sh` as your normal user. |
| APT, DNF or Pacman cannot find a package | Refresh your distribution's package metadata, then retry. |
| Application does not start | Launch it from a terminal and inspect the error output. |
| Mermaid appears as source code | Check that `mermaid.min.js` is beside `mdviewer.py`. |
| Math is not rendered | Check that `katex.min.js` is beside `mdviewer.py` and use supported dollar math syntax. |
| Link preview does not appear | Check your internet connection; some sites block metadata requests. |
| Emoji shortcodes do not convert | Check that `python-emoji` is installed. |
| Plain URLs are not detected | Check that `python-linkify-it-py` is installed. |
| Another app opens Markdown files | Choose MDViewer through the file manager's **Open With** option. |
| File changes are not visible | Save the document again and allow the file watcher to reload it. |

For diagnostic output:

```bash
python ~/.Apps/mdviewer/mdviewer.py ~/Documents/notes.md
```

---

## Uninstall

From the repository directory:

```bash
bash Linux/uninstall.sh
```

The uninstaller removes the MDViewer runtime files from `~/.Apps/mdviewer`, its application-menu entry and desktop shortcut, then refreshes the desktop application database when available.

**Your Markdown documents are not deleted.** System packages installed for the application are not removed.

---

## Technology stack

| Technology | Purpose |
|---|---|
| Python 3 | Application language |
| PySide6 | Desktop interface |
| Qt WebEngine | HTML document display |
| markdown-it-py | Markdown parser |
| mdit-py-plugins | Markdown extensions |
| Pygments | Code highlighting |
| Mermaid.js | Diagram rendering |
| KaTeX | Math rendering |
| Qt Network | Link-preview metadata |

Useful documentation:

- [PySide6](https://doc.qt.io/qtforpython/)
- [Qt WebEngine](https://doc.qt.io/qt-6/qtwebengine-index.html)
- [markdown-it-py](https://github.com/executablebooks/markdown-it-py)
- [Pygments](https://pygments.org/)
- [Mermaid](https://mermaid.js.org/)
- [KaTeX](https://katex.org/)

---

## License

This project is provided as-is for personal and educational use. Add a formal license file if you intend to publish it under a specific open-source license.

