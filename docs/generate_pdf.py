#!/usr/bin/env python3
"""Generate a simple, clean PDF documentation for MD Viewer."""
from pathlib import Path
import textwrap

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm, cm
    from reportlab.lib.colors import HexColor, black, white
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        PageBreak, Preformatted, KeepTogether, ListFlowable, ListItem
    )
    from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab", "-q"])
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm, cm
    from reportlab.lib.colors import HexColor, black, white
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        PageBreak, Preformatted, KeepTogether, ListFlowable, ListItem
    )
    from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY

OUT = Path(__file__).resolve().parent / "MD-Viewer-Setup-Guide.pdf"

# Colors
DARK = HexColor("#0d1117")
ACCENT = HexColor("#58a6ff")
GREEN = HexColor("#3fb950")
ORANGE = HexColor("#d29922")
MUTED = HexColor("#8b949e")
CODE_BG = HexColor("#161b22")
BORDER = HexColor("#30363d")

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="TitleMain",
    fontName="Helvetica-Bold",
    fontSize=28,
    textColor=DARK,
    spaceAfter=6,
    alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="Subtitle",
    fontName="Helvetica",
    fontSize=12,
    textColor=MUTED,
    spaceAfter=20,
    alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="H1",
    fontName="Helvetica-Bold",
    fontSize=16,
    textColor=DARK,
    spaceBefore=18,
    spaceAfter=8,
    borderPadding=3,
))
styles.add(ParagraphStyle(
    name="H2",
    fontName="Helvetica-Bold",
    fontSize=13,
    textColor=HexColor("#1f6feb"),
    spaceBefore=12,
    spaceAfter=6,
))
styles.add(ParagraphStyle(
    name="Body",
    fontName="Helvetica",
    fontSize=10,
    textColor=black,
    leading=14,
    spaceAfter=6,
    alignment=TA_JUSTIFY,
))
styles.add(ParagraphStyle(
    name="CodeBlock",
    fontName="Courier",
    fontSize=8.5,
    textColor=HexColor("#c9d1d9"),
    backColor=CODE_BG,
    leading=12,
    leftIndent=4,
    rightIndent=4,
    spaceBefore=4,
    spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="BulletText",
    fontName="Helvetica",
    fontSize=10,
    leading=13,
    leftIndent=12,
    spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="Footer",
    fontName="Helvetica",
    fontSize=8,
    textColor=MUTED,
    alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="TableCell",
    fontName="Helvetica",
    fontSize=9,
    leading=12,
))

def code_block(text):
    return Preformatted(text.strip(), styles["CodeBlock"], maxLineLength=95)

def bullet(text):
    return Paragraph(f"• {text}", styles["BulletText"])

story = []

# Cover
story.append(Spacer(1, 40*mm))
story.append(Paragraph("MD Viewer", styles["TitleMain"]))
story.append(Paragraph("Cross-Platform Markdown Reader", styles["Subtitle"]))
story.append(Paragraph("Setup &amp; Installation Guide", styles["Subtitle"]))
story.append(Spacer(1, 10*mm))
story.append(Paragraph(
    "Android • Linux • Windows<br/>Black glass UI • Table of contents • Syntax highlighting",
    ParagraphStyle("Center", parent=styles["Body"], alignment=TA_CENTER, textColor=MUTED)
))
story.append(Spacer(1, 20*mm))
story.append(Paragraph(
    "This document describes how to install and run MD Viewer on every supported platform, "
    "the repository layout, and how to build a portable Windows executable.",
    styles["Body"]
))
story.append(PageBreak())

# 1. Overview
story.append(Paragraph("1. Overview", styles["H1"]))
story.append(Paragraph(
    "MD Viewer is a lightweight, view-only Markdown application. It renders Markdown with a "
    "modern dark (and light) glass-style interface, a collapsible table-of-contents sidebar, "
    "syntax-highlighted code blocks, tables, task lists and footnotes.",
    styles["Body"]
))
story.append(Paragraph(
    "The application is written in Python with PySide6 (Qt). The same core source is used on "
    "Linux and Windows. A pre-built Android APK is included. A portable Windows EXE can be "
    "produced with the supplied scripts or GitHub Actions.",
    styles["Body"]
))

