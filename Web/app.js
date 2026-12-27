(function () {
  "use strict";

  // Elements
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

  // Configure marked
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

  // Theme handling
  const THEMES = {
    dark: { label: "Dark Glass", hljs: "github-dark" },
    light: { label: "Light", hljs: "github" },
    oled: { label: "OLED Black", hljs: "github-dark" },
  };

  function setTheme(name) {
    document.documentElement.setAttribute("data-theme", name);
    localStorage.setItem("md-viewer-theme", name);
    themeBtn.textContent = (THEMES[name]?.label || "Theme") + " ▾";

    // Switch highlight.js stylesheet
    const themeName = THEMES[name]?.hljs || "github-dark";
    hljsTheme.href = `https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/${themeName}.min.css`;
  }

  // Restore saved theme
  const saved = localStorage.getItem("md-viewer-theme") || "dark";
  setTheme(saved);

  // Dropdown toggle
  themeBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    themeMenu.classList.toggle("open");
  });

  document.addEventListener("click", () => {
    themeMenu.classList.remove("open");
  });

  themeMenu.addEventListener("click", (e) => {
    const li = e.target.closest("li");
    if (!li) return;
    const theme = li.dataset.theme;
    if (theme) setTheme(theme);
    themeMenu.classList.remove("open");
  });

  // Render markdown
  function renderMarkdown(text, name) {
    emptyState.hidden = true;
    contentEl.hidden = false;
    contentEl.innerHTML = marked.parse(text);
    fileNameEl.textContent = name || "Untitled.md";

    // Re-highlight any code blocks that marked didn't catch
    contentEl.querySelectorAll("pre code").forEach((block) => {
      hljs.highlightElement(block);
    });
  }

  function clearViewer() {
    contentEl.hidden = true;
    contentEl.innerHTML = "";
    emptyState.hidden = false;
    fileNameEl.textContent = "No file loaded";
    fileInput.value = "";
  }

  // File input
  fileInput.addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => renderMarkdown(reader.result, file.name);
    reader.readAsText(file);
  });

  // Sample markdown
  sampleBtn.addEventListener("click", () => {
    const sample = `# MD Viewer – Sample Document

A clean static Markdown viewer that runs entirely in the browser.

## Features

- **Upload** any \`.md\` file
- **Drag & drop** support
- Theme dropdown (Dark / Light / OLED)
- GitHub-Flavored Markdown
- Code syntax highlighting
- Tables, task lists, blockquotes

### Task list

- [x] Open file
- [x] Render Markdown
- [ ] Share on GitHub Pages

### Code example

\`\`\`javascript
function greet(name) {
  return \`Hello, \${name}!\`;
}
console.log(greet("World"));
\`\`\`

### Table

| Feature       | Status |
|---------------|--------|
| Themes        | ✅     |
| Upload        | ✅     |
| Drag & drop   | ✅     |
| Offline ready | ✅     |

> Tip: Drop any \`.md\` file onto this card to preview it instantly.

---

Made for GitHub Pages deployment.
`;
    renderMarkdown(sample, "sample.md");
  });

  clearBtn.addEventListener("click", clearViewer);

  // Drag & drop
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

  // Keyboard shortcut: Ctrl+O
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "o") {
      e.preventDefault();
      fileInput.click();
    }
  });
})();
