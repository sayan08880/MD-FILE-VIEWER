# MD Viewer Test

## 1. Mermaid architecture

```mermaid
flowchart LR
    F[".md file"] --> P["markdown-it parser"]
    P --> H["HTML page"]
    H --> V["Qt WebEngine view"]
    P --> C["Contents sidebar"]
    W["File watcher"] -->|reload| P
    V --> M["Mermaid and KaTeX"]
    V --> N["Preview fetcher"]
```

## 2. Image link

![Random sample photo](https://picsum.photos/800/300)

## 3. Plain text URL

This link should be clickable: https://www.python.org inside a sentence.

## 4. Video URL

https://developer.mozilla.org/shared-assets/videos/flower.webm

## 5. YouTube embedded

<iframe width="560" height="315" src="https://www.youtube.com/embed/aqz-KE-bpKQ" allowfullscreen></iframe>

## 6. Preview links

A GitHub repository:

https://github.com/mermaid-js/mermaid

A web page:

https://www.python.org
