#!/usr/bin/env python3
"""MD Viewer - a view-only Markdown reader built on Qt WebEngine.

Arch:   bash install.sh               (installs into ~/.Apps/mdviewer)
Run:    python mdviewer.py [file.md]

Diagrams and math need mermaid.min.js and katex.min.js next to this file.
Plain-URL links need linkify-it-py; emoji shortcodes need python-emoji.
"""
import base64
import html
import ipaddress
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token
from mdit_py_plugins.anchors import anchors_plugin
from mdit_py_plugins.deflist import deflist_plugin
from mdit_py_plugins.dollarmath import dollarmath_plugin
from mdit_py_plugins.footnote import footnote_plugin
from mdit_py_plugins.front_matter import front_matter_plugin
from mdit_py_plugins.tasklists import tasklists_plugin
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest
from PySide6.QtCore import (QByteArray, QEasingCurve, QFileSystemWatcher, QPointF, QRect,
                            QSize, Qt, QTimer, QUrl, QVariantAnimation)
from PySide6.QtGui import (QAction, QColor, QDesktopServices, QIcon, QKeySequence,
                           QLinearGradient, QPainter, QPalette, QPixmap, QPolygonF,
                           QRadialGradient)
from PySide6.QtWebEngineCore import (QWebEnginePage, QWebEngineScript,
                                     QWebEngineSettings)
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (QApplication, QFileDialog, QFrame, QHBoxLayout, QLineEdit,
                               QMainWindow, QMessageBox, QSplitter, QToolButton, QToolTip,
                               QTreeWidget, QTreeWidgetItem,
                               QTreeWidgetItemIterator, QVBoxLayout, QWidget)

try:
    import linkify_it  # noqa: F401  (used by markdown-it)
except ImportError:
    linkify_it = None
try:
    import emoji
except ImportError:
    emoji = None

from chat import ChatPanel

APP_ICON = Path(__file__).resolve().with_name("mdviewer.svg")
EXTENSIONS = {".md", ".markdown", ".mdown", ".mkd"}

THEMES = {
    "dark": dict(bg="#000000", fg="#f2f4f8", muted="#9aa0ad", link="#7cc4ff",
                 accent="#8be9fd", panel="#000000", style="github-dark",
                 glass="#000000", edge="rgba(255,255,255,38)",
                 shine="rgba(255,255,255,38)", hover="rgba(139,233,253,46)",
                 sheen="#000000",
                 blobs=()),
    "light": dict(bg="#e9eefb", fg="#1b2033", muted="#545d78", link="#0a63c9",
                  accent="#6a2fd0", panel="#f4f6fd", style="default",
                  glass="rgba(255,255,255,120)", edge="rgba(255,255,255,190)",
                  shine="rgba(255,255,255,255)", hover="rgba(106,47,208,36)",
                  sheen="rgba(255,255,255,190)",
                  blobs=((0.12, 0.15, "#b3a1ff"), (0.88, 0.22, "#8fe3f5"),
                         (0.55, 0.95, "#ffb3d6"))),
}

ICONS = {
    "Open": '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    "Sidebar": '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M9 4v16"/>',
    "Theme": '<circle cx="12" cy="12" r="8"/><path d="M12 4v16M12 8h6M12 12h8M12 16h6"/>',
    "Zoom out": '<circle cx="11" cy="11" r="7"/><path d="M8 11h6M16.5 16.5 21 21"/>',
    "Zoom in": '<circle cx="11" cy="11" r="7"/><path d="M8 11h6M11 8v6M16.5 16.5 21 21"/>',
    "Reset": '<path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v5h5"/>',
    "AI chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "Hide bar": '<path d="M6 14l6-6 6 6"/>',
}


def icon(name, color):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" '
           f'fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" '
           f'stroke-linejoin="round">{ICONS[name]}</svg>')
    pix = QPixmap()
    pix.loadFromData(QByteArray(svg.encode()), "SVG")
    return QIcon(pix)


class GlassButton(QToolButton):
    """Rounded button whose icon changes colour together with its text on hover."""

    def __init__(self, name):
        super().__init__()
        self.name = name
        self.colors = ("#ffffff", "#ffffff")
        self.setText(name)
        self.setAccessibleName(name)
        self.setToolButtonStyle(Qt.ToolButtonIconOnly)
        self.setIconSize(QSize(18, 18))
        self.setCursor(Qt.PointingHandCursor)
        self.setFocusPolicy(Qt.NoFocus)

    def recolor(self, normal, hover):
        self.colors = (normal, hover)
        self.setIcon(icon(self.name, hover if self.underMouse() else normal))

    def enterEvent(self, event):
        self.setIcon(icon(self.name, self.colors[1]))
        # Show the label at once, just under the button.
        below = self.mapToGlobal(self.rect().bottomLeft())
        QToolTip.showText(below, self.toolTip(), self)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setIcon(icon(self.name, self.colors[0]))
        QToolTip.hideText()
        super().leaveEvent(event)


class TocTree(QTreeWidget):
    """Contents tree that marks the selected row with a deep blue arrow."""

    ARROW = "#1d4ed8"

    def drawRow(self, painter, option, index):
        if not self.selectionModel().isSelected(index):
            super().drawRow(painter, option, index)
            return
        # Keep the selection background off the indent area, left of the title.
        row = QRect(option.rect)
        row.setLeft(self.visualRect(index).x())
        painter.save()
        painter.setClipRect(row)
        super().drawRow(painter, option, index)
        painter.restore()

    def drawBranches(self, painter, rect, index):
        if not self.selectionModel().isSelected(index):
            super().drawBranches(painter, rect, index)
            return
        # A triangle whose tip points at the highlighted title.
        tip_x = rect.x() + rect.width()
        mid_y = rect.y() + rect.height() / 2
        painter.save()
        painter.setClipping(False)  # drawRow clipped out this area
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(self.ARROW))
        painter.drawPolygon(QPolygonF([QPointF(tip_x - 11, mid_y - 7),
                                       QPointF(tip_x - 1, mid_y),
                                       QPointF(tip_x - 11, mid_y + 7)]))
        painter.restore()