# 2. Repository structure
story.append(Paragraph("2. Repository structure", styles["H1"]))
story.append(code_block("""
MD-Viewer/
├── Android/
│   └── MdViewer.apk              # Ready Android package
├── Linux/
│   ├── mdviewer-setup.sh         # Full installer + desktop entry
│   └── start.sh                  # Quick launcher
├── Windows/
│   ├── mdviewer.py
│   ├── requirements-windows.txt
│   ├── start.bat                 # One-click launcher
│   ├── build-exe.bat             # Build portable EXE
│   └── create-desktop-icon.bat   # Desktop shortcut
├── .github/workflows/
│   └── build-windows-exe.yml
├── mdviewer.py                   # Main source
├── mdviewer.svg                  # Icon
└── README.md
"""))

# 3. Android
story.append(Paragraph("3. Android installation", styles["H1"]))
story.append(Paragraph(
    "The APK is already built and located at <b>Android/MdViewer.apk</b>.",
    styles["Body"]
))
story.append(Paragraph("3.1 Steps", styles["H2"]))
for t in [
    "Copy <b>MdViewer.apk</b> to the device (USB, cloud storage, or download from a Release).",
    "Open the APK with a file manager. If blocked, enable “Install unknown apps” for that source.",
    "Confirm installation. The app appears in the launcher as <b>MD Viewer</b>.",
    "Open any .md file or use the in-app file picker.",
]:
    story.append(bullet(t))
story.append(Paragraph(
    "No additional runtime or permissions beyond normal file access are required.",
    styles["Body"]
))

# 4. Linux
story.append(Paragraph("4. Linux installation", styles["H1"]))
story.append(Paragraph(
    "Tested on Arch Linux, Ubuntu/Debian and Fedora. The installer needs an internet connection "
    "and sudo rights for system packages.",
    styles["Body"]
))
story.append(Paragraph("4.1 Full install (recommended)", styles["H2"]))
story.append(code_block("bash Linux/mdviewer-setup.sh"))
story.append(Paragraph(
    "The script installs Qt / WebEngine and Markdown libraries via the distro package manager "
    "where possible, places the application under <b>~/.Apps/mdviewer</b>, and creates a "
    "desktop entry so the app appears in the application menu.",
    styles["Body"]
))
story.append(Paragraph("4.2 Quick start (no system install)", styles["H2"]))
story.append(code_block("bash Linux/start.sh [optional-file.md]"))
story.append(Paragraph(
    "Uses an already-installed copy if present; otherwise creates a local virtual environment "
    "and runs the source from the repository.",
    styles["Body"]
))
story.append(Paragraph("4.3 Uninstall", styles["H2"]))
story.append(code_block("""rm -rf ~/.Apps/mdviewer
rm -f ~/.local/share/applications/mdviewer.desktop"""))

# 5. Windows
story.append(Paragraph("5. Windows installation", styles["H1"]))
story.append(Paragraph("5.1 Run from source", styles["H2"]))
story.append(Paragraph(
    "Install Python 3 from python.org and enable “Add Python to PATH”. Then:",
    styles["Body"]
))
story.append(code_block("Windows\\start.bat"))
story.append(Paragraph(
    "The batch file installs the required packages the first time and launches the application. "
    "You can pass a Markdown file path as an argument.",
    styles["Body"]
))
story.append(Paragraph("5.2 Desktop icon", styles["H2"]))
story.append(code_block("Windows\\create-desktop-icon.bat"))
story.append(Paragraph(
    "Creates a Desktop shortcut that points to start.bat.",
    styles["Body"]
))
story.append(Paragraph("5.3 Portable EXE (no Python required)", styles["H2"]))
story.append(Paragraph("<b>Via GitHub Actions</b>", styles["Body"]))
for t in [
    "Push the repository to GitHub.",
    "Open Actions → “Build MD Viewer for Windows” → Run workflow.",
    "Download the artifact and extract <b>MD Viewer.exe</b>.",
]:
    story.append(bullet(t))
