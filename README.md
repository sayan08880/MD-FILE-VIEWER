# MD FILE VIEWER

**A lightweight, read-only Markdown viewer available across Android, Linux, Windows and the Web.**

MD VIEWER turns Markdown source into a readable document with a clean interface. The project contains four platform editions, but they do not all have the same feature set or rendering engine. This README is the central guide to the versions, features, installation paths and known differences.

<p align="center">
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Android">Android</a> ·
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Linux">Linux</a> ·
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/tree/main/Windows">Windows</a> ·
  <a href="https://github.com/sayan08880/MD-FILE-VIEWER/blob/main/index.html">Web</a>
</p>

## Screenshot gallery

Explore the MD FILE VIEWER interface through these six screenshots. Select any image to open it at full size.

<table>
  <tr>
    <td align="center"><a href="Image/AppPic1.png"><img src="Image/AppPic1.png" alt="MD FILE VIEWER screenshot 1" width="280"></a></td>
    <td align="center"><a href="Image/AppPic2.png"><img src="Image/AppPic2.png" alt="MD FILE VIEWER screenshot 2" width="280"></a></td>
    <td align="center"><a href="Image/AppPic3.png"><img src="Image/AppPic3.png" alt="MD FILE VIEWER screenshot 3" width="280"></a></td>
  </tr>
  <tr>
    <td align="center"><a href="Image/AppPic4.png"><img src="Image/AppPic4.png" alt="MD FILE VIEWER screenshot 4" width="280"></a></td>
    <td align="center"><a href="Image/AppPic5.png"><img src="Image/AppPic5.png" alt="MD FILE VIEWER screenshot 5" width="280"></a></td>
    <td align="center"><a href="Image/AppPic6.png"><img src="Image/AppPic6.png" alt="MD FILE VIEWER screenshot 6" width="280"></a></td>
  </tr>
</table>

---

## Contents