def stylesheet(t):
    top = t["sheen"]
    glass = (f"background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 {top},"
             f" stop:0.18 {t['glass']}, stop:1 {t['glass']});"
             f" border: 1px solid {t['edge']}; border-top-color: {t['shine']};")
    return f"""
QWidget {{ color: {t['fg']}; font-size: 13px; }}
QFrame#glass {{ {glass} border-radius: 18px; }}
QToolButton {{ background: transparent; border: 1px solid transparent;
  border-radius: 12px; padding: 7px 11px; }}
QToolButton:hover {{ background: {t['hover']}; border-color: {t['edge']}; color: {t['accent']}; }}
QToolButton:pressed {{ background: {t['hover']}; }}
QLineEdit {{ background: {t['glass']}; border: 1px solid {t['edge']};
  border-radius: 14px; padding: 7px 14px; }}
QLineEdit:hover, QLineEdit:focus {{ border-color: {t['accent']}; }}
QLineEdit#find {{ background: {t['panel']}; border: 1px solid {t['accent']}; padding: 11px 18px; font-size: 15px; }}
QTreeWidget {{ background: transparent; border: none; outline: 0; }}
QTreeWidget::item {{ padding: 5px 6px; border-radius: 9px; }}
QTreeWidget::item:hover {{ background: {t['hover']}; color: {t['accent']}; }}
QTreeWidget::item:selected {{ background: {t['hover']}; color: {t['fg']}; }}
QHeaderView {{ background: transparent; border: none; }}
QHeaderView::section {{ background: transparent; border: none; padding: 6px;
  color: {t['muted']}; font-weight: bold; }}
QSplitter::handle {{ background: transparent; }}
QStatusBar {{ background: transparent; color: {t['muted']}; }}
QTextBrowser {{ background: transparent; border: none; }}
QScrollBar:vertical {{ background: transparent; width: 9px; }}
QScrollBar::handle:vertical {{ background: {t['edge']}; border-radius: 4px; min-height: 30px; }}
QScrollBar::add-line, QScrollBar::sub-line {{ width: 0; height: 0; }}
QDialog {{ background: {t['panel']}; }}
QDialog QListView, QDialog QTreeView {{ background: {t['panel']}; border: 1px solid {t['edge']}; }}
QPushButton, QComboBox {{ background: {t['glass']}; border: 1px solid {t['edge']};
  border-radius: 11px; padding: 6px 14px; }}
QPushButton:hover, QComboBox:hover {{ background: {t['hover']}; color: {t['accent']}; }}
QListView, QTreeView {{ border-radius: 12px; }}
QMenu {{ background: {t['panel']}; border: 1px solid {t['edge']}; border-radius: 12px; padding: 5px; }}
QMenu::item {{ padding: 6px 18px; border-radius: 8px; }}
QMenu::item:selected {{ background: {t['hover']}; color: {t['accent']}; }}
QToolTip {{ background: {t['panel']}; color: {t['fg']}; border: 1px solid {t['edge']};
  border-radius: 8px; padding: 4px 8px; }}
"""


# GitHub-style callouts: > [!NOTE] and friends.
CALLOUTS = {"note": "#3b82f6", "tip": "#22c55e", "important": "#a855f7",
            "warning": "#f59e0b", "caution": "#ef4444"}

# Runs in an isolated JavaScript world, so the page CSP can keep blocking
# every script that comes from the .md file itself.
ENHANCE_JS = r"""
(async () => {
  const dark = %(dark)s;
  if (window.katex) {
    for (const el of document.querySelectorAll(".math:not([data-done])")) {
      el.dataset.done = "1";
      katex.render(el.textContent.trim(), el, {output: "mathml", throwOnError: false,
                   displayMode: el.classList.contains("block")});
    }
  }
  if (window.mermaid) {
    mermaid.initialize({startOnLoad: false, securityLevel: "strict",
                        theme: dark ? "dark" : "default"});
    let n = 0;
    for (const el of document.querySelectorAll("pre.mermaid:not([data-done])")) {
      el.dataset.done = "1";
      const id = "mmd" + Date.now() + "-" + (n++);
      try {
        const {svg} = await mermaid.render(id, el.textContent);
        el.innerHTML = svg;
        el.classList.add("drawn");
      } catch (e) {
        // Keep the source visible and say what is wrong with it.
        document.getElementById("d" + id)?.remove();
        const note = document.createElement("div");
        note.className = "diagram-error";
        note.textContent = "Mermaid error: " + e.message;
        el.before(note);
      }
    }
  }
  if (%(scroll)s) window.scrollTo(0, %(scroll)s);
})();
"""


# Finds the heading of the section now being read.
CURRENT_HEADING_JS = r"""
(() => {
  const heads = [...document.querySelectorAll("h1[id],h2[id],h3[id],h4[id],h5[id],h6[id]")];
  if (!heads.length) return "";
  // Short last sections never reach the top, so handle the end of the page.
  if (window.scrollY > 0 &&
      window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) {
    const picked = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    const box = picked && picked.getBoundingClientRect();
    return box && box.top >= 0 && box.top < window.innerHeight ? picked.id : heads.at(-1).id;
  }
  let current = heads[0];
  for (const h of heads) {
    if (h.getBoundingClientRect().top > 80) break;
    current = h;
  }
  return current.id;
})()
"""


def load_libraries():
    """Read the bundled JavaScript; a missing file only turns that feature off."""
    folder = Path(__file__).resolve().parent
    found, missing = [], []
    for name in ("mermaid.min.js", "katex.min.js"):
        try:
            found.append((folder / name).read_text(encoding="utf-8"))
        except OSError:
            missing.append(name)
    return found, missing


def callouts_rule(state):
    tokens = state.tokens
    for i, tok in enumerate(tokens[:-2]):
        if tok.type != "blockquote_open" or tokens[i + 2].type != "inline":
            continue
        inline = tokens[i + 2]
        m = re.match(r"\[!(\w+)\][ \t]*(?:\n|$)", inline.content)
        if not m or m.group(1).lower() not in CALLOUTS:
            continue
        kind = m.group(1).lower()
        tok.attrSet("class", f"callout {kind}")
        inline.content = inline.content[m.end():]
        title = Token("html_block", "", 0)
        title.content = f'<p class="callout-title">{kind.title()}</p>\n'
        tokens.insert(i + 1, title)


