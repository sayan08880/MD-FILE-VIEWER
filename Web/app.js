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
  let mermaidId = 0;

  // ----- marked: work with both older and newer APIs -----
  function configureMarked() {
    if (typeof marked === "undefined") return;

    // Prefer marked.use (v5+) when available
    if (typeof marked.use === "function") {
      marked.use({
        breaks: true,
        gfm: true,
        renderer: {
          code(token) {
            // marked v9+ passes a token object
            let text = "";
            let lang = "";
            if (token && typeof token === "object") {
              text = token.text || "";
              lang = (token.lang || "").trim().split(/\s+/)[0];
            } else {
              // older signature: code(code, infostring, escaped)
              text = String(token || "");
              lang = arguments[1] ? String(arguments[1]).trim().split(/\s+/)[0] : "";
            }
            if (lang.toLowerCase() === "mermaid") {
              return (
                '<div class="mermaid-wrap"><pre class="mermaid">' +
                escapeHtml(text) +
                "</pre></div>\n"
              );
            }
            const langClass = lang ? "language-" + lang : "";
            let highlighted = escapeHtml(text);
            if (lang && typeof hljs !== "undefined" && hljs.getLanguage(lang)) {
              try {
                highlighted = hljs.highlight(text, { language: lang }).value;
              } catch (e) {}
            } else if (typeof hljs !== "undefined") {
              try {
                highlighted = hljs.highlightAuto(text).value;
              } catch (e) {}
            }
            return (
              '<pre><code class="' +
              langClass +
              ' hljs">' +
              highlighted +
              "</code></pre>\n"
            );
          },
        },
      });
    } else {
      const renderer = new marked.Renderer();
      const origCode = renderer.code;
      renderer.code = function (code, infostring) {
        const lang = (infostring || "").trim().split(/\s+/)[0];
        if (lang.toLowerCase() === "mermaid") {
          return (
            '<div class="mermaid-wrap"><pre class="mermaid">' +
            escapeHtml(code) +
            "</pre></div>\n"
          );
        }
        if (typeof origCode === "function") {
          return origCode.call(this, code, infostring);
        }
        return "<pre><code>" + escapeHtml(code) + "</code></pre>\n";
      };
      marked.setOptions({ breaks: true, gfm: true, renderer: renderer });
    }
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function parseMarkdown(text) {
    if (typeof marked === "undefined") {
      return "<pre>" + escapeHtml(text) + "</pre>";
    }
    try {
      const out = marked.parse(text || "");
      // marked never returns a Promise in browser build when async:false
      return typeof out === "string" ? out : String(out);
    } catch (e) {
      console.warn("marked.parse failed", e);
      return "<pre>" + escapeHtml(text) + "</pre>";
    }
  }

  /** Convert any leftover language-mermaid code blocks into mermaid targets */
  function promoteMermaidBlocks(root) {
    if (!root) return;
    root.querySelectorAll("pre code").forEach((code) => {
      const cls = code.className || "";
      const isMermaid =
        /language-mermaid\b/i.test(cls) ||
        (/\bmermaid\b/i.test(cls) && !code.closest(".mermaid-wrap"));
      if (!isMermaid) return;
      const pre = code.closest("pre") || code.parentElement;
      if (!pre || pre.classList.contains("mermaid")) return;
      const source = code.textContent || "";
      const wrap = document.createElement("div");
      wrap.className = "mermaid-wrap";
      const mpre = document.createElement("pre");
      mpre.className = "mermaid";
      mpre.textContent = source;
      wrap.appendChild(mpre);
      pre.replaceWith(wrap);
    });
  }

  function mermaidTheme() {
    const t = document.documentElement.getAttribute("data-theme") || "dark";
    return t === "light" ? "default" : "dark";
  }

  function initMermaid() {
    if (typeof mermaid === "undefined") return;
    try {
      mermaid.initialize({
        startOnLoad: false,
        theme: mermaidTheme(),
        securityLevel: "loose",
        fontFamily: "inherit",
      });
    } catch (e) {
      console.warn("mermaid.initialize", e);
    }
  }

  async function renderMermaidBlocks(root) {
    if (typeof mermaid === "undefined" || !root) return;
    const nodes = root.querySelectorAll("pre.mermaid");
    if (!nodes.length) return;

    // Give each node a unique id so re-renders after theme change work
    nodes.forEach((n) => {
      n.removeAttribute("data-processed");
      if (!n.id) {
        mermaidId += 1;
        n.id = "mermaid-diagram-" + mermaidId;
      }
    });

    try {
      mermaid.initialize({
        startOnLoad: false,
        theme: mermaidTheme(),
        securityLevel: "loose",
        fontFamily: "inherit",
      });
      await mermaid.run({ nodes: Array.from(nodes) });
    } catch (err) {
      console.warn("Mermaid render error:", err);
      nodes.forEach((n) => {
        if (!n.querySelector("svg")) {
          const p = document.createElement("p");
          p.className = "mermaid-error";
          p.textContent = "Mermaid diagram failed to render.";
          n.parentElement && n.parentElement.appendChild(p);
        }
      });
    }
  }

  function highlightCode(root) {
    if (!root || typeof hljs === "undefined") return;
    root.querySelectorAll("pre code").forEach((block) => {
      if (block.closest(".mermaid-wrap")) return;
      if (block.parentElement && block.parentElement.classList.contains("mermaid")) return;
      try {
        hljs.highlightElement(block);
      } catch (e) {}
    });
  }

  configureMarked();
  initMermaid();

  const THEMES = {
    dark: { label: "Dark Glass", hljs: "github-dark" },
    light: { label: "Light", hljs: "github" },
    oled: { label: "OLED Black", hljs: "github-dark" },
  };

  function setTheme(name) {
    if (!THEMES[name]) name = "dark";
    document.documentElement.setAttribute("data-theme", name);
    try {
      localStorage.setItem("md-viewer-theme", name);
    } catch (e) {}
    themeBtn.textContent = (THEMES[name].label || "Theme") + " ▾";
    const themeName = THEMES[name].hljs || "github-dark";
    if (hljsTheme) {
      hljsTheme.href =
        "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/" +
        themeName +
        ".min.css";
    }
    // Re-render document so Mermaid picks up the new theme
    if (currentMarkdown && contentEl && !contentEl.hidden) {
      paintDocument(currentMarkdown);
    }
  }

  function paintDocument(text) {
    contentEl.innerHTML = parseMarkdown(text || "");
    promoteMermaidBlocks(contentEl);
    highlightCode(contentEl);
    renderMermaidBlocks(contentEl);
  }

  const saved = (function () {
    try {
      return localStorage.getItem("md-viewer-theme") || "dark";
    } catch (e) {
      return "dark";
    }
  })();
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
    fileNameEl.textContent = name || "Untitled.md";
    paintDocument(currentMarkdown);
    if (ai && typeof ai.documentChanged === "function") {
      ai.documentChanged();
    }
  }

  function clearViewer() {
    currentMarkdown = "";
    contentEl.hidden = true;
    contentEl.innerHTML = "";
    emptyState.hidden = false;
    fileNameEl.textContent = "No file loaded";
    fileInput.value = "";
    if (ai && typeof ai.documentChanged === "function") {
      ai.documentChanged();
    }
  }

  fileInput.addEventListener("change", (e) => {
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => renderMarkdown(String(reader.result || ""), file.name);
    reader.onerror = () => alert("Could not read that file.");
    reader.readAsText(file);
  });

  sampleBtn.addEventListener("click", () => {
    const sample = [
      "# MD Viewer – Sample Document",
      "",
      "A clean Markdown viewer in the browser, with **Mermaid** diagrams and **AI chat**.",
      "",
      "## Features",
      "",
      "- Upload or drag & drop `.md` files",
      "- Dark / Light / OLED themes",
      "- GitHub-Flavored Markdown + code highlighting",
      "- Mermaid diagrams",
      "- AI Chat (Ctrl+Shift+A): Gemini or Ollama + document RAG",
      "",
      "### Mermaid diagram",
      "",
      "```mermaid",
      "flowchart TD",
      "  A[Open Markdown] --> B[Parse document]",
      "  B --> C{Content type}",
      "  C -->|Text| D[Render HTML]",
      "  C -->|Mermaid| E[Mermaid.js]",
      "  C -->|Code| F[Highlight.js]",
      "  D --> G[Viewer]",
      "  E --> G",
      "  F --> G",
      "```",
      "",
      "### Task list",
      "",
      "- [x] Open file",
      "- [x] Render Markdown",
      "- [x] Mermaid",
      "- [x] AI + RAG",
      "",
      "### Code example",
      "",
      "```javascript",
      "function greet(name) {",
      '  return `Hello, ${name}!`;',
      "}",
      'console.log(greet("World"));',
      "```",
      "",
      "### Table",
      "",
      "| Feature     | Status |",
      "|-------------|--------|",
      "| Themes      | Yes    |",
      "| Mermaid     | Yes    |",
      "| Gemini AI   | Yes    |",
      "| Ollama      | Yes    |",
      "| Document RAG| Yes    |",
      "",
      "> Tip: open the AI panel, type `/help`, then ask about this sample.",
      "",
      "---",
      "",
      "Made for static hosting (GitHub Pages, etc.).",
      "",
    ].join("\n");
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
    const file = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
    if (!file) return;
    if (!/\.(md|markdown|txt)$/i.test(file.name)) {
      alert("Please drop a Markdown (.md) file.");
      return;
    }
    const reader = new FileReader();
    reader.onload = () => renderMarkdown(String(reader.result || ""), file.name);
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
