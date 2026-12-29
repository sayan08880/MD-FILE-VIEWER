(function () {
  "use strict";

  const fileInput = document.getElementById("fileInput");
  const contentEl = document.getElementById("content");
  const emptyState = document.getElementById("emptyState");
  const fileNameEl = document.getElementById("fileName");
  const viewerCard = document.getElementById("viewerCard");
  const sampleBtn = document.getElementById("sampleBtn");
  const clearBtn = document.getElementById("clearBtn");
  const themeBtn = document.getElementById("themeBtn");
  const themeMenu = document.getElementById("themeMenu");
  const hljsTheme = document.getElementById("hljs-theme");
  const aiToggle = document.getElementById("aiToggle");
  const aiClose = document.getElementById("aiClose");

  let currentMarkdown = "";

  marked.setOptions({
    breaks: true,
    gfm: true,
    highlight: function (code, lang) {
      if (lang && hljs.getLanguage(lang)) {
        try {
          return hljs.highlight(code, { language: lang }).value;
        } catch (e) {}
      }
      return hljs.highlightAuto(code).value;
    },
  });

  const THEMES = {
    dark: { label: "Dark Glass", hljs: "github-dark" },
    light: { label: "Light", hljs: "github" },
    oled: { label: "OLED Black", hljs: "github-dark" },
  };

  function setTheme(name) {
    document.documentElement.setAttribute("data-theme", name);
    localStorage.setItem("md-viewer-theme", name);
    themeBtn.textContent = (THEMES[name]?.label || "Theme") + " ▾";
    const themeName = THEMES[name]?.hljs || "github-dark";
    hljsTheme.href =
      "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/" +
      themeName +
      ".min.css";
  }

  const saved = localStorage.getItem("md-viewer-theme") || "dark";
  setTheme(saved);

  themeBtn.addEventListener("click", (e) => {
    e.preventDefault();
    e.stopPropagation();
    themeMenu.classList.toggle("open");
  });
  document.addEventListener("click", (e) => {
    if (!themeMenu.contains(e.target) && e.target !== themeBtn) {
      themeMenu.classList.remove("open");
    }
  });
  themeMenu.addEventListener("click", (e) => {
    e.stopPropagation();
    const li = e.target.closest("li");
    if (!li) return;
    const theme = li.dataset.theme;
    if (theme) setTheme(theme);
    themeMenu.classList.remove("open");
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") themeMenu.classList.remove("open");
  });

  const ai = new MDAI.AIChat({
    getDocumentText: () => currentMarkdown,
  });

  function renderMarkdown(text, name) {
    currentMarkdown = text || "";
    emptyState.hidden = true;
    contentEl.hidden = false;
    contentEl.innerHTML = marked.parse(text);
    fileNameEl.textContent = name || "Untitled.md";
    contentEl.querySelectorAll("pre code").forEach((block) => {
      hljs.highlightElement(block);
    });
    ai.documentChanged();
  }

  function clearViewer() {
    currentMarkdown = "";
    contentEl.hidden = true;
    contentEl.innerHTML = "";
    emptyState.hidden = false;
    fileNameEl.textContent = "No file loaded";
    fileInput.value = "";
    ai.documentChanged();
  }

  fileInput.addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => renderMarkdown(reader.result, file.name);
    reader.readAsText(file);
  });

  sampleBtn.addEventListener("click", () => {
    const sample = `# MD Viewer – Sample Document

A clean Markdown viewer that runs in the browser, with **AI chat** over the open document.

## Features

- Upload or drag & drop \`.md\` files
- Dark / Light / OLED themes
- GitHub-Flavored Markdown + code highlighting
- **AI Chat** (Ctrl+Shift+A)
  - Online: free Google Gemini API
  - Local: Ollama on your machine
  - RAG: answers from document excerpts

### Task list

- [x] Open file
- [x] Render Markdown
- [x] AI + RAG

### Code example

\`\`\`javascript
function greet(name) {
  return \`Hello, \${name}!\`;
}
console.log(greet("World"));
\`\`\`

### Table

| Feature        | Status |
|----------------|--------|
| Themes         | Yes    |
| Upload         | Yes    |
| Drag & drop    | Yes    |
| Gemini AI      | Yes    |
| Ollama local   | Yes    |
| Document RAG   | Yes    |

> Tip: open the AI panel, type \`/help\`, then ask a question about this sample.

---

Made for static hosting (GitHub Pages, etc.).
`;
    renderMarkdown(sample, "sample.md");
  });

  clearBtn.addEventListener("click", clearViewer);

  aiToggle.addEventListener("click", () => ai.toggle());
  aiClose.addEventListener("click", () => ai.setOpen(false));

  ["dragenter", "dragover"].forEach((evt) => {
    viewerCard.addEventListener(evt, (e) => {
      e.preventDefault();
      e.stopPropagation();
      viewerCard.classList.add("dragover");
    });
  });
  ["dragleave", "drop"].forEach((evt) => {
    viewerCard.addEventListener(evt, (e) => {
      e.preventDefault();
      e.stopPropagation();
      viewerCard.classList.remove("dragover");
    });
  });
  viewerCard.addEventListener("drop", (e) => {
    const file = e.dataTransfer?.files?.[0];
    if (!file) return;
    if (!/\.(md|markdown|txt)$/i.test(file.name)) {
      alert("Please drop a Markdown (.md) file.");
      return;
    }
    const reader = new FileReader();
    reader.onload = () => renderMarkdown(reader.result, file.name);
    reader.readAsText(file);
  });

  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "o") {
      e.preventDefault();
      fileInput.click();
    }
    if ((e.ctrlKey || e.metaKey) && e.shiftKey && e.key.toLowerCase() === "a") {
      e.preventDefault();
      ai.toggle();
    }
  });
})();