def mark_rule(state):
    """==highlighted text=="""
    for block in state.tokens:
        if block.type != "inline":
            continue
        children = []
        for tok in block.children:
            parts = re.split(r"==(?=\S)(.+?)(?<=\S)==", tok.content) if tok.type == "text" else []
            if len(parts) < 2:
                children.append(tok)
                continue
            for i, part in enumerate(parts):
                if i % 2:
                    children.append(Token("mark_open", "mark", 1))
                text = Token("text", "", 0)
                text.content = part
                children.append(text)
                if i % 2:
                    children.append(Token("mark_close", "mark", -1))
        block.children = children


def highlight_code(code, lang, _attrs):
    if lang.lower() == "mermaid":
        return f'<pre class="mermaid">{html.escape(code)}</pre>'
    try:
        lexer = get_lexer_by_name(lang) if lang else TextLexer()
    except ClassNotFound:
        lexer = TextLexer()
    # Output starting with <pre makes markdown-it use it unchanged.
    body = highlight(code, lexer, HtmlFormatter(nowrap=True))
    return f'<pre class="code"><code>{body}</code></pre>'


# Link previews, video players and other GitHub README extras.
VIDEO_TYPES = {".mp4": "video/mp4", ".m4v": "video/mp4", ".mov": "video/mp4",
               ".webm": "video/webm", ".ogv": "video/ogg"}
IMAGE_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
               ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml",
               ".bmp": "image/bmp", ".ico": "image/x-icon", ".avif": "image/avif"}
YOUTUBE = re.compile(r"^https?://(?:www\.|m\.)?(?:youtube\.com/(?:watch\?(?:[^#]*&)?v=|shorts/|embed/|live/)"
                     r"|youtube-nocookie\.com/embed/|youtu\.be/)([\w-]{11})")
GITHUB_REPO = re.compile(r"^https?://(?:www\.)?github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")
GITHUB_ASSET = re.compile(r"^https://github\.com/(?:user-attachments/assets/|[\w.-]+/[\w.-]+/assets/\d+/)")
MAX_PREVIEWS = 20
PAGE_LIMIT = 1024 * 1024


def video_html(url):
    u = html.escape(url)
    return (f'<figure class="media"><video controls preload="metadata" '
            f'controlslist="nofullscreen nodownload" src="{u}"></video>'
            f'<figcaption><a href="{u}">Open video externally</a></figcaption></figure>\n')


def youtube_html(video_id):
    url = f"https://www.youtube.com/watch?v={video_id}"
    return (f'<figure class="media"><a class="yt" href="{url}">'
            f'<img src="https://i.ytimg.com/vi/{video_id}/hqdefault.jpg" alt="YouTube video">'
            f'<span>&#9654;</span></a><figcaption><a data-preview="{url}" data-kind="youtube" '
            f'href="{url}">Watch on YouTube</a></figcaption></figure>\n')


def card_inner(url, info=None):
    """Content of a preview card; info is None until the details arrive."""
    repo = GITHUB_REPO.match(url)
    info = info or {}
    title = info.get("title") or ("/".join(repo.groups()) if repo else QUrl(url).host())
    desc = info.get("desc") or ("GitHub repository" if repo else url)
    image = info.get("image", "")
    picture = (f'<img src="{html.escape(image)}" alt="">'
               if image.startswith(("https://", "http://")) else "")
    return (f'{picture}<strong>{html.escape(title)}</strong><span>{html.escape(desc[:220])}</span>'
            f'<small>{html.escape(info.get("meta") or QUrl(url).host())}</small>')


def parse_preview(url, kind, data):
    """Turn a downloaded reply into card fields."""
    text = data.decode("utf-8", errors="replace")
    if kind in ("repo", "youtube"):
        item = json.loads(text)
        if kind == "youtube":
            return {"title": item.get("title", "")}
        parts = [item.get("language"), f"\u2605 {item.get('stargazers_count', 0):,}",
                 f"Forks {item.get('forks_count', 0):,}"]
        return {"title": item.get("full_name", ""), "desc": item.get("description") or "No description",
                "meta": " \u00b7 ".join(p for p in parts if p)}
    meta = {}
    for tag in re.findall(r"""<meta\b(?:[^>"']|"[^"]*"|'[^']*')*>""", text, re.I):
        attrs = {k.lower(): html.unescape(a or b) for k, a, b in
                 re.findall(r"""([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')""", tag)}
        key = (attrs.get("property") or attrs.get("name") or "").lower()
        if key and attrs.get("content"):
            meta.setdefault(key, attrs["content"].strip())
    found = re.search(r"<title[^>]*>([^<]{0,500})", text, re.I)
    image = meta.get("og:image") or meta.get("twitter:image") or ""
    return {"title": meta.get("og:title") or (html.unescape(found.group(1)).strip() if found else ""),
            "desc": meta.get("og:description") or meta.get("description") or "",
            "image": QUrl(url).resolved(QUrl(image)).toString() if image else ""}


def is_public(url):
    """Never request previews from this machine or the local network."""
    target = QUrl(url)
    host = target.host().lower()
    if target.scheme() not in ("http", "https") or "." not in host and ":" not in host:
        return False
    try:
        return ipaddress.ip_address(host).is_global
    except ValueError:
        return not host.endswith((".local", ".localhost", ".lan", ".internal"))


def embed(url):
    """HTML for a URL that sits alone in its paragraph."""
    if m := YOUTUBE.match(url):
        return youtube_html(m.group(1))
    if url.split("?")[0].split("#")[0].lower().endswith(tuple(VIDEO_TYPES)) or GITHUB_ASSET.match(url):
        return video_html(url)
    if not url.startswith(("http://", "https://")):
        return None
    kind = "repo" if GITHUB_REPO.match(url) else "page"
    u = html.escape(url)
    return (f'<p><a class="card" data-preview="{u}" data-kind="{kind}" href="{u}">'
            f'{card_inner(url)}</a></p>\n')