- [Screenshot gallery](#screenshot-gallery)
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
| Windows | V2 Python source, bundled Mermaid/KaTeX assets, batch scripts and CI build workflow | Python, PySide6, Qt WebEngine | Feature-rich desktop Markdown reader with diagrams, math and previews |
| Web | `index.html`, `Web/app.js`, `Web/ai.js`, `Web/rag.js`, `Web/style.css` | HTML, CSS, JavaScript, marked, highlight.js, Mermaid.js | Browser-based Markdown preview with Mermaid, Gemini/Ollama AI and document RAG |

**Feature parity:** the editions share the goal of reading Markdown, not a single identical implementation. Linux V2 and Windows V2 both provide Mermaid diagrams, KaTeX mathematics, rich Markdown extensions and optional AI chat (Gemini + Ollama) with document RAG. Android V2 adds mobile link and media previews. The Web edition is a browser-based previewer with Mermaid diagrams and the same optional Gemini/Ollama AI chat and client-side RAG; it does not include KaTeX, TOC, search or rich link preview cards.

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
| Mermaid diagrams | Existing support | Improved support | Yes | Yes | Yes |
| Mathematical rendering / KaTeX | Documented support | Documented support | Yes | Yes | No |
| Callouts / admonitions | Renderer-dependent | Renderer-dependent | Yes | Yes | No |
| Highlighted text syntax | Renderer-dependent | Renderer-dependent | Yes | Yes | No |
| Definition lists | Renderer-dependent | Renderer-dependent | Yes | Yes | No |
| Plain URL detection | Basic | Improved | Yes, optional dependency | Yes, linkify-it-py | Standard Markdown links |
| Website preview cards | — | Yes | Yes, supported URLs | Yes, supported URLs | No |
| GitHub repository previews | — | Yes | Yes | Yes | No |
| YouTube previews | Basic | Yes | Yes | Yes | No |
| HTML5 video | Basic | Yes | Supported media | Supported video URLs | Not documented as a feature |
| Drag and drop | — | — | Yes | Yes | Yes |
| Automatic reload after disk changes | — | — | Yes | Yes | No |
| Online AI chat (Google Gemini) | — | — | Yes | Yes | Yes |
| Local AI chat (Ollama) | — | — | Yes | Yes | Yes |
| RAG over open Markdown | — | — | Yes (keyword + optional embeddings) | Yes (keyword + optional embeddings) | Yes (client-side keyword / BM25) |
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

Linux V2 is a feature-rich desktop implementation with a black glass-style interface, a resizable table-of-contents sidebar, document search, rich Markdown extensions, locally bundled diagram/math libraries, and an optional AI chat panel. Both Linux V2 and Windows V2 support **online Google Gemini** and **local Ollama** chat, with RAG over the open Markdown document. The **Web** edition also includes Gemini and Ollama chat with client-side RAG. Android does not currently include this AI chat integration.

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

### AI chat: online Gemini + local Ollama (Linux and Windows)

Both desktop editions include an optional AI chat panel for asking questions about the Markdown document currently open. Open it with **Ctrl + Shift + A**.

**Online AI — Google Gemini**
1. Create an API key in [Google AI Studio](https://aistudio.google.com/apikey).
2. Type `/connectca` in the chat, paste the key and press **Connect**.
3. Gemini answers using the open document as context. Larger documents use RAG with heading-based chunks, keyword ranking, Gemini embeddings and hybrid rank fusion (up to six relevant passages).

The key is stored locally at `~/.config/mdviewer/gemini_key` on Linux or under `%USERPROFILE%\.config\mdviewer\` on Windows. The Linux key file is created with user-only permissions.

**Local AI — Ollama**
1. Install [Ollama](https://ollama.com/download) and start its local service.
2. Download a chat model, for example: `ollama pull llama3.2`.
3. Optional: download an embedding model for semantic retrieval, for example: `ollama pull nomic-embed-text`.
4. Type `/connectla` in MD VIEWER. If only one chat model is installed, it is selected automatically.

Local chat requests go to Ollama at `http://127.0.0.1:11434`. The model runs on the user's machine; no Gemini API key is needed. For long documents, RAG splits Markdown by headings and combines keyword retrieval with optional Ollama embeddings. Without an embedding model, keyword retrieval remains available.

**Useful chat commands**

| Command | Purpose |
|---|---|
| `/connectca` | Connect or switch to Gemini |
| `/connectla` | Connect or switch to local Ollama |
| `/la name` | Select one local model; multiple names can be supplied |
| `/laall` | List installed chat and embedding models |
| `/statusla` | Show Ollama connection, selected/loaded model, RAM, CPU and available GPU information |
| `/statusca` | Show Gemini connection and model |
| `/use` | Show Gemini key and usage information |
| `/clear` | Start a fresh chat |
| `/help` | Show built-in instructions |

**How document RAG works**

Documents up to 8,000 characters are passed as full context. Longer documents are split into heading-aware chunks. Keyword ranking is always available; when an embedding model is installed, semantic similarity is combined with keyword ranking and the best matching excerpts are sent to the selected AI model.

```mermaid
flowchart TD
    A[Open Markdown document] --> B{Document length}
    B -->|Up to 8000 characters| C[Use full document context]
    B -->|Long document| D[Heading-based chunks]
    D --> E[Keyword retrieval]
    D --> F[Optional embedding retrieval]
    G[User question] --> H[Query embedding when available]
    E --> I[Hybrid ranking]
    F --> I
    H --> I
    I --> J[Relevant excerpts]
    C --> K[Selected AI provider]
    J --> K
    K --> L[Answer in MD VIEWER]
    K --> M[Gemini API or local Ollama]
```

**Privacy and network behaviour:** Gemini sends the question and document context/excerpts needed for retrieval and generation to Google's API. Ollama sends prompts and document context to the local Ollama service; with a local model, inference happens on the device. Optional Ollama embedding models also run locally. The viewer itself does not require AI and works without either provider. Review each provider's terms before using confidential documents.

### Linux keyboard shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl + O` | Open a Markdown file |
| `Ctrl + H` | Show or hide the top toolbar |
| `Ctrl + S` | Show or hide the table of contents |
| `Ctrl + T` | Switch dark / light theme |
| `Ctrl + Shift + A` | Open or close Gemini AI chat |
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

<sub><b>Windows V2 · Python · PySide6 · Qt WebEngine</b></sub>

Windows V2 is a read-only desktop Markdown reader with a black glass-style interface. It includes Mermaid diagrams, KaTeX mathematics, Markdown extensions, Pygments highlighting, supported website/GitHub/YouTube previews, and the same **Gemini online AI + Ollama local AI + document RAG** capabilities available in Linux V2.

[Open Windows V2 documentation](Windows/README.md) · [Browse Windows source and assets](Windows/)

### Windows V2 features
**Reading and navigation**
- Open Markdown files through the file picker, drag and drop or command-line arguments.
- Generate a table of contents and navigate to headings.
- Search within the document with a find overlay.
- Zoom in, zoom out and reset zoom.
- Switch between dark and light themes.
- Hide or show the toolbar and contents sidebar.
- Automatically reload the opened document after it changes on disk.
- Open external links using the Windows default application.

**Markdown rendering**
- Headings, paragraphs, lists, tables and strikethrough.
- Task lists, footnotes, heading anchors and definition lists.
- YAML front matter recognition.
- Pygments syntax highlighting.
- GitHub-style callouts: NOTE, TIP, IMPORTANT, WARNING and CAUTION.
- Highlighted text using `==text==`.
- Inline and display mathematics rendered with KaTeX.
- Mermaid fenced code blocks rendered as diagrams.
- Emoji shortcodes when the `emoji` package is installed.

**Rich links and media**
- Plain URL detection through `linkify-it-py`.
- Supported website preview cards.
- Public GitHub repository previews.
- YouTube thumbnail and destination previews.
- Supported video URLs and local media handling.

Online previews require an internet connection and depend on the destination exposing usable metadata. Some websites may block previews or embedding.

### Windows AI chat

Windows V2 supports the same AI chat workflow as Linux V2. Press **Ctrl + Shift + A**, then use `/connectca` for Google Gemini or `/connectla` for local Ollama. For Ollama, install it from [ollama.com/download](https://ollama.com/download), run `ollama pull llama3.2`, and optionally run `ollama pull nomic-embed-text` for embedding-assisted RAG. Use `/laall` to list local models and `/statusla` to inspect the Ollama connection and system information. See [Windows AI chat documentation](Windows/README.md#ai-chat-gemini--ollama) for commands and setup details.

### Windows requirements

- Windows 10 or later (64-bit recommended).
- Python 3.10 or later; the automated build uses Python 3.11.
- Internet access for the first dependency installation and optional online previews.

### Run from source

1. Install Python 3 and enable **Add Python to PATH**.
2. Clone or download this repository.
3. Open the `Windows` directory.
4. Double-click `start.bat`, or run:

```powershell
cd Windows
.\start.bat
```

The launcher installs required packages from `requirements-windows.txt` when the core dependencies are missing.

Install dependencies manually:

```powershell
py -3 -m pip install -r requirements-windows.txt
```

Open a specific Markdown document:

```powershell
.\start.bat "C:\path\to\notes.md"
```

### Build a portable Windows EXE

Run this inside the `Windows` directory:

```powershell
.\build-exe.bat
```

The local build creates `Windows\\dist\\MD Viewer.exe` when successful. It bundles the icon, Mermaid and KaTeX JavaScript assets.

The GitHub Actions workflow **Build MD Viewer for Windows** can also be started from the repository's Actions tab. It builds the Windows V2 source and uploads the `MD-Viewer-Windows-V2-Portable` artifact, retained for 30 days. It also runs when files under `Windows/` change.

The portable EXE is unsigned; Windows SmartScreen or antivirus software may display a warning.

### Windows keyboard shortcuts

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

### Windows rendering flow

```mermaid
flowchart TD
    A[Markdown file] --> B[Windows V2 Python reader]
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
    K --> L[Rendered document]
    M[PyInstaller] --> N[Portable Windows EXE]
```

## Web edition

<sub><b>Browser-based · HTML · CSS · JavaScript · Mermaid · AI chat</b></sub>

The Web edition is a Markdown preview page that runs entirely in the browser. It reads a document selected from the user's device, renders GFM Markdown with syntax highlighting and **Mermaid diagrams**, and includes an optional **AI chat panel** (Google Gemini online or local Ollama) with **document RAG**. The selected file is not uploaded to a project backend.

[Open the Web entry page](index.html) · [Browse Web assets](Web/)

### Features

**Reading and themes**
- Select a local `.md`, `.markdown` or `.txt` file, or drag and drop onto the viewer.
- Render Markdown with the `marked` library (GitHub-Flavored Markdown).
- Highlight code with highlight.js.
- Switch between **Dark Glass**, **Light** and **OLED Black** themes (choice stored in `localStorage`).
- Load a built-in sample document or clear the current view.
- Independent scroll areas: the document and the AI panel scroll separately; the page shell does not jump when chat updates.
- Keyboard: `Ctrl + O` / `Cmd + O` opens the file picker; `Ctrl + Shift + A` toggles the AI panel.

**Mermaid diagrams**
- Fenced ` ```mermaid ` blocks are rendered with Mermaid.js (CDN).
- Diagram theme follows the active viewer theme (dark / light).
- Sample document includes a flowchart example.

**AI chat (optional)**
- Side panel: **AI Chat** button or **Ctrl + Shift + A**.
- **Online:** free Google Gemini API via `/connectca` (API key stored only in browser `localStorage`).
- **Local:** Ollama at `http://127.0.0.1:11434` via `/connectla` (browser needs CORS, e.g. `OLLAMA_ORIGINS=*`).
- **RAG:** client-side heading-based chunking and BM25 keyword retrieval over the open document; answers use relevant excerpts.
- Commands: `/help`, `/connectca`, `/connectla`, `/la`, `/laall`, `/statusca`, `/statusla`, `/use`, `/clear`.

### Use the Web edition

1. Open `index.html` in a modern browser (or host the folder as static files).
2. Select **Open .md** or drop a Markdown file onto the viewer.
3. Choose a theme from the theme menu.
4. Use **Sample** for the example document (includes a Mermaid diagram) or **Clear** to reset.
5. Open **AI Chat**, type `/help`, then connect Gemini or Ollama and ask about the open document.

### Web AI setup

**Gemini**
1. Create a key at [Google AI Studio](https://aistudio.google.com/apikey).
2. In the AI panel type `/connectca` and paste the key.

**Ollama**
1. Install from [ollama.com/download](https://ollama.com/download).
2. `ollama pull llama3.2`
3. Allow browser access (CORS), for example set `OLLAMA_ORIGINS=*` and restart Ollama.
4. Type `/connectla` in the AI panel.

### Web limitations

- No table-of-contents sidebar, in-document search or zoom controls.
- KaTeX / mathematical notation is not implemented.
- Website, GitHub and YouTube preview cards are not implemented.
- Callouts, `==highlight==` and definition lists depend on what `marked` supports; they are not fully matched to the desktop markdown-it plugins.
- The Web edition does not watch local files for changes after they are loaded.
- Markdown is rendered in the browser; it is not edited or saved by the app.
- `marked`, highlight.js and Mermaid load from public CDNs unless you host those assets yourself.
- Ollama from the browser requires CORS configuration on the local Ollama service.
- RAG on Web is keyword / BM25 only (no embedding model in the browser by default).

### Web rendering flow

```mermaid
flowchart TD
    A[Open index.html] --> B[Choose file or drag and drop]
    B --> C[Browser FileReader]
    C --> D[Markdown text]
    D --> E[marked parser]
    E --> F[HTML content]
    F --> G[Viewer page]
    G --> H[highlight.js code]
    G --> I[Mermaid diagrams]
    J[Theme menu] --> K[Save theme in localStorage]
    K --> G
    L[AI panel] --> M{Provider}
    M -->|Gemini| N[Google API + RAG excerpts]
    M -->|Ollama| O[Local Ollama + RAG excerpts]
    D --> P[Client-side RAG chunks]
    P --> N
    P --> O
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
| Linux | Python 3, PySide6, Qt WebEngine, markdown-it-py, mdit-py-plugins, Pygments, Mermaid.js, KaTeX, Google Gemini API, hybrid RAG |
| Windows | Python 3, PySide6, Qt WebEngine, markdown-it-py, mdit-py-plugins, Pygments, PyInstaller |
| Web | HTML5, CSS, JavaScript, marked, highlight.js, Mermaid.js, browser FileReader and localStorage, optional Gemini API and local Ollama |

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

Linux V2, Windows V2, Android V2 and the **Web** edition render Mermaid diagrams from fenced ` ```mermaid ` blocks. Desktop editions use a bundled `mermaid.min.js`; Web loads Mermaid from a CDN.

```mermaid
flowchart LR
    A[Markdown source] --> B{Renderer}
    B -->|Linux V2| C[Mermaid diagram]
    B -->|Android V2| D[Mermaid diagram]
    B -->|Windows V2| E[Mermaid diagram]
    B -->|Web| F[Mermaid diagram]
```

### Mathematical notation

- Linux V2: KaTeX rendering is included.
- Windows V2: KaTeX rendering is included.
- Web: no mathematical renderer is configured.
- Android: math support is described in the Android documentation as renderer-dependent; do not assume every math expression is supported in every APK.

### Preview and online content

Link previews and remote media need a network connection. A destination can block metadata requests, restrict embedding or change its API. A missing preview does not necessarily mean the Markdown link is invalid.

---

## Privacy and network behaviour

- The desktop and Web editions are designed for reading local documents, not uploading them to a MD VIEWER account.
- The Web edition reads the selected file in the browser using FileReader.
- Linux and Windows load the file selected by the user and render it locally in the desktop application.
- **Linux and Windows AI:** both desktop editions offer optional Gemini online chat and local Ollama chat. Gemini sends questions and relevant document context to Google's API; the API key is stored in the user's local config directory. Ollama requests are sent to the local service at `127.0.0.1:11434`; local models and optional Ollama embeddings run on the user's machine. RAG uses document chunks for longer files. Review provider terms before sending confidential content to Gemini.
- Android reads documents through Android's document/file access mechanisms.
- Linux V2, Windows V2 and Android V2 can request external metadata or media for supported previews.
- Remote images, videos, thumbnails, fonts or CDN-hosted scripts/styles may contact their respective hosting services.
- The Web edition loads `marked`, highlight.js and Mermaid from public CDNs in the current HTML.
- **Web AI:** optional Gemini chat stores the API key in browser `localStorage` and sends questions plus document excerpts to Google's API. Optional Ollama chat talks to `127.0.0.1:11434` from the browser (CORS must be enabled). Client-side RAG does not leave the machine except as those excerpts sent to the chosen provider.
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
│   ├── chat.py                # Gemini and Ollama AI chat
│   ├── local.py               # Local Ollama connection, model selection and status
│   ├── rag.py                 # RAG chunking and hybrid retrieval
│   ├── mdviewer.svg           # Linux app icon
│   ├── mermaid.min.js         # Local Mermaid library
│   ├── katex.min.js           # Local KaTeX library
│   ├── install.sh             # APT / DNF / Pacman auto-detecting installer
│   ├── uninstall.sh           # Linux uninstaller
│   └── README.md              # Linux guide
├── Windows/
│   ├── mdviewer.py            # Windows V2 desktop application
│   ├── chat.py                # Gemini and Ollama AI chat
│   ├── local.py               # Local Ollama connection, model selection and status
│   ├── rag.py                 # RAG chunking and hybrid retrieval
│   ├── mermaid.min.js         # Windows Mermaid diagram library
│   ├── katex.min.js           # Windows KaTeX math library
│   ├── requirements-windows.txt
│   ├── start.bat              # Source launcher
│   ├── build-exe.bat          # Local PyInstaller build
│   ├── create-desktop-icon.bat
│   └── README.md              # Windows guide
├── Web/
│   ├── app.js                 # Browser file loading, Markdown and Mermaid rendering
│   ├── ai.js                  # Gemini / Ollama chat panel and commands
│   ├── rag.js                 # Client-side document chunking and BM25 RAG
│   └── style.css              # Web themes, layout and AI panel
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
| Mermaid appears as code | Linux / Windows | Confirm the platform's `mermaid.min.js` is beside `mdviewer.py`. |
| Math is not rendered | Linux / Windows | Confirm the platform's `katex.min.js` is beside `mdviewer.py` and use supported dollar-delimited syntax. |
| Python was not found | Windows | Install Python 3 and enable Add Python to PATH. |
| Windows EXE shows a warning | Windows | The build is unsigned; verify the source/build before running. |
| Markdown file does not open in Web | Web | Use a supported extension and select the file through the browser picker. |
| Web page has no syntax highlighting | Web | Check network access to the highlight.js CDN stylesheet/script. |
| Web theme does not persist | Web | Check whether browser local storage is enabled for the page. |
| Mermaid appears as code on Web | Web | Check network access to the Mermaid CDN; use a ` ```mermaid ` fence (not plain text). |
| Web AI cannot reach Ollama | Web | Start Ollama, set `OLLAMA_ORIGINS=*`, restart the service, then `/connectla`. |
| Web Gemini key rejected | Web | Create a key in Google AI Studio and paste it via `/connectca`. |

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