story.append(Paragraph("<b>Local build</b>", styles["Body"]))
story.append(code_block("""cd Windows
build-exe.bat"""))
story.append(Paragraph(
    "Produces <b>Windows\\dist\\MD Viewer.exe</b>. The first launch may be slower while "
    "PyInstaller extracts its bundle. Windows SmartScreen may warn about an unsigned binary; "
    "choose “More info” → “Run anyway”.",
    styles["Body"]
))

# 6. Shortcuts
story.append(Paragraph("6. Keyboard shortcuts", styles["H1"]))
data = [
    [Paragraph("<b>Shortcut</b>", styles["TableCell"]),
     Paragraph("<b>Action</b>", styles["TableCell"])],
    [Paragraph("Ctrl+O", styles["TableCell"]), Paragraph("Open file", styles["TableCell"])],
    [Paragraph("Ctrl+H", styles["TableCell"]), Paragraph("Toggle top bar", styles["TableCell"])],
    [Paragraph("Ctrl+S", styles["TableCell"]), Paragraph("Toggle sidebar", styles["TableCell"])],
    [Paragraph("Ctrl+T", styles["TableCell"]), Paragraph("Switch light / dark theme", styles["TableCell"])],
    [Paragraph("Ctrl+F", styles["TableCell"]), Paragraph("Find in page", styles["TableCell"])],
    [Paragraph("Ctrl+= / Ctrl+-", styles["TableCell"]), Paragraph("Zoom in / out", styles["TableCell"])],
    [Paragraph("Ctrl+0", styles["TableCell"]), Paragraph("Reset zoom", styles["TableCell"])],
]
t = Table(data, colWidths=[55*mm, 100*mm])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f0f3f6")),
    ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(t)
story.append(Spacer(1, 6*mm))
story.append(Paragraph(
    "You can also drag and drop a .md file onto the window.",
    styles["Body"]
))

# 7. Troubleshooting
story.append(Paragraph("7. Troubleshooting", styles["H1"]))
data2 = [
    [Paragraph("<b>Problem</b>", styles["TableCell"]),
     Paragraph("<b>Solution</b>", styles["TableCell"])],
    [Paragraph("Linux app does not start", styles["TableCell"]),
     Paragraph("Run from a terminal and read the error output.", styles["TableCell"])],
    [Paragraph("Arch package 404", styles["TableCell"]),
     Paragraph("sudo pacman -Syu then re-run the installer.", styles["TableCell"])],
    [Paragraph("Windows: Python not found", styles["TableCell"]),
     Paragraph("Re-install Python and tick “Add to PATH”.", styles["TableCell"])],
    [Paragraph("SmartScreen warning", styles["TableCell"]),
     Paragraph("Expected for unsigned EXE – choose Run anyway.", styles["TableCell"])],
    [Paragraph("Wrong app opens .md files", styles["TableCell"]),
     Paragraph("Right-click → Open with → MD Viewer → set default.", styles["TableCell"])],
]
t2 = Table(data2, colWidths=[55*mm, 100*mm])
t2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f0f3f6")),
    ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(t2)

# Footer note
story.append(Spacer(1, 15*mm))
story.append(Paragraph(
    "MD Viewer – Setup Guide  •  Generated for GitHub release packaging",
    styles["Footer"]
))

doc = SimpleDocTemplate(
    str(OUT),
    pagesize=A4,
    leftMargin=18*mm,
    rightMargin=18*mm,
    topMargin=16*mm,
    bottomMargin=16*mm,
    title="MD Viewer – Setup Guide",
    author="MD Viewer",
)
doc.build(story)
print(f"PDF written: {OUT}")
print(f"Size: {OUT.stat().st_size} bytes")
