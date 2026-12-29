# MD Viewer — Web

Browser Markdown viewer with the same AI features as the desktop builds: **Gemini** (online), **Ollama** (local), and **document RAG**.

UI (themes, open, sample, clear, drag-and-drop) is unchanged. AI is added as a side panel.

## Features

- Dark Glass / Light / OLED themes
- Open `.md` files or drag & drop
- GFM + syntax highlighting
- **Mermaid** diagrams (` ```mermaid ` fences)
- **AI Chat** panel (`AI Chat` button or **Ctrl+Shift+A**)
  - Online: free Google Gemini API
  - Local: Ollama on `127.0.0.1:11434`
  - RAG: BM25 over heading-based document chunks
  - Commands: `/connectca`, `/connectla`, `/help`, `/clear`, `/la`, `/statusca`, `/statusla`, …

## Run

Open `index.html` in a modern browser, or serve the folder:

```bash
npx serve .
# or: python -m http.server 8080
```

Static hosting (GitHub Pages, Netlify, etc.) works. No backend required.

## AI setup

### Gemini (online)

1. Create a key at [Google AI Studio](https://aistudio.google.com/apikey).
2. In the AI panel type `/connectca` and paste the key.
3. Key is stored in `localStorage` only on this browser.

### Ollama (local / private)

1. Install from [ollama.com/download](https://ollama.com/download).
2. `ollama pull llama3.2`
3. Allow the browser to call Ollama (CORS), e.g. set environment variable `OLLAMA_ORIGINS=*` and restart Ollama.
4. In the AI panel type `/connectla`.

## Project layout

```
index.html
Web/
  app.js      # viewer + wiring
  ai.js       # Gemini, Ollama, commands
  rag.js      # chunking + BM25 retrieval
  style.css
README.md
```

## Keyboard

| Shortcut | Action |
|---|---|
| Ctrl+O | Open file |
| Ctrl+Shift+A | Toggle AI panel |

## Notes

- RAG runs fully in the browser (keyword / BM25). Embedding models are not required for the default path.
- Gemini model list can change; the client tries several flash models in order.
- Ollama must expose CORS for browser use; the desktop app does not need that.
