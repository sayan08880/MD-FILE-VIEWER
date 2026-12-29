# MDViewer — Windows

A clean, view-only Markdown reader built with Python, PySide6 and Qt WebEngine. Black glass-style interface, table-of-contents sidebar, syntax-highlighted code, diagrams, math, rich link previews, plus **AI chat** (online Gemini or local Ollama) with document RAG.

UI and settings match the Linux V2 release. Only the AI / RAG / local AI stack and Windows packaging differ.

## Contents

- [Features](#features)
- [AI chat (Gemini + Ollama)](#ai-chat-gemini--ollama)
- [Requirements](#requirements)
- [Install and run](#install-and-run)
- [Build a portable EXE](#build-a-portable-exe)
- [Create a desktop shortcut](#create-a-desktop-shortcut)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Project structure](#project-structure)
- [Troubleshooting](#troubleshooting)

---

## Features

- Modern black glass-style desktop interface with dark and light themes.
- Read-only Markdown viewer; the source document is never modified.
- Automatically generated table of contents with heading navigation.
- Search overlay with match navigation and Escape-to-close.
- Mermaid diagram rendering and KaTeX math rendering.
- Pygments syntax-highlighted code blocks.
- Footnotes, task lists, definition lists, heading anchors and YAML front matter.
- GitHub-style callouts and highlighted text.
- Plain URL detection and website / GitHub / YouTube preview cards.
- Video links and local media handling.
- Drag and drop, command-line file opening, automatic reload on file change.
- **AI chat panel** (Ctrl+Shift+A): ask about the open document.
- **Online AI**: free Google Gemini API with RAG over document chunks.
- **Local AI**: Ollama models running on the local machine, with optional local embeddings for better retrieval.
- Portable single-file Windows EXE build.

Supported file extensions: `.md`, `.markdown`, `.mdown`, `.mkd`.

## AI chat (Gemini + Ollama)

Open the AI panel with **Ctrl+Shift+A**. Type `/help` in the chat for the full command list.

### Online AI (Gemini)

1. Open [Google AI Studio – API keys](https://aistudio.google.com/apikey) and create a key.
2. In the chat, type `/connectca`, paste the key, press Connect.
3. Ask questions about the open Markdown file. Answers use document context. For documents over 8,000 characters, RAG splits the Markdown by headings and combines keyword ranking with Gemini embeddings to select relevant excerpts.

### Local AI (Ollama)

1. Install Ollama for Windows from [ollama.com/download](https://ollama.com/download).
2. In PowerShell or Command Prompt: `ollama pull llama3.2`
3. Optional (better document search): `ollama pull nomic-embed-text`
4. In the chat, type `/connectla`. A model is selected automatically when only one chat model is installed. Use `/la model-name` to choose a model, or `/laall` to list chat and embedding models.

Useful commands:

| Command | Meaning |
|---|---|
| `/connectca` | Connect Gemini |
| `/connectla` | Connect Ollama |
| `/la name` | Select local model(s) |
| `/laall` | List local models |
| `/statusla` | Local model, RAM, CPU, GPU |
| `/statusca` | Gemini status |
| `/clear` | New chat |
| `/help` | Help |

API keys and local AI state are stored under `%USERPROFILE%\.config\mdviewer\`. For documents up to 8,000 characters, the full document is used as context. Longer documents are split into heading-aware chunks; keyword retrieval always works, and an installed Ollama embedding model adds semantic retrieval. Gemini uses its embedding API for the online RAG path.

**Privacy:** Gemini sends the question and relevant document context to Google's API. Ollama sends prompts and document context to the local service at `http://127.0.0.1:11434`; local model inference and optional embeddings run on your computer. Review provider terms before using confidential documents.

## Requirements

- Windows 10 or later
- Python 3.10+ (for source run), or use the portable EXE
- Dependencies listed in `requirements-windows.txt` (installed automatically by `start.bat`)

Optional:

- [Ollama](https://ollama.com/download) for private / offline AI
- NVIDIA drivers + `nvidia-smi` for GPU status in `/statusla`
- `psutil` (listed in requirements) for clearer RAM/CPU status

## Install and run

1. Unzip this folder anywhere.
2. Double-click **start.bat**, or run it from a terminal:

```bat
start.bat
start.bat path\to\file.md
```

The first run installs Python packages if needed.

## Build a portable EXE

```bat
build-exe.bat
```

The EXE is written to `dist\MD Viewer.exe`. You can copy it anywhere; Python is not required on the target machine. AI modules (`chat`, `local`, `rag`) are included.

## Create a desktop shortcut

```bat
create-desktop-icon.bat
```

Creates **MD Viewer.lnk** on the desktop pointing at `start.bat`.

## Keyboard shortcuts

| Shortcut | Action |
|---|---|
| Ctrl+O | Open file |
| Ctrl+F | Find |
| F3 / Shift+F3 | Next / previous match |
| Escape | Close find overlay |
| Ctrl+Plus / Ctrl+Minus | Zoom in / out |
| Ctrl+0 | Reset zoom |
| Ctrl+Shift+A | Toggle AI chat panel |
| Ctrl+B | Toggle table of contents |
| Ctrl+L | Toggle light / dark theme |

## Project structure

```
Windows/
  mdviewer.py              Main application (UI + AI panel)
  chat.py                  Online Gemini chat + commands
  local.py                 Ollama local AI + status
  rag.py                   Document chunking and hybrid retrieval
  katex.min.js             Math rendering
  mermaid.min.js           Diagram rendering
  mdviewer.svg             App icon
  start.bat                Launch from source
  build-exe.bat            Build portable EXE
  create-desktop-icon.bat  Desktop shortcut
  requirements-windows.txt Python dependencies
  README.md                This file
```

## Troubleshooting

**Python not found**  
Install Python 3 from https://www.python.org/downloads/ and enable “Add Python to PATH”.

**Blank or broken WebEngine**  
Install the latest Visual C++ Redistributable. Prefer 64-bit Python matching your Windows.

**Ollama not connected**  
Confirm the Ollama app is running, then try `/connectla` again. Default API: `http://127.0.0.1:11434`.

**Gemini rate limit**  
Free tier has quotas. Wait and retry, or switch to local AI with `/connectla`.

**EXE build fails**  
Run `pip install -r requirements-windows.txt` then `build-exe.bat` again. Ensure enough disk space for PyInstaller.

---

UI and reading behaviour are the same as the Linux V2 release. Only packaging and AI/RAG/local AI implementation are Windows-specific.