def embeds_rule(state):
    """Swap bare URLs and video "images" for players, thumbnails and cards."""
    tokens = state.tokens
    for i, tok in enumerate(tokens):
        if tok.type != "inline":
            continue
        kids = [c for c in tok.children if not (c.type == "text" and not c.content)]
        if (len(kids) == 3 and kids[0].type == "link_open"
                and kids[0].markup in ("linkify", "autolink")
                and i > 0 and tokens[i - 1].type == "paragraph_open" and not tokens[i - 1].hidden):
            block = embed(kids[0].attrGet("href"))
            if block:
                for wrapper in (tokens[i - 1], tokens[i + 1]):
                    wrapper.type, wrapper.content = "html_inline", ""
                tok.children = [Token("html_inline", "", 0, content=block)]
                continue
        for n, child in enumerate(tok.children):
            src = child.attrGet("src") if child.type == "image" else None
            if src and src.split("?")[0].lower().endswith(tuple(VIDEO_TYPES)):
                tok.children[n] = Token("html_inline", "", 0, content=video_html(src))


def emoji_rule(state):
    """:rocket: style shortcodes, outside code."""
    for block in state.tokens:
        for tok in block.children or []:
            if tok.type == "text" and ":" in tok.content:
                tok.content = emoji.emojize(tok.content, language="alias")


def fix_raw_html(body):
    """Give raw <video> tags controls; turn YouTube iframes into thumbnails."""
    body = re.sub(r"<video(?![^>]*\bcontrols\b)", "<video controls", body)

    def frame(m):
        found = YOUTUBE.match(html.unescape(m.group(1)))
        return youtube_html(found.group(1)) if found else m.group(0)

    return re.sub(r'<iframe\b[^>]*?\bsrc="([^"]+)"[^>]*>\s*(?:</iframe>)?', frame, body)


def inline_media(body, limit=50 * 1024 * 1024):
    """Embed local pictures and videos: Qt blocks file:// media while web images are allowed."""
    def swap(m):
        path = Path(QUrl(html.unescape(m.group(2))).toLocalFile())
        mime = {**IMAGE_TYPES, **VIDEO_TYPES}.get(path.suffix.lower())
        try:
            if not mime or path.stat().st_size > limit:
                return m.group(0)
            data = base64.b64encode(path.read_bytes()).decode()
        except OSError:
            return m.group(0)
        return f'{m.group(1)}"data:{mime};base64,{data}"'

    return re.sub(r'(<(?:img|video|source)\b[^>]*?\b(?:src|poster)=)"(file:[^"]*)"', swap, body)


def make_parser():
    md = MarkdownIt("commonmark", {"html": True, "highlight": highlight_code})
    md.enable(["table", "strikethrough"])
    md.use(front_matter_plugin).use(footnote_plugin).use(tasklists_plugin)
    md.use(anchors_plugin, max_level=6)
    md.use(deflist_plugin)
    md.use(dollarmath_plugin, allow_space=False, allow_digits=False, double_inline=True)
    # Before "inline", so the [!NOTE] marker is removed before it is parsed.
    md.core.ruler.before("inline", "callouts", callouts_rule)
    md.core.ruler.push("mark", mark_rule)
    if linkify_it:
        md.options["linkify"] = True
        md.enable("linkify")
        # Only real URLs: otherwise "README.md" would turn into a web link.
        md.linkify.set({"fuzzy_link": False})
    md.core.ruler.push("embeds", embeds_rule)
    if emoji:
        md.core.ruler.push("emoji", emoji_rule)
    return md


def absolutize(body, folder):
    """Point relative image/link paths at the folder of the open file."""
    base = QUrl.fromLocalFile(str(folder) + "/")

    def fix(m):
        attr, value = m.group(1), html.unescape(m.group(2))
        if value.startswith("#") or re.match(r"^[a-zA-Z][\w+.-]+:", value):
            return m.group(0)
        url = base.resolved(QUrl(value)).toString(QUrl.FullyEncoded)
        return f'{attr}="{html.escape(url)}"'

    return re.sub(r'\b(src|href)="([^"]*)"', fix, body)


def build_page(body, theme):
    t = THEMES[theme]
    code_css = HtmlFormatter(style=t["style"]).get_style_defs("pre.code")
    box = "#000000" if theme == "dark" else "rgba(255,255,255,.55)"
    line = "rgba(255,255,255,.16)" if theme == "dark" else "rgba(80,90,140,.2)"
    # CSP blocks any script hidden inside an untrusted .md file.
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy"
 content="default-src 'none'; img-src file: https: http: data:; media-src data: https: http:; style-src 'unsafe-inline'">
<style>
{code_css}
html {{ background:transparent; color-scheme:{theme}; }}
::-webkit-scrollbar {{ width:9px; height:9px; background:transparent; }}
::-webkit-scrollbar-thumb {{ background:rgba(140,150,190,.4); border-radius:9px; }}
h1:hover,h2:hover,h3:hover {{ color:{t['accent']}; transition:color .2s; }}
body {{ color:{t['fg']}; max-width:860px; margin:0 auto; padding:32px 40px 80px;
 font:16px/1.65 -apple-system,"Segoe UI","Noto Sans",Ubuntu,sans-serif;
 overflow-wrap:break-word; }}
h1,h2,h3,h4,h5,h6 {{ line-height:1.3; margin:1.5em 0 .6em; }}
h1,h2 {{ border-bottom:1px solid {line}; padding-bottom:.3em; }}
body > :first-child {{ margin-top:0; }}
a {{ color:{t['link']}; text-decoration:none; }} a:hover {{ text-decoration:underline; }}
img {{ max-width:100%; border-radius:12px; }}
code {{ font-family:"JetBrains Mono","Fira Code",Consolas,"DejaVu Sans Mono",monospace;
 font-size:.88em; background:{box}; padding:.15em .35em; border-radius:5px; }}
pre, pre.code {{ background:{box}; border:1px solid {line};
 border-radius:16px; padding:14px 16px; overflow-x:auto; line-height:1.5; }}
