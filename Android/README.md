# MD VIEWER — Android Markdown Reader

**A lightweight Android application for reading Markdown documents with a modern interface, rich formatting, and interactive content previews.**

![Platform](https://img.shields.io/badge/Platform-Android-green)
![Language](https://img.shields.io/badge/Language-Kotlin-purple)
![Rendering](https://img.shields.io/badge/Renderer-Android%20WebView-blue)
![Markdown](https://img.shields.io/badge/Markdown-CommonMark-orange)
![Version](https://img.shields.io/badge/Versions-V1%20%7C%20V2-black)

---

## 1. About the Project

**MD VIEWER** is an Android Markdown reading application designed to display `.md` files in a clean, comfortable, and modern reading environment.

The application uses native Android components for its interface and Android WebView for rendering Markdown content.

The project has two major versions:

- **V1 — Original Markdown Reader:** Provides essential Markdown reading, navigation, search, themes, and document controls.
- **V2 — Enhanced Markdown Reader:** Builds on V1 with richer web content, interactive media, link previews, and improved Mermaid diagram rendering.

The main goal is to make Markdown documents look like properly formatted documents rather than raw text files.

## 2. Version Overview

| Feature | V1 APK | V2 APK |
|---|---|---|
| Markdown rendering | Yes | Yes |
| Dark theme | Yes | Yes |
| Light theme | Yes | Yes |
| Contents sidebar | Yes | Yes |
| Document search | Yes | Yes |
| Zoom controls | Yes | Yes |
| Markdown tables | Yes | Yes |
| Syntax highlighting | Yes | Yes |
| Mermaid diagrams | Existing support | Improved rendering |
| Clickable plain URLs | Basic links | Enhanced link handling |
| Website preview cards | — | Added |
| GitHub repository previews | — | Added |
| YouTube previews | — | Added |
| Video content support | Basic | Enhanced |
| Emoji shortcodes | — | Added |
| Local media support | Yes | Improved handling |

---

# 3. V1 — Original Android Markdown Reader

V1 provides the foundation of MD VIEWER. It focuses on essential Markdown rendering, document navigation, and reading comfort.

## 3.1 Modern User Interface

- Clean and minimal Android interface.
- Pure black dark theme.
- Light theme support.
- Rounded interface elements.
- Icon-based toolbar controls.
- Hideable top toolbar.
- Sidebar initially hidden.
- Modern Android-style appearance.

## 3.2 Markdown Rendering

V1 supports common Markdown formatting:

| Markdown Element | Example |
|---|---|
| Headings | `# Heading` |
| Bold | `**Bold text**` |
| Italic | `*Italic text*` |
| Strikethrough | `~~Text~~` |
| Lists | `- Item` |
| Numbered lists | `1. Item` |
| Blockquotes | `> Quote` |
| Tables | Markdown tables |
| Task lists | `- [x] Completed` |
| Images | `![Image](image.png)` |
| Links | `[Google](https://google.com)` |

Additional formatting includes syntax highlighting, footnotes, definition lists, callouts, mathematical expressions, and Mermaid diagrams where supported by the renderer.

## 3.3 Document Navigation

V1 includes:

- Automatic table of contents from document headings.
- Sidebar navigation.
- Quick navigation between sections.
- Hideable sidebar.
- Document reading position support.

## 3.4 Search in Document

The built-in search system allows users to:

- Search text inside the current Markdown document.
- Move to the previous match.
- Move to the next match.
- View the current match count.
- Highlight matching text.
- Clear search results.

## 3.5 Reading Controls

- Zoom in.
- Zoom out.
- Reset zoom.
- Open Markdown files using the Android file picker.
- Support for local document resources.
- External browser handling for web links.

---

# 4. V2 — Enhanced Markdown Reader

V2 extends the original V1 reader with richer content and more interactive Markdown documents.

The existing V1 functionality is intended to remain available.

## 4.1 Improved Mermaid Diagram Rendering

Mermaid allows users to create diagrams using simple text-based syntax.

V2 improves Mermaid integration by using the local Mermaid JavaScript library inside Android WebView.

Supported diagram examples include:

- Flowcharts
- Sequence diagrams
- Class diagrams
- State diagrams
- Entity relationship diagrams
- Gantt charts
- Pie charts
- Mind maps
- Timeline diagrams

### Example: Mermaid Flowchart

```mermaid
flowchart TD
    A[Open Markdown File] --> B[Parse Markdown]
    B --> C[Generate HTML]
    C --> D[Detect Mermaid Blocks]
    D --> E[Render Diagram]
    E --> F[Display in WebView]
```

### Example: Mermaid Sequence Diagram

```mermaid
sequenceDiagram
    participant User
    participant App
    participant Renderer
    participant WebView

    User->>App: Open Markdown
    App->>Renderer: Parse document
    Renderer->>WebView: Generate HTML
    WebView->>WebView: Render Mermaid
    WebView-->>User: Display document
```

### Mermaid Rendering Process

1. The user opens a Markdown document.
2. The Markdown renderer generates HTML.
3. Mermaid code blocks are identified.
4. Mermaid JavaScript processes the diagram syntax.
5. The resulting SVG diagram is displayed inside WebView.

**Important:** Mermaid rendering requires the Mermaid JavaScript library to load successfully. The V2 implementation uses a local asset to reduce dependence on an external CDN.

## 4.2 Clickable Plain URLs

V2 improves handling of ordinary URLs written directly inside Markdown documents.

Example:

```markdown
# Useful Websites

https://github.com

https://google.com

https://developer.android.com
```

The URLs can be converted into clickable links instead of remaining ordinary text.

## 4.3 Website Preview Cards

V2 introduces website preview functionality.

When supported metadata is available, a website link can display a preview containing:

- Website title.
- Website description.
- Preview image.
- Clickable destination.

Example:

```markdown
# Website Preview

https://github.com
```

The application can retrieve webpage metadata using an external metadata service.

**Internet access is required.** Preview availability depends on the destination website and metadata service.

## 4.4 GitHub Repository Preview

V2 adds GitHub repository preview support.

Example:

```markdown
# My Repository

https://github.com/sayan08880/PORTFOLIO
```

A supported repository preview can display:

- Repository name.
- Repository description.
- Programming language.
- Stars.
- Fork count.
- Repository link.

Repository information depends on GitHub API availability and the repository's public metadata.

## 4.5 YouTube Preview

V2 adds YouTube link recognition and preview support.

Example:

```markdown
# Video Tutorial

https://www.youtube.com/watch?v=VIDEO_ID
```

A supported YouTube preview can show:

- Video thumbnail.
- Video title when available.
- Clickable video destination.

YouTube playback behavior depends on Android WebView compatibility and YouTube restrictions. Opening a video externally in a browser may be necessary.

## 4.6 HTML5 Video Support

V2 expands Markdown document media support with HTML5 video elements.

Example:

```html
<video controls width="100%">
    <source src="https://example.com/video.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
</video>
```

The reader can display compatible video content through WebView.

Video compatibility depends on the device, codec, media format, permissions, and URL availability.

## 4.7 Emoji Shortcodes

V2 introduces emoji shortcode conversion.

Examples:

| Shortcode | Result |
|---|---|
| `:rocket:` | 🚀 |
| `:smile:` | 😄 |
| `:heart:` | ❤️ |
| `:fire:` | 🔥 |
| `:star:` | ⭐ |

Example Markdown:

```markdown
# My Project :rocket:

This project is awesome :smile:

Made with :heart:
```

## 4.8 Local Media Improvements

V2 aims to improve handling of local images and video resources.

Supported document examples:

```markdown
# Local Image

![Project Screenshot](images/screenshot.png)
```

```html
<video controls width="100%">
    <source src="videos/demo.mp4" type="video/mp4">
</video>
```

The application must resolve local document resources correctly to display them.

A 50 MB media embedding limit is part of the planned media policy: larger local media files should not be embedded directly into the generated HTML.

---

# 5. V1 vs V2 — Architecture

The following diagram illustrates the general rendering architecture.

```mermaid
flowchart TD
    A[Android User] --> B[MD Viewer Application]
    B --> C[Open Markdown File]
    C --> D[CommonMark Parser]
    D --> E[HTML Document]
    E --> F[Android WebView]

    F --> G[Markdown Styling]
    F --> H[Syntax Highlighting]
    F --> I[Mermaid Rendering]

    I --> J[SVG Diagrams]
    G --> K[Rendered Document]
    H --> K
    J --> K
```

### V1 Architecture

```mermaid
flowchart TD
    A[User] --> B[Android UI]
    B --> C[Markdown File]
    C --> D[CommonMark]
    D --> E[HTML]
    E --> F[WebView]
    F --> G[Formatted Markdown]
```

### V2 Enhanced Architecture

```mermaid
flowchart TD
    A[User] --> B[Android UI]
    B --> C[Markdown File]
    C --> D[Markdown Parser]
    D --> E[HTML Renderer]

    E --> F[WebView]

    F --> G[Mermaid Engine]
    F --> H[Link Preview]
    F --> I[GitHub Metadata]
    F --> J[YouTube Preview]
    F --> K[Video Player]
    F --> L[Emoji Conversion]

    G --> M[Enhanced Document]
    H --> M
    I --> M
    J --> M
    K --> M
    L --> M
```

---

# 6. Technology Stack

| Technology | Purpose |
|---|---|
| Kotlin | Android application development |
| Android SDK | Native Android functionality |
| Android WebView | Markdown HTML rendering |
| CommonMark | Markdown parsing |
| JavaScript | Interactive document features |
| Mermaid.js | Diagram rendering |
| HTML5 | Document structure and media |
| CSS | Themes and document styling |
| Gradle | Android project build system |

---

# 7. Installation

## V1 Installation

1. Download the V1 APK.
2. Open the APK on your Android device.
3. Allow installation from the relevant source if Android requests it.
4. Install and open MD VIEWER.
5. Select a Markdown document.

## V2 Installation

1. Download the V2 APK.
2. Install the APK.
3. Open an existing `.md` document.
4. Test Mermaid diagrams and supported enhanced content.

**Update note:** Installing V2 over V1 requires compatible Android package IDs and signing keys. Otherwise, uninstalling the previous version may be necessary. Uninstalling can remove application data.

---

# 8. Internet and Compatibility

Some features require internet access.

| Feature | Internet Required |
|---|---|
| Basic Markdown rendering | No |
| Dark and light themes | No |
| Document search | No |
| Local Markdown files | No |
| Local Mermaid library | No, once included |
| Website previews | Yes |
| GitHub repository metadata | Yes |
| YouTube thumbnails | Yes |
| Online images | Yes |
| Online videos | Yes |

### Known Limitations

- Some websites block metadata requests.
- Some online images may not load.
- YouTube playback may require an external browser.
- Not every video codec is supported by Android WebView.
- Large local media files may not be embedded.
- External metadata services may become unavailable.
- Mermaid diagrams require valid Mermaid syntax.

---

# 9. Project Goals

The long-term goals of MD VIEWER are:

- Fast Markdown document opening.
- Reliable local file rendering.
- Better Mermaid diagram support.
- Rich website and repository previews.
- Improved local image and video handling.
- Lightweight Android performance.
- A clean reading interface.
- Offline support for core document features.

---

# 10. Version History

## V1 — Original Release

- Initial Android Markdown reader.
- Native Kotlin application.
- CommonMark-based Markdown rendering.
- Dark and light themes.
- Contents sidebar.
- Document search.
- Zoom controls.
- Markdown tables and formatting.
- Syntax highlighting.
- Mermaid support in the original renderer.

## V2 — Enhanced Release

- Improved Mermaid rendering integration.
- Improved clickable URL handling.
- Website preview cards.
- GitHub repository preview support.
- YouTube preview support.
- HTML5 video support.
- Emoji shortcode conversion.
- Improved local media handling.
- Enhanced WebView integration.

---

# 11. Example Markdown Document

The following example demonstrates the type of content MD VIEWER is designed to display.

```markdown
# Welcome to MD VIEWER :rocket:

## Features

- Markdown rendering
- Mermaid diagrams
- Search in document
- Website previews

## Project Workflow

```mermaid
flowchart TD
    A[Start] --> B[Open Markdown]
    B --> C[Render Content]
    C --> D[Read Document]
```

## GitHub

https://github.com

## Conclusion

Made for a better Markdown reading experience :heart:
```

---

# 12. License and Contributions

This project is developed as an Android Markdown reader.

Contributions, bug reports, suggestions, and feature requests are welcome.

If you discover a rendering problem, please include:

- Android version.
- MD VIEWER version.
- Markdown example that causes the problem.
- Screenshot or error message, if available.

---

**MD VIEWER — Read Markdown. Explore Content. Understand Diagrams.**