pre code {{ background:none; padding:0; }}
blockquote {{ margin:1em 0; padding:0 1em; color:{t['muted']};
 border-left:4px solid {line}; }}
table {{ border-collapse:separate; border-spacing:0; border-radius:12px; display:block; width:fit-content; max-width:100%; overflow-x:auto; margin:1em 0; }}
table {{ border:1px solid {line}; }}
th,td {{ border:solid {line}; border-width:0 1px 1px 0; padding:6px 13px; }}
tr > :last-child {{ border-right:0; }}
tbody tr:last-child td {{ border-bottom:0; }}
th, tr:nth-child(even) td {{ background:{box}; }}
hr {{ border:0; border-top:2px solid {line}; margin:2em 0; }}
.media {{ margin:1em 0; }}
video {{ width:100%; max-height:70vh; border-radius:14px; border:1px solid {line}; }}
figcaption {{ font-size:13px; color:{t['muted']}; }}
.yt {{ position:relative; display:inline-block; max-width:100%; }}
.yt img {{ display:block; width:480px; }}
.yt span {{ position:absolute; inset:0; margin:auto; width:68px; height:48px; line-height:48px;
 text-align:center; color:#fff; background:rgba(0,0,0,.75); border-radius:14px; font-size:22px; }}
.card {{ display:flow-root; border:1px solid {line}; border-radius:16px; padding:14px 18px; }}
.card:hover {{ border-color:{t['accent']}; text-decoration:none; }}
.card img {{ float:right; width:150px; height:84px; object-fit:cover; margin-left:14px; }}
.card strong, .card span, .card small {{ display:block; }}
.card span {{ color:{t['fg']}; }} .card small {{ color:{t['muted']}; margin-top:6px; }}
.task-list-item {{ list-style:none; }}
.task-list-item input {{ margin:0 .5em 0 -1.4em; }}
pre.mermaid.drawn {{ background:transparent; text-align:center; }}
pre.mermaid svg {{ max-width:100%; height:auto; }}
.diagram-error {{ color:#ef4444; font-size:.9em; }}
mark {{ background:rgba(250,204,21,.35); color:inherit; border-radius:4px; padding:0 .2em; }}
.math.block {{ overflow-x:auto; overflow-y:hidden; padding:4px 0; margin:1em 0; }}
dt {{ font-weight:bold; }} dd {{ margin:0 0 .6em 1.6em; }}
kbd {{ border:1px solid {line}; border-bottom-width:3px; border-radius:6px; padding:0 .4em; }}
blockquote.callout {{ color:{t['fg']}; background:{box}; border-radius:10px; padding:.2em 1em; }}
.callout-title {{ font-weight:bold; }}
{"".join(f"blockquote.{k} {{ border-left-color:{c}; }} .{k} > .callout-title {{ color:{c}; }}" for k, c in CALLOUTS.items())}
</style></head><body>{body}</body></html>"""


class Page(QWebEnginePage):
    """Keeps the view read-only: decides what a clicked link may do."""

    def __init__(self, window):
        super().__init__(window)
        self.window_ = window

    def acceptNavigationRequest(self, url, nav_type, is_main_frame):
        if url.toLocalFile() == self.window_.page_url.toLocalFile():
            return True
        if nav_type == QWebEnginePage.NavigationTypeLinkClicked:
            if url.scheme() in ("http", "https", "mailto"):
                QDesktopServices.openUrl(url)
            elif url.isLocalFile() and Path(url.toLocalFile()).suffix.lower() in VIDEO_TYPES:
                QDesktopServices.openUrl(url)  # system video player
            elif url.isLocalFile() and Path(url.toLocalFile()).suffix.lower() in EXTENSIONS:
                path = url.toLocalFile()
                QTimer.singleShot(0, lambda: self.window_.open_file(path))
            else:
                self.window_.statusBar().showMessage("Only Markdown and web links open", 4000)
        return False


class Viewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.theme = "dark"
        self.path = None
        self.parser = make_parser()
        self.tmp = tempfile.TemporaryDirectory(prefix="mdviewer-")
        self.page_file = Path(self.tmp.name) / "page.html"
        self.page_url = QUrl.fromLocalFile(str(self.page_file))
        self.scroll_to = 0
        self.libraries, self.missing = load_libraries()
        self.net = QNetworkAccessManager(self)
        self.previews = {}  # URL -> card fields (None while loading)
        self.wanted = []    # (URL, kind) of the cards in the open file

        self.view = QWebEngineView()
        self.view.setPage(Page(self))
        self.view.setContextMenuPolicy(Qt.NoContextMenu)
        self.view.setAcceptDrops(False)
        self.view.setAttribute(Qt.WA_TranslucentBackground)
        self.view.setStyleSheet("background: transparent")
        self.view.page().setBackgroundColor(Qt.transparent)
        self.view.settings().setAttribute(
            QWebEngineSettings.LocalContentCanAccessRemoteUrls, True)
        self.view.loadFinished.connect(self.restore_scroll)

        self.toc = TocTree()
        self.toc.setHeaderLabel("Contents")
        self.toc.setMouseTracking(True)
        self.toc.itemClicked.connect(self.jump)

        # Move the arrow along as the document scrolls (at most every 80 ms).
        self.spy_timer = QTimer(self, singleShot=True, interval=80)
        self.spy_timer.timeout.connect(self.find_current_heading)
        self.view.page().scrollPositionChanged.connect(self.queue_heading_check)

        def glass(child, margin):
            frame = QFrame(objectName="glass")
            layout = QVBoxLayout(frame)
            layout.setContentsMargins(margin, margin, margin, margin)
            layout.addWidget(child)
            return frame

        self.side = glass(self.toc, 8)
        split = QSplitter()
        split.setHandleWidth(10)
        split.addWidget(self.side)
        self.side.hide()  # Ctrl+S shows it
        self.side_open = False
        self.side_width = 240
        self.side_anim = QVariantAnimation(self)
        self.side_anim.setDuration(250)
        self.side_anim.setEasingCurve(QEasingCurve.InOutCubic)
        self.side_anim.valueChanged.connect(self.side_step)
        self.side_anim.finished.connect(self.sidebar_done)
        split.addWidget(glass(self.view, 8))
        split.setStretchFactor(1, 1)
        self.chat = ChatPanel(self.document_text)
        split.addWidget(self.chat)
        split.setCollapsible(2, False)
        split.setStretchFactor(2, 0)
        split.setSizes([240, 860, 360])
        self.chat.hide()  # Ctrl+Shift+A shows it
        self.chat_open = False
        self.chat_width = 360
        self.chat_anim = QVariantAnimation(self)
        self.chat_anim.setDuration(250)
        self.chat_anim.setEasingCurve(QEasingCurve.InOutCubic)
        self.split = split
        self.chat_anim.valueChanged.connect(self.chat_step)
        self.chat_anim.finished.connect(self.chat_done)

        central = QWidget()
        self.column = QVBoxLayout(central)
        self.column.setContentsMargins(12, 12, 12, 12)
        self.column.setSpacing(10)
        self.column.addWidget(split, 1)
        self.setCentralWidget(central)

        # Editors often save by replacing the file, so watch and debounce.
        self.watcher = QFileSystemWatcher(self)
        self.reload_timer = QTimer(self, singleShot=True, interval=250)
        self.reload_timer.timeout.connect(lambda: self.render(keep_scroll=True))
        self.watcher.fileChanged.connect(lambda _: self.reload_timer.start())

        self.build_toolbar()
        # The bottom bar only takes space while it has something to say.
        status = self.statusBar()
        status.setSizeGripEnabled(False)
        status.messageChanged.connect(lambda text: status.setVisible(bool(text)))
        status.hide()
        self.setAcceptDrops(True)
        self.resize(1100, 760)
        self.setWindowTitle("MD Viewer")
        self.apply_theme()
        self.render()
        if self.missing:
            self.statusBar().showMessage("Missing next to mdviewer.py: " + ", ".join(self.missing))

    def build_toolbar(self):
        self.bar = QFrame(objectName="glass")
        row = QHBoxLayout(self.bar)
        row.setContentsMargins(8, 6, 8, 6)
        row.setSpacing(4)
        self.buttons = []

        # Actions live on the window, so shortcuts work while the bar is hidden.
        def shortcut(key, slot):
            a = QAction(self)
            a.setShortcut(QKeySequence(key))
            a.triggered.connect(lambda _=False: slot())
            self.addAction(a)

        def button(name, key, slot):
            shortcut(key, slot)
            b = GlassButton(name)
            b.setToolTip(f"{name} ({key})")
            b.clicked.connect(lambda _=False: slot())
            row.addWidget(b)
            self.buttons.append(b)

        button("Open", "Ctrl+O", self.choose_file)
        button("Sidebar", "Ctrl+S", self.toggle_sidebar)
        button("Theme", "Ctrl+T", self.toggle_theme)
        button("Zoom out", "Ctrl+-", lambda: self.zoom(-0.1))
        button("Zoom in", "Ctrl+=", lambda: self.zoom(0.1))
        button("Reset", "Ctrl+0", lambda: self.view.setZoomFactor(1.0))
        button("AI chat", "Ctrl+Shift+A", self.toggle_chat)
        row.addStretch()
        self.search = QLineEdit(self, placeholderText="Find in page (Esc to close)")
        self.search.setObjectName("find")
        self.search.setFixedWidth(420)
        self.search.hide()
        self.search.textChanged.connect(self.view.findText)
        self.search.returnPressed.connect(lambda: self.view.findText(self.search.text()))
        button("Hide bar", "Ctrl+H", self.toggle_bar)
        shortcut("Ctrl+F", self.focus_search)
        shortcut("Esc", self.close_search)
        self.column.insertWidget(0, self.bar)

    def toggle_sidebar(self):
        """Slide the sidebar; pressing again halfway simply turns it around."""
        running = self.side_anim.state() == QVariantAnimation.Running
        self.side_anim.stop()
        if self.side_open and not running and self.side.width() > 1:
            self.side_width = self.side.width()  # remember a dragged width
        start = 1 if self.side.isHidden() else self.side.width()
        self.side_open = not self.side_open
        self.side.setFixedWidth(start)
        self.side.show()
        self.side_anim.setStartValue(start)
        self.side_anim.setEndValue(self.side_width if self.side_open else 1)
        self.side_anim.start()

    def side_step(self, width):
        """Give the sidebar its space explicitly; the splitter may have it at zero."""
        self.side.setFixedWidth(width)
        chat = 0 if self.chat.isHidden() else self.split.sizes()[2]
        self.split.setSizes([width, max(self.split.width() - width - chat, 0), chat])

    def sidebar_done(self):
        if not self.side_open:
            self.side.hide()
        # Let the splitter handle resize it again.
        self.side.setMinimumWidth(0)
        self.side.setMaximumWidth(16777215)
        if self.side_open:
            self.queue_heading_check()

    def toggle_chat(self):
        """Slide the AI panel in from the right."""
        running = self.chat_anim.state() == QVariantAnimation.Running
        self.chat_anim.stop()
        if self.chat_open and not running and self.chat.width() > 1:
            self.chat_width = self.chat.width()  # remember a dragged width
        start = 1 if self.chat.isHidden() else self.chat.width()
        self.chat_open = not self.chat_open
        self.chat.slide_width = self.chat_width
        self.chat.setFixedWidth(start)
        self.chat.show()
        self.chat_anim.setStartValue(start)
        self.chat_anim.setEndValue(self.chat_width if self.chat_open else 1)
        self.chat_anim.start()

    def chat_step(self, width):
        """Keep the panel against the right edge, so its left edge does the moving."""
        self.chat.setFixedWidth(width)
        side = self.split.sizes()[0]
        self.split.setSizes([side, max(self.split.width() - side - width, 0), width])

    def chat_done(self):
        if not self.chat_open:
            self.chat.hide()
            self.view.setFocus()
        self.chat.slide_width = 0
        self.chat.setMinimumWidth(280)
        self.chat.setMaximumWidth(16777215)
        self.chat.content.setGeometry(self.chat.rect())
        if self.chat_open:
            self.chat.input.setFocus()

    def document_text(self):
        if self.path is None:
            return None, ""
        try:
            return self.path, self.path.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            return self.path, ""

    def toggle_bar(self):
        show = self.bar.isHidden()
        self.bar.setVisible(show)
        if not show:
            self.view.setFocus()
            self.statusBar().showMessage("Top bar hidden. Press Ctrl+H to show it.", 4000)

    def focus_search(self):
        self.search.adjustSize()
        self.center_search()
        self.search.show()
        self.search.raise_()
        self.search.setFocus()
        self.search.selectAll()
        self.view.findText(self.search.text())

    def close_search(self):
        if self.search.isHidden():
            return
        self.search.hide()
        self.view.findText("")  # clear the highlights
        self.view.setFocus()

    def center_search(self):
        self.search.move((self.width() - self.search.width()) // 2,
                         (self.height() - self.search.height()) // 2)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.center_search()

    def paintEvent(self, event):
        t = THEMES[self.theme]
        p = QPainter(self)
        base = QLinearGradient(0, 0, self.width(), self.height())
        base.setColorAt(0, QColor(t["bg"]))
        base.setColorAt(1, QColor(t["panel"]))
        p.fillRect(self.rect(), base)
        for x, y, color in t["blobs"]:
            glow = QRadialGradient(x * self.width(), y * self.height(), 0.55 * self.width())
            inner, outer = QColor(color), QColor(color)
            inner.setAlpha(125)
            outer.setAlpha(0)
            glow.setColorAt(0, inner)
            glow.setColorAt(1, outer)
            p.fillRect(self.rect(), glow)

    def choose_file(self):
        start = str(self.path.parent) if self.path else str(Path.home())
        name, _ = QFileDialog.getOpenFileName(
            self, "Open Markdown", start, "Markdown (*.md *.markdown *.mdown *.mkd)",
            options=QFileDialog.DontUseNativeDialog)
        if name:
            self.open_file(name)

    def open_file(self, name):
        path = Path(name).expanduser().resolve()
        if path.suffix.lower() not in EXTENSIONS or not path.is_file():
            QMessageBox.warning(self, "MD Viewer", f"Not a Markdown file:\n{path}")
            return
        if self.watcher.files():
            self.watcher.removePaths(self.watcher.files())
        self.path = path
        self.chat.document_changed(path)
        self.setWindowTitle(f"{path.name} - MD Viewer")
        self.statusBar().showMessage(str(path), 3000)
        self.render()

    def render(self, keep_scroll=False):
        self.scroll_to = self.view.page().scrollPosition().y() if keep_scroll else 0
        self.toc.clear()
        if self.path is None:
            body = ""
        else:
            try:
                text = self.path.read_text(encoding="utf-8-sig", errors="replace")
            except OSError as e:
                self.statusBar().showMessage(f"Cannot read file: {e}")
                return
            if str(self.path) not in self.watcher.files():
                self.watcher.addPath(str(self.path))
            env = {}
            tokens = self.parser.parse(text, env)
            self.fill_toc(tokens)
            body = self.parser.renderer.render(tokens, self.parser.options, env)
            body = inline_media(absolutize(fix_raw_html(body), self.path.parent))
        found = re.findall(r'data-preview="([^"]*)" data-kind="(\w+)"', body)
        self.wanted = list(dict.fromkeys((html.unescape(u), k) for u, k in found))[:MAX_PREVIEWS]
        for url, kind in self.wanted:
            self.fetch_preview(url, kind)
        self.page_file.write_text(build_page(body, self.theme), encoding="utf-8")
        if self.view.url().toLocalFile() == self.page_url.toLocalFile():
            self.view.setUrl(self.page_url)
            self.view.reload()
        else:
            self.view.load(self.page_url)

    def fill_toc(self, tokens):
        stack = []  # (level, item)
        for i, tok in enumerate(tokens):
            if tok.type != "heading_open":
                continue
            level = int(tok.tag[1])
            title = "".join(c.content for c in tokens[i + 1].children
                            if c.type in ("text", "code_inline", "math_inline"))
            item = QTreeWidgetItem([title])
            item.setData(0, Qt.UserRole, tok.attrGet("id"))
            while stack and stack[-1][0] >= level:
                stack.pop()
            if stack:
                stack[-1][1].addChild(item)
            else:
                self.toc.addTopLevelItem(item)
            stack.append((level, item))
        self.toc.expandAll()

    def queue_heading_check(self, *_):
        if not self.spy_timer.isActive():
            self.spy_timer.start()

    def find_current_heading(self):
        self.view.page().runJavaScript(
            CURRENT_HEADING_JS, QWebEngineScript.ApplicationWorld, self.mark_heading)

    def mark_heading(self, anchor):
        if not anchor:
            return
        items = QTreeWidgetItemIterator(self.toc)
        while items.value():
            item = items.value()
            if item.data(0, Qt.UserRole) == anchor:
                # If the user folded its section, mark the folded heading instead.
                parent = item.parent()
                while parent:
                    if not parent.isExpanded():
                        item = parent
                    parent = parent.parent()
                if item is not self.toc.currentItem():
                    self.toc.setCurrentItem(item)
                self.toc.scrollToItem(item)
                return
            items += 1

    def jump(self, item):
        url = QUrl(self.page_url)
        url.setFragment(item.data(0, Qt.UserRole))
        self.view.setUrl(url)

    def fetch_preview(self, url, kind):
        if url in self.previews or not is_public(url):
            return
        self.previews[url] = None
        source = QUrl(url)
        if kind == "repo":
            source = QUrl("https://api.github.com/repos/" + "/".join(GITHUB_REPO.match(url).groups()))
        elif kind == "youtube":
            source = QUrl("https://www.youtube.com/oembed?format=json&url="
                          + bytes(QUrl.toPercentEncoding(url)).decode())
        request = QNetworkRequest(source)
        request.setRawHeader(b"User-Agent", b"MDViewer")
        request.setTransferTimeout(10000)
        reply = self.net.get(request)
        buffer = bytearray()

        def read():
            buffer.extend(bytes(reply.readAll()))
            if len(buffer) > PAGE_LIMIT:
                reply.abort()  # the tags we need are near the top

        reply.readyRead.connect(read)
        reply.finished.connect(lambda: self.got_preview(url, kind, reply, buffer))

    def got_preview(self, url, kind, reply, buffer):
        try:
            if reply.error() != QNetworkReply.NoError and len(buffer) <= PAGE_LIMIT:
                raise ValueError(reply.errorString())
            self.previews[url] = parse_preview(url, kind, bytes(buffer))
            self.fill_card(url, kind)
        except (ValueError, AttributeError, TypeError):
            self.previews.pop(url, None)  # offline or refused: keep the plain card
        finally:
            reply.deleteLater()

    def fill_card(self, url, kind):
        info = self.previews.get(url)
        if not info:
            return
        if kind == "youtube":
            if not info.get("title"):
                return
            content = html.escape(info["title"])
        else:
            content = card_inner(url, info)
        self.view.page().runJavaScript(
            "for (const e of document.querySelectorAll('[data-preview]')) "
            f"if (e.dataset.preview === {json.dumps(url)}) e.innerHTML = {json.dumps(content)};",
            QWebEngineScript.ApplicationWorld)

    def restore_scroll(self, ok):
        """After a load: draw diagrams and math, then return to the old position."""
        if not ok:
            return
        for url, kind in self.wanted:
            self.fill_card(url, kind)
        page, world = self.view.page(), QWebEngineScript.ApplicationWorld
        self.queue_heading_check()
        # The libraries are large, so send them only if this document needs them.
        check = 'document.querySelector("pre.mermaid, .math") !== null && !window.enhanceReady'
        dark, scroll = json.dumps(self.theme == "dark"), json.dumps(self.scroll_to)

        def run(needs_libraries):
            if needs_libraries:
                for source in self.libraries:
                    page.runJavaScript(source + "\n;void 0;", world)
                page.runJavaScript("window.enhanceReady = true;", world)
            page.runJavaScript(ENHANCE_JS % {"dark": dark, "scroll": scroll}, world)

        page.runJavaScript(check, world, run)

    def zoom(self, step):
        self.view.setZoomFactor(min(3.0, max(0.5, self.view.zoomFactor() + step)))

    def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        self.apply_theme()
        self.render(keep_scroll=True)

    def apply_theme(self):
        t = THEMES[self.theme]
        pal = QPalette()
        for role, key in ((QPalette.Window, "panel"), (QPalette.Base, "bg"),
                          (QPalette.Button, "panel"), (QPalette.WindowText, "fg"),
                          (QPalette.Text, "fg"), (QPalette.ButtonText, "fg"),
                          (QPalette.PlaceholderText, "muted"), (QPalette.Highlight, "link")):
            pal.setColor(role, QColor(t[key]))
        QApplication.instance().setPalette(pal)
        QApplication.instance().setStyleSheet(stylesheet(t))
        for b in self.buttons:
            b.recolor(t["fg"], t["accent"])
        self.update()

    def dragEnterEvent(self, event):
        if any(Path(u.toLocalFile()).suffix.lower() in EXTENSIONS
               for u in event.mimeData().urls()):
            event.acceptProposedAction()

    def dropEvent(self, event):
        for u in event.mimeData().urls():
            if Path(u.toLocalFile()).suffix.lower() in EXTENSIONS:
                self.open_file(u.toLocalFile())
                break


def install():
    """Register MD Viewer in the app menu and create a desktop shortcut."""
    apps = Path.home() / ".local/share/applications"
    apps.mkdir(parents=True, exist_ok=True)

    def q(s):
        s = re.sub(r'(["`$\\])', r"\\\1", str(s))
        return '"' + s.replace("\\", "\\\\").replace("%", "%%") + '"'

    entry = (
        "[Desktop Entry]\nType=Application\nName=MD Viewer\n"
        f"Exec={q(sys.executable)} {q(Path(__file__).resolve())} %f\n"
        "MimeType=text/markdown;text/x-markdown;\n"
        f"Icon={APP_ICON}\nStartupWMClass=mdviewer\nTerminal=false\nCategories=Utility;Viewer;\n"
    )
    menu_entry = apps / "mdviewer.desktop"
    menu_entry.write_text(entry, encoding="utf-8")
    menu_entry.chmod(0o755)

    # Respect the user's configured XDG desktop folder (which may not be ~/Desktop).
    desktop_dir = None
    if shutil.which("xdg-user-dir"):
        result = subprocess.run(
            ["xdg-user-dir", "DESKTOP"], capture_output=True, text=True, check=False)
        if result.returncode == 0 and result.stdout.strip():
            desktop_dir = Path(result.stdout.strip()).expanduser()
    if desktop_dir is None:
        desktop_dir = Path.home() / "Desktop"

    desktop_dir.mkdir(parents=True, exist_ok=True)
    desktop_shortcut = desktop_dir / "MD Viewer.desktop"
    desktop_shortcut.write_text(entry, encoding="utf-8")
    desktop_shortcut.chmod(0o755)

    # GNOME uses this metadata to mark a copied launcher as trusted.
    if shutil.which("gio"):
        subprocess.run(
            ["gio", "set", str(desktop_shortcut), "metadata::trusted", "true"],
            check=False)

    if shutil.which("xdg-mime"):
        for mime in ("text/markdown", "text/x-markdown"):
            subprocess.run(["xdg-mime", "default", "mdviewer.desktop", mime], check=False)
    if shutil.which("update-desktop-database"):
        subprocess.run(["update-desktop-database", str(apps)], check=False)

    print(f"Installed application menu entry: {menu_entry}")
    print(f"Created desktop shortcut: {desktop_shortcut}")
    print("If your desktop asks, choose 'Allow Launching' for the shortcut.")


def main():
    if "--install" in sys.argv:
        install()
        return
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setApplicationName("MD Viewer")
    app.setDesktopFileName("mdviewer")
    app.setWindowIcon(QIcon(str(APP_ICON)))
    window = Viewer()
    window.show()
    args = app.arguments()[1:]
    if args:
        window.open_file(args[0])
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
